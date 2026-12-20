# Network Security Monitoring

**ITEC 426, Module 8** | TryHackMe

Defending the perimeter with firewall, IDS, VPN and WAF logs, telling good scans from bad ones, and catching data exfiltration.

## Rooms

- Network Security Essentials
- Network Discovery Detection
- Data Exfiltration Detection

## Tools used

- Linux CLI (grep, cut, sort, uniq)
- Kibana
- Splunk
- Wireshark
- Zeek conn logs

## What I did

- Read raw firewall, IDS, VPN and WAF logs from the command line.
- Traced a full attack chain (recon, VPN brute force, lateral movement, C2, exfil) by pivoting on one IP across log sources.
- Classified horizontal vs vertical scans in Kibana using Zeek `conn_state`.
- Hunted DNS, FTP, HTTP and ICMP exfiltration in Splunk, then confirmed it in the PCAP.

## Main commands

| Command / filter | What it does |
|---|---|
| `sort \| uniq -c \| sort -nr` | Count and rank values. `uniq` only merges adjacent lines, so `sort` has to come first. |
| `cut -d',' -f<n>` | Pull one column out of a CSV. Always `head` the file first, field numbers shift. |
| `Zeek conn_state` | S0 = SYN, no reply (scan). REJ = rejected. SF = normal close. |
| `Splunk: stats count by src, dest` | Spot one source hitting many hosts (horizontal) or many ports (vertical). |

## Takeaway

Context decides severity. The same scan is low priority from the internet and an incident from inside the network.

## Screenshots

![Network Security Monitoring completion screenshot 1](images/08-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
