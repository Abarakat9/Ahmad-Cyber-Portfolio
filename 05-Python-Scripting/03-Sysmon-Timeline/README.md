# Sysmon Process Timeline

Correlate Windows endpoint activity into a chronological process timeline.

**Source:** [sysmon_timeline.py](../sysmon_timeline.py) | **Sample input:** [sysmon.csv](../examples/sysmon.csv)

## How it works

Normalizes timestamps, sorts events and groups them by host and ProcessGuid. Events with missing host or GUID are returned separately as unlinked.

## Test

From the `05-Python-Scripting` directory, run

```powershell
python sysmon_timeline.py examples/sysmon.csv
```

The test linked a notepad.exe process creation event (1) and a file creation event (11) for notes.txt to the same synthetic process GUID. The events in my screenshot are linked; the separate unlinked field is only for events missing correlation identifiers.

![PowerShell test output for Sysmon Process Timeline](test-output.webp)

*My local PowerShell demonstration using synthetic data.*

## Analyst considerations

This is process-level grouping, not a full parent-child process tree or malware verdict.
