# Threat Analysis Tools (CTI)

**ITEC 426, Module 14** | TryHackMe

Enriching hashes, domains and IPs with threat intel so an L1 can make a call in minutes.

## Rooms

- Intro to Cyber Threat Intel
- File and Hash Threat Intel
- IP and Domain Threat Intel
- Invite Only

## Tools used

- VirusTotal
- MalwareBazaar
- Hybrid Analysis
- Joe Sandbox
- AbuseIPDB
- BGP.Tools
- ipinfo.io
- Punycoder

## What I did

- Hashed files on Windows and Linux and checked them in VirusTotal and MalwareBazaar.
- Read sandbox reports for process trees, dropped files and ATT&CK mappings.
- Checked domain age, DNS records and lookalike IDN domains.
- Checked IP reputation, ASN owner and VPN or proxy use before deciding on an alert.

## Main commands

| Command / filter | What it does |
|---|---|
| `certutil -hashfile <file> SHA256` | Windows hash. `-hashfile` hashes the file, last arg picks the algorithm. |
| `Get-FileHash -Algorithm SHA256 <file>` | Same thing in PowerShell. |
| `sha256sum <file>` | Linux version. |
| `MalwareBazaar: sha256:<hash>` | Search syntax for a hash. |

## Takeaway

A clean VirusTotal score on day one doesn't mean safe, and a valid signature proves very little. Always cross-check sources.

## Screenshots

![Threat Analysis Tools (CTI) completion screenshot 1](images/14-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
