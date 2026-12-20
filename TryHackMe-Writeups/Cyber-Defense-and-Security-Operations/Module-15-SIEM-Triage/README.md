# SIEM Triage for SOC

**ITEC 426, Module 15** | TryHackMe

Triaging real alerts end to end in Splunk and Elastic across Windows, Linux and web logs.

## Rooms

- Log Analysis with SIEM
- Alert Triage With Splunk
- Alert Triage With Elastic
- ItsyBitsy

## Tools used

- Splunk (SPL)
- Elastic / Kibana (KQL)
- Sysmon
- Windows Security and System logs

## What I did

- Rebuilt a Windows host compromise from four searches: script dropper, outbound C2, backup account, malicious service.
- Used `rex` to pull usernames out of SSH logs in Splunk.
- Traced an Exchange exploit, web shell and data staging in Elastic by sorting Old-New like a timeline.
- Spotted brute force, web shell and DDoS patterns in web logs.
- Got bitten by a time zone mismatch and learned to check the SIEM's time first.

## Main commands

| Command / filter | What it does |
|---|---|
| `index=<idx> \| table _time host user ... \| sort + _time` | Only the fields I need, in time order. |
| `\| rex field=_raw "user (?<user>\S+)"` | Pull a field out of the raw log with regex. |
| `\| bin _time span=5m \| stats count by _time, src` | Bucket events to spot spikes. |
| `KQL: http.request.method:POST and client.ip:<ip>` | Narrow Elastic results to one client's POSTs. |
| `7045 / 7036` | New service installed / service started or stopped. |

## Takeaway

Read the alert before touching the SIEM. The queries aren't hard. Knowing which event ID or log to look at is the real skill.

## Screenshots

![SIEM Triage for SOC completion screenshot 1](images/15-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
