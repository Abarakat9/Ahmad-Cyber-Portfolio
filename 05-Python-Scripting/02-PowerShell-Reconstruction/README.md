# PowerShell Script Block Reconstruction

Reassemble fragmented PowerShell Event ID 4104 exports for investigation.

**Source:** [powershell_log.py](../powershell_log.py) | **Sample input:** [blocks.csv](../examples/blocks.csv)

## How it works

Groups fragments by host and script block ID, orders them by message number and checks for missing or conflicting fragments before reconstructing the text. It never executes the content.

## Test

From the `05-Python-Scripting` directory, run

```powershell
python powershell_log.py examples/blocks.csv
```

The two fragments were intentionally supplied out of order. My test produced the original text, hello world, marked complete with no missing or conflicting fragments.

![PowerShell test output for PowerShell Script Block Reconstruction](test-output.webp)

*My local PowerShell demonstration using synthetic data.*

## Analyst considerations

The script reconstructs text from a prepared export; it does not determine whether the text is malicious.
