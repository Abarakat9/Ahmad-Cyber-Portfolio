# Networking Essentials

**ITEC 426, Module 2** | TryHackMe

The protocols a SOC analyst reads in logs every day: DHCP, ARP, DNS, HTTP, FTP, mail, TLS, SSH and VPNs.

## Rooms

- Networking Essentials
- Networking Core Protocols
- Networking Secure Protocols

## Tools used

- nslookup
- whois
- ping
- traceroute
- telnet

## What I did

- Walked through DHCP DORA (Discover, Offer, Request, Acknowledge) and how a laptop gets an IP on a new network.
- Looked at ARP requests going to the broadcast MAC and how the ARP cache gets built.
- Queried A, AAAA, CNAME and MX records and pulled WHOIS data for domains.
- Talked to HTTP, FTP, SMTP, POP3 and IMAP by hand to see the raw commands.
- Compared the cleartext protocols to their TLS and SSH versions.

## Main commands

| Command / filter | What it does |
|---|---|
| `nslookup <domain>` | Resolves a domain to its IP. Add `-type=MX` or `-type=TXT` to pull a specific record. |
| `whois <domain>` | Pulls registrar, creation date and contacts. A brand new domain is a red flag in phishing. |
| `traceroute <host>` | Lists every router between me and the target using TTL and ICMP. |
| `FTP: USER / PASS / RETR / STOR` | Login, download and upload. All cleartext, which is why it shows up in exfil cases. |
| `POP3: STAT / LIST / RETR` | Message count and size, list messages, pull one message. |

## Takeaway

Knowing what normal looks like for each protocol (and its port) is what makes the weird stuff stand out later in Wireshark and the SIEM.

## Screenshots

![Networking Essentials completion screenshot 1](images/02-completion-1.jpg)

![Networking Essentials completion screenshot 2](images/02-completion-2.jpg)

![Networking Essentials completion screenshot 3](images/02-completion-3.jpg)

---

No flags, answers or passwords from the rooms are included here.
