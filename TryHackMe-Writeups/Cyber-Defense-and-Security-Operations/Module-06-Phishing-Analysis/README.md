# Phishing Analysis

**ITEC 426, Module 6** | TryHackMe

Reading phishing emails like evidence: headers, senders, links, attachments and email authentication, plus three practical investigations.

## Rooms

- Phishing Analysis Fundamentals
- Phishing Emails in Action
- Phishing Analysis Tools
- Phishing Prevention
- The Greenholt Phish
- Snapped Phish-ing Line

## Tools used

- PhishTool
- VirusTotal
- CyberChef
- WHOIS
- Sandboxes

## What I did

- Checked Sender, Reply-To and Return-Path for mismatches.
- Traced Received headers back to the originating IP and checked its reputation.
- Read SPF, DKIM and DMARC results to see if the mail really came from the domain.
- Decoded and hashed attachments, then checked them in VirusTotal without opening them.
- Followed the chain email, URL, domain, IP, phishing kit to tie multiple emails to the same infrastructure.

## Main commands

| Command / filter | What it does |
|---|---|
| `SPF` | DNS TXT record listing which servers may send for a domain. |
| `DKIM` | Signature on the message that proves it wasn't changed and came from the domain. |
| `DMARC` | Tells the receiver what to do (none, quarantine, reject) when SPF/DKIM fail. |
| `sha256sum <attachment>` | Hash the file and search the hash instead of uploading the sample. |

## Takeaway

One odd detail isn't proof. A bunch of small indicators that all point the same way is.

## Screenshots

![Phishing Analysis completion screenshot 1](images/06-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
