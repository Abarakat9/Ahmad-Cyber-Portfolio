# Network Security Monitoring II: MITM, IDS and Snort

**ITEC 426, Module 9** | TryHackMe

Detecting a chained ARP spoof, DNS spoof and SSL strip attack, then writing Snort rules to catch traffic.

## Rooms

- Man-in-the-Middle Detection
- IDS Fundamentals
- Snort

## Tools used

- Wireshark
- Snort 2 and Snort 3

## What I did

- Found the fake gateway MAC by filtering every ARP reply claiming the gateway IP.
- Caught spoofed DNS answers coming from something other than the real resolver.
- Saw an SSL strip turn an HTTPS login into a plaintext POST.
- Ran Snort in sniffer, packet logger and IDS modes and against saved PCAPs.
- Wrote custom rules with content, flags, id and sameip options.

## Main commands

| Command / filter | What it does |
|---|---|
| `arp.opcode == 2 && arp.src.proto_ipv4 == <gateway>` | All ARP replies claiming to be the gateway. The fake MAC stands out. |
| `snort -T -c /etc/snort/snort.conf` | `-T` tests the config, `-c` points to it. |
| `sudo snort -v -d -e` | Sniffer mode: `-v` headers, `-d` payload, `-e` link layer. |
| `sudo snort -c local.rules -A console -l . -r file.pcap` | Run rules on a PCAP. `-A` alert mode, `-l` log folder, `-r` read file. |
| `alert tcp any any -> $HOME_NET 80 (msg:"..."; content:"GET"; nocase; sid:1000001; rev:1;)` | Rule format. Custom SIDs start at 1,000,000, bump `rev` on every edit. |

## Takeaway

None of the three MITM steps is strong alone. Chained, they turned a TLS login into a plaintext password.

## Screenshots

![Network Security Monitoring II: MITM, IDS and Snort completion screenshot 1](images/09-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
