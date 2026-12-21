# PowerShell Suspicious Web Request: Detection & Incident Response

End-to-end SOC workflow: I built a Microsoft Sentinel detection for PowerShell-based remote file downloads, triaged the incident it created, contained the host with Microsoft Defender for Endpoint (MDE), and closed the ticket as a **True Positive**.

**MITRE ATT&CK:** T1059.001 (Command and Scripting Interpreter: PowerShell), plus Command and Control and Exfiltration tactics mapped in the incident.

## What happened

A user on `windows-target-` tried to install "free software." Three PowerShell commands ran with `-ExecutionPolicy Bypass`, each using `Invoke-WebRequest` to pull a script from GitHub into `C:\programdata\`:

- `portscan.ps1`: scanned an internal range (10.0.0.155 to 10.0.0.200) on common ports
- `pwncrypt.ps1`: simulated ransomware that encrypted files and dropped a ransom note
- `eicar.ps1`: dropped an EICAR test file to trigger antivirus

## Step 1: Write the detection

I started in Advanced Hunting, searching `DeviceProcessEvents` for `powershell.exe` command lines containing `Invoke-WebRequest`. That catches the download cradle itself, whatever the payload is called.

![KQL detection for Invoke-WebRequest in PowerShell command lines](images/kql-invoke-webrequest.jpg)

## Step 2: Turn it into a Sentinel analytics rule

I saved the query as a scheduled analytics rule and mapped it to MITRE ATT&CK so the incident would carry the technique.

![Sentinel analytics rule with MITRE ATT&CK mapping](images/siem-rule.jpg)

The rule runs every 4 hours over a 5-hour lookback. Entity mapping for Account, Host and Process means each incident opens with the pieces I need to investigate already filled in.

![Scheduled rule logic and entity mapping](images/scheduled-rule.jpg)

## Step 3: Triage the incident

The rule fired and Sentinel created the incident with the user, the host and the PowerShell process attached.

![Incident created in Sentinel](images/incident-creation.jpg)

## Step 4: Prove the scripts actually ran

A download is not the same as an execution, so I checked for each script being run with `-File`:

```kql
let TargetHostname = "windows-target-";
let ScriptNames = dynamic(["eicar.ps1", "portscan.ps1", "pwncrypt.ps1"]);
DeviceProcessEvents
| where DeviceName == TargetHostname
| where FileName == "powershell.exe"
| where ProcessCommandLine contains "-File" and ProcessCommandLine has_any (ScriptNames)
| order by TimeGenerated
| project TimeGenerated, AccountName, DeviceName, FileName, ProcessCommandLine
| summarize Count = count() by AccountName, DeviceName, FileName, ProcessCommandLine
```

All three had executed. That turned the finding from "downloaded" into "ran on the host" and drove the True Positive verdict.

![Confirming the scripts actually executed](images/kql-check-for-executions.jpg)

The user said they saw a brief black screen and then "nothing happened," which fits PowerShell running in a hidden window.

## Step 5: Contain the host

I isolated the machine in Defender for Endpoint to cut off any C2 or lateral movement, ran an anti-malware scan (clean), then released it.

![Isolating the host in Defender for Endpoint](images/edr-isolate-machine.jpg)

## Step 6: Close it out

I documented the timeline and closed the incident as a True Positive. Follow-up actions: the user was assigned security awareness training, and PowerShell was restricted for users who don't need it.

![Closed as True Positive](images/verdict-and-ticket-closed.jpg)

## Decisions and why

- **Alert on `Invoke-WebRequest` in the command line** instead of on file creation: it catches the pattern at the source and works no matter what the payload is named.
- **Verify execution before calling it**: the second query is what separates a blocked download from a real compromise.
- **Isolate first, scan second**: network isolation stops further damage while the scan runs.
