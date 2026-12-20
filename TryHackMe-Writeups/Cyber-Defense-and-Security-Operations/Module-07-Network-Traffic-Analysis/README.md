# Network Traffic Analysis

**ITEC 426, Module 7** | TryHackMe

Packet-level investigation with Wireshark and NetworkMiner: filtering, following streams, and spotting scans, ARP poisoning and tunneling.

## Rooms

- Network Traffic Basics
- Wireshark: The Basics
- Wireshark: Packet Operations
- Wireshark: Traffic Analysis
- NetworkMiner

## Tools used

- Wireshark
- NetworkMiner
- Cisco SPAN config

## What I did

- Started each PCAP in Statistics (Conversations, Protocol Hierarchy) to build a hypothesis before filtering.
- Told Nmap connect, SYN and UDP scans apart in the traffic.
- Found an ARP poisoning MITM by adding MAC columns. The IP view looked normal.
- Hunted DNS and ICMP tunneling by query length and payload size.
- Used NetworkMiner for a fast overview (hosts, OS fingerprints, credentials) then went deep in Wireshark.

## Main commands

| Command / filter | What it does |
|---|---|
| `tcp.flags.syn==1 and tcp.flags.ack==0 and tcp.window_size > 1024` | Connect scan. `<= 1024` points to a SYN scan. |
| `arp.duplicate-address-detected` | One IP claimed by more than one MAC, classic ARP poisoning. |
| `dns.qry.name.len > 15 and !mdns` | Long query names, a DNS tunneling hint. |
| `data.len > 64 and icmp` | Oversized ICMP payloads, possible ICMP tunneling. |
| `!(ip.src == x)` | Correct negation. `!=` is deprecated and behaves oddly. |
| `tls.handshake.type == 1` | TLS Client Hello, useful for SNI. |

## Takeaway

Logs are the headers, packets are the content. Capture filters and display filters are different syntax, and that tripped me up more than once.

## Screenshots

![Network Traffic Analysis completion screenshot 1](images/07-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
