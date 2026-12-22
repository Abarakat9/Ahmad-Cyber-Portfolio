# IAM Privilege Change Detection

Compare account-to-group membership snapshots to identify new privileges or removals.

**Source:** [iam_diff.py](../iam_diff.py) | **Sample input:** [before.csv](../examples/before.csv) · [after.csv](../examples/after.csv)

## How it works

Compares stable account and group IDs, reports added and removed memberships, and flags added groups explicitly designated as privileged. It does not modify directory accounts.

## Test

From the `05-Python-Scripting` directory, run

```powershell
python iam_diff.py examples/before.csv examples/after.csv --privileged admins
```

Account 1 (Alice) retained its users membership and gained admins. My test returned one privileged addition and no removed memberships.

![PowerShell test output for IAM Privilege Change Detection](test-output.webp)

*My local PowerShell demonstration using synthetic data.*

## Analyst considerations

A privileged addition should be checked against the associated approval, change ticket and business need. The tool does not establish authorization.
