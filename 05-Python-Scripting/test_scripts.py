"""Synthetic, offline tests; no production data or external services required."""
import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timedelta, timezone
import logon_chain,sysmon_timeline,email_triage,powershell_log,iam_diff

# Generate repeatable UTC timestamps.
def when(minutes):
    return (datetime(2026,1,1,tzinfo=timezone.utc)+timedelta(minutes=minutes)).isoformat()

# Check one expected detection and one important edge case per script.
class SecurityScriptTests(unittest.TestCase):
    def test_logon(self):
        events=[dict(timestamp=when(i),event_id="4625",domain="lab",account="alice",source_ip="192.0.2.1",host="pc") for i in range(10)]
        success=dict(events[0],timestamp=when(10),event_id="4624")
        self.assertEqual(len(logon_chain.analyze(events+[success])["findings"]),1)
        self.assertFalse(logon_chain.analyze(events+[dict(success,account="bob")])["findings"])
        self.assertFalse(logon_chain.analyze(events+[dict(success,timestamp=when(10+1/60))])["findings"])
    def test_sysmon(self):
        a=dict(timestamp=when(0),host="pc",ProcessGuid="a",event_id="1",ProcessId="444")
        b=dict(a,ProcessGuid="b",timestamp=when(2))
        self.assertEqual(len(sysmon_timeline.analyze([a,b])["processes"]),2)
        self.assertEqual(len(sysmon_timeline.analyze([dict(a,ProcessGuid="")])["unlinked"]),1)
    def test_email(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"test.eml"
            p.write_text("From: a@example.com\nReply-To: b@example.com\nSubject: test\n\nhttps://example.com/path")
            result=email_triage.inspect(p)
            self.assertTrue(result["reply_to_differs"])
            self.assertEqual(result["links"],["hxxps://example[.]com/path"])
    def test_powershell(self):
        a=dict(host="pc",script_block_id="a",message_number="1",message_total="2",text="abc")
        b=dict(a,message_number="2",text="def")
        self.assertEqual(powershell_log.analyze([b,a,b])[0]["text"],"abcdef")
        self.assertEqual(powershell_log.analyze([b])[0]["missing"],[1])
        self.assertFalse(powershell_log.analyze([a,dict(a,text="conflict"),b])[0]["complete"])
    def test_iam(self):
        a=dict(account_id="1",group_id="users",display_name="A")
        b=dict(a,display_name="B")
        self.assertFalse(iam_diff.analyze([a],[b],{"admins"})["added"])
        self.assertTrue(iam_diff.analyze([a],[b,dict(b,group_id="admins")],{"admins"})["added"][0]["privileged"])

if __name__=="__main__":
    unittest.main(verbosity=2)
