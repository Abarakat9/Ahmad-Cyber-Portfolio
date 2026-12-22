# Phishing Analysis

TryHackMe | Cyber Defense and Security Operations path | Tools: PhishTool, VirusTotal, CyberChef, WHOIS, sandboxes

Reading phishing emails like evidence: headers, senders, links, attachments and email authentication. I finished with two practical investigations, one suspicious email and one full phishing campaign.

**Rooms covered:** Phishing Analysis Fundamentals, Phishing Emails in Action, Phishing Analysis Tools, Phishing Prevention, The Greenholt Phish, Snapped Phish-ing Line

**On this page:** [Fundamentals](#phishing-analysis-fundamentals) | [Phishing in action](#phishing-emails-in-action) | [Tools](#phishing-analysis-tools) | [Prevention](#phishing-prevention) | [The Greenholt Phish](#the-greenholt-phish) | [Snapped Phish-ing Line](#snapped-phish-ing-line) | [Completed](#completed) | [Takeaway](#takeaway)

---

## Phishing Analysis Fundamentals

Phishing is when an attacker tricks someone into clicking a link, opening a file, or giving away information. When analyzing an email, don't just look at how it appears. The technical details can reveal whether it's legitimate.

- Check the **sender, Reply-To, and Return-Path** for mismatches
- Look at the **email headers** and `Received` fields to trace the message back to the originating IP
- Watch for suspicious links, attachments, and unusual wording
- Common types include **phishing, spear phishing, whaling, BEC, smishing, and vishing**

---

## Phishing Emails in Action

This one is about recognizing phishing by looking at real examples. A lot of phishing relies on social engineering, so the attacker tries to make the victim act quickly instead of thinking about the message.

- Look for **urgency, fear, authority, or financial pressure**
- Make sure the actual URL matches what the email claims
- Be careful with unexpected attachments
- Check whether the sender's domain actually belongs to the company

---

## Phishing Analysis Tools

Analysts use different tools to investigate suspicious emails instead of relying on appearance alone. The goal is to collect evidence and verify whether the email is malicious.

| Tool | What it's for |
|---|---|
| **VirusTotal** | Checking files, URLs, domains, and IPs |
| **CyberChef** | Decoding and analyzing data |
| **WHOIS** | Domain information |
| **PhishTool** | Analyzing phishing emails and headers |
| **Sandboxes** | Safely observing suspicious files |

For attachments, I hash the file and search the hash in VirusTotal. That way I don't have to open the file or upload the sample.

```bash
sha256sum <attachment>
```

---

## Phishing Prevention

Preventing phishing takes multiple layers of security. Email authentication helps verify that messages are actually coming from authorized servers.

| Control | What it does |
|---|---|
| **SPF** | A DNS TXT record that lists which servers are allowed to send email for a domain |
| **DKIM** | A digital signature that verifies the email was signed by the domain and wasn't changed on the way |
| **DMARC** | Ties SPF and DKIM to the visible From domain, and tells email systems what to do when authentication fails (none, quarantine, reject) |

Email filters, MFA, endpoint protection, and security training provide additional protection.

---

## The Greenholt Phish

This is a practical investigation of one suspicious email, where the job is to determine whether it's legitimate. The important part is connecting multiple clues instead of relying on one suspicious detail.

What I looked at:

- Sender and **Reply-To**
- Email headers and originating IP
- Authentication results
- Suspicious attachment or URL
- Domain and IP reputation

The main lesson is that **multiple small indicators can provide strong evidence that an email is malicious.**

---

## Snapped Phish-ing Line

This challenge takes phishing analysis further. I had to investigate malicious emails and URLs and uncover connections between different parts of the attack.

A good approach is to follow the evidence:

**Email → URL/Attachment → Domain → IP → Phishing Site → Attacker Infrastructure**

Look for things that connect multiple emails or attacks, such as the same domains, IPs, files, URLs, or phishing templates. Following that chain down to the phishing kit is how I tied multiple emails to the same infrastructure.

---

## Completed

![All six phishing rooms checked off](images/06-completion-1.jpg)

*All six rooms checked off, including The Greenholt Phish and Snapped Phish-ing Line.*

---

## Takeaway

One odd detail isn't proof. A bunch of small indicators that all point the same way is.

## Analyst review

Preserve the original message and compare delivery, interaction and endpoint evidence.

### Investigation notes

In a case report I’d separate the number of recipients from the number of users who interacted with the message. A link opened by a security gateway can look like a click. Browser history or a matching endpoint event would give me more confidence before I escalated it.
