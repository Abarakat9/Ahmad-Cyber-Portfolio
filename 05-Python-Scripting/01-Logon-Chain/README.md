# Windows Logon Chain Detection

Find repeated Windows authentication failures followed by a successful logon.

**Source:** [logon_chain.py](../logon_chain.py) | **Sample input:** [logons.csv](../examples/logons.csv)

## How it works

The script sorts events by timestamp and groups them by domain, account, source IP and host. It looks for 10 failures (4625) followed by a success (4624) within a 10-minute window by default; both values are configurable.

## Test

From the `05-Python-Scripting` directory, run

```powershell
python logon_chain.py examples/logons.csv
```

My synthetic test returned one finding for lab\alice on LAB-PC: 10 failures from 192.0.2.1 followed by a success. No rows were excluded.

![PowerShell test output for Windows Logon Chain Detection](test-output.webp)

*My local PowerShell demonstration using synthetic data.*

## Analyst considerations

An analyst should check the authentication context, logon type and endpoint activity before treating a successful logon as compromise.
