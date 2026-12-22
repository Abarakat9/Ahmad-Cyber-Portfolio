# Network Traffic Analysis

TryHackMe | Cyber Defense and Security Operations path | Tools: Wireshark, NetworkMiner, Cisco SPAN config

Packet-level investigation with Wireshark and NetworkMiner. I filtered captures, followed streams, told Nmap scan types apart, found an ARP poisoning attack, and hunted DNS and ICMP tunneling.

**Rooms covered:** Network Traffic Basics, Wireshark: The Basics, Wireshark: Packet Operations, Wireshark: Traffic Analysis, NetworkMiner

**On this page:** [Network Traffic Basics](#network-traffic-basics) | [Wireshark: The Basics](#wireshark-the-basics) | [Packet Operations](#wireshark-packet-operations) | [Traffic Analysis](#wireshark-traffic-analysis) | [NetworkMiner](#networkminer) | [Completed](#completed) | [Takeaway](#takeaway)

---

## Network Traffic Basics

**Acronyms**

- **NTA**: Network Traffic Analysis
- **C2**: Command and Control
- **MTU**: Maximum Transmission Unit
- **TTL**: Time To Live
- **KDC / TGT**: Key Distribution Center / Ticket Granting Ticket
- **SPAN**: Switched Port Analyzer (Cisco's port mirroring)
- **IPFIX**: IP Flow Information Export
- **NGFW**: Next-Gen Firewall

**Commands**

Port mirroring on a Cisco switch. The first line picks the port to copy, the second sends the copy to the port I'm capturing on.

```text
monitor session 1 source interface fastEthernet0/1
monitor session 1 destination interface fastEthernet0/2
```

**In my own words**

- Logs = a summary of the connection. Packets = the actual content. Need both.
- WIN-016 (a host in the lab): random subdomains + TXT queries to one domain = DNS tunneling.
- Each layer hides something:
  - Sequence number jump can mean **session hijacking**
  - Overlapping fragment offsets can mean IDS evasion
  - One MAC on many IPs can mean **ARP poisoning**
- **North-South** = through the firewall. **East-West** = inside the LAN, where lateral movement happens.
- SMB auth with Kerberos: TGT from KDC → service ticket → SMB session.

**What worked / didn't**

- Tap = no performance hit. Mirroring can slow under load.
- Full capture is huge. 1 Gbps for a day ≈ 10.8 TB.

---

## Wireshark: The Basics

**Acronyms**

- **PCAP**: Packet Capture
- **IDS**: Intrusion Detection System (Wireshark isn't one)
- **OSI**: Open Systems Interconnection model

**Filters**

| Filter | What it does |
|---|---|
| `http` | Protocol by name |
| `tcp.port == 80` / `udp.port == 53` | By port |
| `ip.addr == 192.168.1.2` | By IP |

**In my own words**

- 3 panes: list (summary), details (breakdown by layer), bytes (hex/ASCII).
- The details pane layers line up with OSI: frame, MAC, IP, TCP/UDP, app protocol, app data.
- Marks disappear on close. Comments stay in the file.
- If you can click it, you can filter it.
- Follow Stream rebuilds the convo. Server = blue, client = red.

**What worked / didn't**

- Find Packet misses stuff if you search the wrong pane.
- Follow Stream auto-applies a filter. Hit X to get all packets back.

---

## Wireshark: Packet Operations

**Acronyms**

- **IEEE**: Institute of Electrical and Electronics Engineers (MAC vendor lookup)
- **AS**: Autonomous System (shows up in GeoIP)

**Capture filter vs display filter**

| Syntax | Type |
|---|---|
| `tcp port 80` | Capture filter |
| `tcp.port == 80` | Display filter |

**Display filters**

| Filter | What it does |
|---|---|
| `!(ip.src == 10.10.10.222)` | Excludes an IP. The safe way to negate. |
| `dns.flags.response == 0` | DNS queries. `== 1` is responses. |
| `dns.qry.type == 1` | A records |
| `http.server contains "Apache"` | Case-sensitive match |
| `http.request.uri matches "[.](php\|html)"` | Case-insensitive regex |
| `tcp.port in {80, 443, 8080}` | Set of values |
| `string(frame.number) matches "[13579]$"` | Odd frames |

I use `!( )` instead of `!=` because older Wireshark versions marked `!=` as deprecated. It gave confusing results on fields that show up twice in a packet, like `ip.addr`.

**In my own words**

- Hit Statistics first (Conversations, Protocol Hierarchy). Build a hypothesis, then filter.
- Capture and display filters are different syntax. Not interchangeable.
- `ip.addr` = either direction. `ip.src` / `ip.dst` = one direction.
- Profiles save colors and buttons per type of investigation.

**What worked / didn't**

- The GeoIP map needs internet. The lab box doesn't have it.
- The filter bar color tells you if it's valid: green good, red broken, yellow sketchy.

---

## Wireshark: Traffic Analysis

**Acronyms**

- **MITM**: Man in the Middle
- **ARP**: Address Resolution Protocol
- **DHCP**: Dynamic Host Configuration Protocol
- **NBNS**: NetBIOS Name Service
- **ICMP**: Internet Control Message Protocol
- **TLS / SSDP**: Transport Layer Security / Simple Service Discovery Protocol

**Interpreting connection attempts**

A TCP window size alone cannot identify a scanner. Compare complete handshakes, resets, response patterns and timing across the capture before attributing the traffic.

**Other filters**

| Filter | What it finds |
|---|---|
| `arp.duplicate-address-detected` | ARP poisoning: one IP claimed by more than one MAC |
| `dhcp.option.dhcp == 3` | DHCP request (hostname is option 12) |
| `kerberos.CNameString and !(kerberos.CNameString contains "$")` | Users only, no computer accounts |
| `data.len > 64 and icmp` | Oversized ICMP payloads, possible ICMP tunneling |
| `dns.qry.name.len > 15 and !mdns` | Long query names, a DNS tunneling hint |
| `ftp.response.code == 530` | Failed FTP logins |
| `tls.handshake.type == 1` | TLS Client Hello, useful for SNI |

**In my own words**

- Connect vs SYN scan comes down to window size.
- ARP case: the MAC ending in "b4" claimed the gateway, flooded ARP, and got all the HTTP. That's the attacker.
- `$` at the end of a Kerberos name = a computer, not a person.
- Never whitelist a user agent. Look for typos like "Mozlilla".
- The Log4j attack in the lab started with a POST. Look for `jndi:ldap` and `Exploit.class`.

**What worked / didn't**

- Expert Info only flags the second duplicate MAC, so you still have to figure out which is fake.
- Adding MAC columns is what exposed the MITM. The IP view looked normal.
- HTTPS keys have to be dumped during capture with **SSLKEYLOGFILE**. Can't make them after.

---

## NetworkMiner

**Acronyms**

- **NTLM**: NT LAN Manager (Windows authentication)
- **OSINT**: Open Source Intelligence
- **RDP**: Remote Desktop Protocol

**In my own words**

- Quick overview tool. Skim here, go deep in Wireshark.
- Does **OS fingerprinting** (Satori + p0f) and host categorization. Wireshark doesn't.
- The credentials tab pulls NTLM and Kerberos hashes, cookies, and FTP/SMTP/IMAP creds. The hashes can be cracked with Hashcat or John.
- Not an IDS, but flags EternalBlue and spoofing.

**What worked / didn't**

- Sniffer mode is Windows only and unreliable.
- Struggles with big PCAPs, limited filtering.
- Keywords don't show until you reload the case files.
- v2.7 catches MAC conflicts. v1.6 has the frames and cleartext tabs.

---

## Completed

![All five traffic analysis rooms checked off](images/07-completion-1.jpg)

*Network Traffic Basics, the three Wireshark rooms and NetworkMiner, all checked off.*

---

## Takeaway

Logs give me the summary, packets give me the content. Capture filters and display filters are different syntax, and that tripped me up more than once.

## Analyst review

Use the stream and timestamps to connect a request with its response.

### From my study notes

- IEEE: Institute of Electrical and Electronics Engineers (MAC vendor lookup)

### Investigation notes

A packet capture can show a conversation without establishing who initiated the action on the endpoint. I’d record the stream, timestamps, direction and capture location, then correlate the connection with a local process if endpoint records are available.
