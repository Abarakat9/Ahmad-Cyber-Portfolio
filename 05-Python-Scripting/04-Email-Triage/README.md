# Phishing Email Triage

Extract useful indicators from a local EML file without visiting links or opening attachments.

**Source:** [email_triage.py](../email_triage.py) | **Sample input:** [sample.eml](../examples/sample.eml)

## How it works

Parses sender and Reply-To, defangs extracted HTTP(S) URLs, and reports attachment names, sizes and SHA-256 values where present.

## Test

From the `05-Python-Scripting` directory, run

```powershell
python email_triage.py examples/sample.eml
```

My synthetic email had different From and Reply-To addresses. The script flagged the mismatch, returned hxxps://example[.]com and reported no attachments.

![PowerShell test output for Phishing Email Triage](test-output.webp)

*My local PowerShell demonstration using synthetic data.*

## Analyst considerations

A mismatched Reply-To is a triage lead, not proof of phishing. Authentication results and sender context still need review.
