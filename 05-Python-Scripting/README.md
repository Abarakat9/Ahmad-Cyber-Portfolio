# Python Scripting

Five Python utilities for common security analyst workflows: authentication monitoring, PowerShell analysis, endpoint event correlation, phishing triage and IAM auditing.

These are offline learning projects developed with AI assistance and personally tested by Ahmad Barakat in PowerShell using synthetic data. Screen captures show the local demonstrations, not production incidents. Python 3.10+; standard library only.

| Project | What it demonstrates |
|---|---|
| [Windows Logon Chain Detection](01-Logon-Chain/) | Find repeated Windows authentication failures followed by a successful logon. |
| [PowerShell Script Block Reconstruction](02-PowerShell-Reconstruction/) | Reassemble fragmented PowerShell Event ID 4104 exports for investigation. |
| [Sysmon Process Timeline](03-Sysmon-Timeline/) | Correlate Windows endpoint activity into a chronological process timeline. |
| [Phishing Email Triage](04-Email-Triage/) | Extract useful indicators from a local EML file without visiting links or opening attachments. |
| [IAM Privilege Change Detection](05-IAM-Permission-Diff/) | Compare account-to-group membership snapshots to identify new privileges or removals. |


## Run the tests

From this directory:

```powershell
python -m unittest -v test_scripts
```

Each project page includes its own command, sample input and screenshot. The scripts return JSON and use [common.py](common.py) for shared input and output helpers. No networking or automated containment is performed.

## Example output

[![Logon detection demonstration](01-Logon-Chain/test-output.webp)](01-Logon-Chain/)
