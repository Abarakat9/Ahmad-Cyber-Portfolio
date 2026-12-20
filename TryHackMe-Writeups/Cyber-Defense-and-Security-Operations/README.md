# Cyber Defense and Security Operations

Write-ups from the TryHackMe path I completed for **ITEC 426: Cyber Defense & Countermeasures**. About 63 hours of hands-on SOC work, finished December 2026. It covers the full L1 analyst job: networking, SIEM, phishing, packet analysis, Windows and Linux detection, malware, threat intel and alert triage.

Each write-up has the rooms covered, the tools, what I did, the main commands with their flags explained, and my takeaway. No flags, room answers or passwords.

| # | Write-up | Summary |
|---|---|---|
| 1 | [SOC Fundamentals](Module-01-SOC-Fundamentals/) | Intro to how a SOC is built, who does what on the blue team, and why people and systems are both attack vectors. |
| 2 | [Networking Essentials](Module-02-Networking-Essentials/) | The protocols a SOC analyst reads in logs every day: DHCP, ARP, DNS, HTTP, FTP, mail, TLS, SSH and VPNs. |
| 3 | [SOC Team Internals](Module-03-SOC-Team-Internals/) | How an L1 actually works an alert queue: triage, reporting, escalation, enrichment, metrics, EDR and SOAR. |
| 4 | [Core SOC Solutions: SIEM, Splunk and Elastic](Module-04-SIEM-Splunk-Elastic/) | Why SIEMs exist and how to search Splunk (SPL) and Elastic (KQL) to answer real investigation questions. |
| 5 | [Cyber Defence Frameworks](Module-05-Cyber-Defence-Frameworks/) | The models a SOC uses to describe attacks: Pyramid of Pain, Cyber Kill Chain, Unified Kill Chain and MITRE ATT&CK, with two hands-on challenges. |
| 6 | [Phishing Analysis](Module-06-Phishing-Analysis/) | Reading phishing emails like evidence: headers, senders, links, attachments and email authentication, plus three practical investigations. |
| 7 | [Network Traffic Analysis](Module-07-Network-Traffic-Analysis/) | Packet-level investigation with Wireshark and NetworkMiner: filtering, following streams, and spotting scans, ARP poisoning and tunneling. |
| 8 | [Network Security Monitoring](Module-08-Network-Security-Monitoring/) | Defending the perimeter with firewall, IDS, VPN and WAF logs, telling good scans from bad ones, and catching data exfiltration. |
| 9 | [Network Security Monitoring II: MITM, IDS and Snort](Module-09-MITM-IDS-Snort/) | Detecting a chained ARP spoof, DNS spoof and SSL strip attack, then writing Snort rules to catch traffic. |
| 10 | [Web Security Monitoring](Module-10-Web-Security-Monitoring/) | Spotting web attacks in logs and packets: fuzzing, brute force, SQLi, web shells and DDoS, and where a WAF and CDN help. |
| 11 | [Windows Security Monitoring](Module-11-Windows-Security-Monitoring/) | Using Windows Security logs, Sysmon and PowerShell logging to catch initial access, discovery, persistence and exfil. |
| 12 | [Linux Security Monitoring](Module-12-Linux-Security-Monitoring/) | Investigating Linux hosts with auth.log, app logs and auditd to catch SSH abuse, web exploitation, privilege escalation and persistence. |
| 13 | [Malware Concepts for SOC](Module-13-Malware-Concepts-for-SOC/) | Classifying malware, basic static and dynamic analysis, and catching living off the land attacks. |
| 14 | [Threat Analysis Tools (CTI)](Module-14-Threat-Intelligence-Tools/) | Enriching hashes, domains and IPs with threat intel so an L1 can make a call in minutes. |
| 15 | [SIEM Triage for SOC](Module-15-SIEM-Triage/) | Triaging real alerts end to end in Splunk and Elastic across Windows, Linux and web logs. |

The capstone investigation for this path, [**Boogeyman 1**](../../Security-Operations/Boogeyman-1-Phishing-to-DNS-Exfiltration/), has its own full writeup in Security Operations.

## Certificate

[ITEC 426 certificate](../../Certifications/itec426-certificate.jpg) · [Verify on TryHackMe](https://tryhackme.com/certificate/THM-G1TAZZHIKA)
