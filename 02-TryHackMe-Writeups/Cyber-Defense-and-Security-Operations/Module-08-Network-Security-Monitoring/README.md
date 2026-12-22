# Network Security Monitoring

TryHackMe | Cyber Defense and Security Operations path | Tools: Linux CLI (grep, cut, sort, uniq), Kibana, Splunk, Wireshark, Zeek conn logs

Defending the perimeter with firewall, IDS, VPN and WAF logs, telling good scans from bad ones, and catching data exfiltration. I traced a full attack chain by pivoting on IPs, classified scans in Kibana, and hunted DNS, FTP, HTTP and ICMP exfil in Splunk and Wireshark.

**Rooms covered:** Network Security Essentials, Network Discovery Detection, Data Exfiltration Detection

**On this page:** [Network Security Essentials](#network-security-essentials) | [Initech Corp investigation](#the-initech-corp-investigation) | [Network Discovery Detection](#network-discovery-detection) | [Data Exfiltration Detection](#data-exfiltration-detection) | [Acronyms](#new-acronyms-and-terms) | [Command cheat sheet](#command-cheat-sheet) | [Completed](#completed) | [Takeaway](#takeaway)

---

## Network Security Essentials

### What's on a network

A network is an organized setup where devices connect to share data and resources. If I know what each piece is supposed to do, it's easier to notice when something's acting weird.

| Component | What it does | Why attackers care |
|---|---|---|
| **Workstations (Endpoints)** | Where people do their daily work | Easiest way in (phishing, sketchy downloads) |
| **File & Database Servers** | Store the company's data | Prime targets for ransomware and data theft |
| **Application Servers** | Web, email, VPN | Internet-facing, so they get scanned nonstop |
| **Active Directory (AD)** | Controls users, groups, and access | One domain admin account = you own everything |
| **Routers & Switches** | Routers connect networks, switches connect devices inside one | Can intercept or reroute traffic |
| **Firewalls** | Sit between the inside and the internet | Their logs often show an attack first |

- **Endpoints** get less monitoring than servers, so attackers use them as a launch point for **lateral movement**.
- Endpoint logs show a bad process running, but **network logs might catch the C2 connection first.**
- For AD, watch for **password spraying**, odd-hour logins, and accounts touching things they normally don't. Hits close to home with my IAM work.

### Host logs vs network logs

**You can't defend what you can't see.** Visibility comes down to two kinds of logs:

- **Host-centric logs:** what happened *on* a machine. OS logs, app logs (Apache, Nginx, MySQL), and security tools (antivirus, EDR, **HIDS**).
- **Network-centric logs:** what happened *between* machines. Source/destination IP, port, protocol, allowed or blocked. The **when, where, and how**.

Network logs come from:

- **Firewall:** every allowed or blocked connection. First stop for outside attempts.
- **IDS/IPS:** matches **signatures** (known attacks) or flags **anomalies** (stuff that looks off).
- **Routers/Switches:** **flow data**: who talked to who, how long, how much.
- **Web proxy:** every site visited. Great for catching data leaving.
- **VPN:** who connected remotely, from where, and when.

Analogy that stuck: host logs are **what happened inside the room**, network logs are **who walked in and out of the building**.

### The perimeter

The **perimeter** is the line between the **trusted** internal network and the **untrusted** internet. It's the front door.

- It's a bunch of controls working together: firewalls, routers/gateways, a **DMZ**, and VPN gateways. Now it includes cloud connections and virtual gateways too.
- The **DMZ** is a buffer zone for public-facing servers, so the internet never touches internal servers directly.
- A weak perimeter lets attackers hit exposed **RDP, SMB, MySQL, or SSH**, scan the network, brute-force logins, and sneak data out.

My job at the perimeter: check what the firewall allowed **and** blocked, flag scans and brute-force, watch **outbound** traffic, and know what *should* be exposed so I can spot what shouldn't.

### Spotting patterns

Monitoring the perimeter comes down to spotting patterns:

| Pattern | What it usually means |
|---|---|
| One source hitting **lots of ports or machines** | **Port scanning** |
| One source hitting **one target over and over** | **Brute-force** |
| Traffic going out at **perfectly regular times** | **Malware beaconing (C2)** |

- **Port scan:** one outside IP tried ports 21, 22, 23, 25, and 53 on the same machine, about one per second.
- **WAF logs:** filter on `action=BLOCK` and the WAF labels the attack for you: **SQLi**, **XSS**, or **Directory Traversal** (`../../../../etc/passwd`).
- **VPN brute-force:** a flood of `FAILED_AUTH` against generic usernames like `admin` and `guest`. **Grouping by source IP** made the attacker stick out.

An alert that says **why** it fired is way more useful than a plain firewall block.

### The Initech Corp investigation

This one pieced together a full attack chain from firewall, IDS, and VPN logs:

1. **Recon:** outside IP probing internal hosts on 21, 22, 23, 445, and 3389
2. **Initial access:** VPN brute-force on a **service account**, then a successful login and an internal VPN IP
3. **Lateral movement:** that IP poking other hosts over **SSH, SMB, and RDP**, with SMB exploit alerts firing
4. **C2:** an internal host checking in with an outside IP on **port 4444** (Metasploit's default listener, huge red flag outbound)
5. **Exfiltration:** **large HTTP POST uploads** over 80 and 8080 to blend in with web traffic

The workflow: find a sketchy IP in one log, search for it in the next, keep following it. Every answer becomes the next search.

---

## Network Discovery Detection

### Good scanning vs bad scanning

Before attackers break in, they map the **attack surface**: everything exposed to the internet. They want reachable assets, IPs, open ports, OS, services, and **service versions**, since an old version might have a known exploit.

The catch is **defenders do the same thing** to inventory assets, close unnecessary ports, and confirm patches. Search engines and researchers scan constantly too. So the SOC's real challenge is telling **good scanning from bad**:

- **Allowlist** known internal and harmless external scanners
- Use **Threat Intelligence** to flag known-bad IPs
- Since TI misses new attackers, many teams use it to **raise severity** rather than as the only trigger, and keep general scan rules running too

### External vs internal scans

Where a scan comes from changes everything:

**External scanning** (outside IP → our public assets)

- Attacker is still in **Reconnaissance** on MITRE ATT&CK, no foothold yet
- **Low severity.** Block the IP at the firewall, though they can come back from a new one

**Internal scanning** (private IP → private IPs)

- Attacker **already has a foothold** and is in **Discovery**, gearing up for lateral movement
- **High severity.** Confirm it's not an authorized scan, then escalate to **Incident Response**
- Blocking an IP isn't enough. The host needs a real investigation and **root cause analysis**

### Horizontal vs vertical scans

Port scans come in two styles:

| Type | What it looks like in logs | Why |
|---|---|---|
| **Horizontal** | Same source, **same port**, many destination IPs | Finding every machine with one specific port open |
| **Vertical** | Same source, **same destination**, many ports | Fingerprinting one valuable target |

- **WannaCry** is the classic horizontal example: it hunted for **port 445** to exploit an **SMBv1** bug.
- Easy way to remember: **horizontal = one port, many hosts. Vertical = one host, many ports.**

### How the scans work under the hood

- **Ping sweep:** ICMP echo to a range of hosts. Reply = online. Easy to shut down since many orgs block ICMP.
- **TCP SYN scan:** sends a SYN, and a SYN-ACK back means the port is open. It never finishes the handshake, so it's **stealthier** than a full connection.
- **UDP scan:** sends an empty UDP packet. ICMP "port unreachable" = closed. No reply = *maybe* open. Slow and unreliable.

In the logs, the `message` field was a full **Zeek** conn log. The **`conn_state`** field tells you how a connection ended:

| `conn_state` | Meaning |
|---|---|
| **S0** | SYN sent, never got a reply (classic SYN scan sign) |
| **REJ** | Rejected |
| **SF** | Normal, finished cleanly |

The `history` field shows the packets seen. A lone `S` means just a SYN.

---

## Data Exfiltration Detection

### How exfiltration works

**Data exfiltration** is moving data out of an organization to somewhere the attacker controls. It can be an **insider** or an outsider using malware or stolen credentials. Motives include money, espionage, **double extortion** (steal then encrypt, like DarkSide), sabotage, and recon for future attacks.

It usually follows the same flow:

1. **Collection:** find the good files
2. **Staging:** compress, encrypt, or encode them (ZIP, RAR, base64, even **steganography**)
3. **Transport:** network, USB, cloud, or a hidden channel
4. **C2 coordination:** confirm the data arrived

### Where to look

| Source | What to watch | Logs |
|---|---|---|
| **Network** | HTTP, FTP, DNS, ICMP | Proxy, firewall, NetFlow, DNS logs |
| **Host** | PowerShell `Invoke-WebRequest`, rclone, awscli, curl/wget, USBs | Sysmon/EDR, Windows Security, Linux auditd and shell history |
| **Cloud** | S3, Azure Blob, Drive sharing | CloudTrail, Azure Activity, GCP Audit |
| **Insider tools** | Slack, Teams, Dropbox | Audit and mail logs |

Event IDs worth memorizing:

| Event ID | What it means |
|---|---|
| **Sysmon 1** | Process created |
| **Sysmon 3** | Network connection |
| **Sysmon 11** | File created |
| **Windows 4663/4656** | File access |

Big takeaway: no single alert catches exfil. It's about **correlating** host, network, and cloud logs to answer **who, what, how, and where**.

### DNS tunneling

**DNS tunneling** stuffs data into the DNS queries themselves, since DNS is allowed out of basically every network.

- Data gets encoded into the **subdomain**, like `<encoded-chunk>.attackerdomain.com`
- The attacker owns that domain's name server, so every query lands on their box
- **TXT records** are a favorite because they carry more data

Red flags:

- Tons of queries to **one external domain**
- **Really long** query names (60 to 100+ characters)
- Base64-looking gibberish
- Rare record types (**TXT, NULL**)
- Lots of **NXDOMAIN** or unanswered queries
- Queries at regular intervals

### FTP

**FTP** sends everything in **cleartext**, which is bad for the company but great for me since I can read it all.

- Attackers use misconfigured servers and **compromised credentials**, especially service or guest accounts
- Key commands: **`USER`/`PASS`** (plaintext login), **`STOR`** (upload, the exfil one), **`RETR`** (download), **`PASV`** (opens a data channel on a random high port)
- Red flags: repeated or large `STOR` uploads, big transfers to unusual IPs, after-hours activity, weird usernames

### HTTP

**HTTP** exfil hides in normal web traffic.

- **POST uploads** with data in the body, or **GET requests** with small chunks in the URL (**low-and-slow**)
- Hiding in **custom headers** like `X-Data: <base64>`
- **Chunked/multipart** uploads to stay under size limits
- **HTTPS** encrypts the payload, so catching it takes **TLS inspection** or looking at **SNI** and metadata
- Staging on Dropbox, GitHub, or Gist

Red flags: unusually **large POSTs** to unknown hosts, low-reputation domains, and lots of small requests followed by **one big upload**.

### ICMP

**ICMP** exfil hides data in ping **payloads**, since ICMP is usually allowed and barely inspected.

- Encoded data goes into **Echo Request (type 8)** or **Echo Reply (type 0)**, sometimes rarer types like **Timestamp (13/14)**
- Red flags: one host pinging the **same external IP** over and over, oversized pings, base64-looking payloads, evenly spaced pings of the same size

---

## New acronyms and terms

- **HIDS:** Host-based Intrusion Detection System
- **RCA:** Root Cause Analysis
- **NGFW:** Next-Generation Firewall
- **ASN:** Autonomous System Number (identifies who owns a block of IPs)
- **DLP:** Data Loss Prevention
- **SNI:** Server Name Indication (domain name visible in a TLS handshake, even when the traffic is encrypted)
- **NXDOMAIN:** DNS response meaning "that domain doesn't exist"
- **TXT / NULL records:** DNS record types that can hold arbitrary data
- **PASV:** FTP passive mode
- **ADS:** Alternate Data Stream (hidden data attached to files on Windows NTFS)
- **Zeek:** network monitoring tool that turns traffic into structured logs

---

## Command cheat sheet

### Linux log analysis

The building blocks:

```bash
head -n2 file.csv                 # preview the header and first line
grep "BLOCK" firewall.log         # only matching lines (grep -n adds line numbers)
cut -d' ' -f5                     # -d = separator, -f = field number to keep
cut -d: -f1                       # split on colon, keep just the IP
sort | uniq -c | sort -nr         # count unique values, biggest first
tr -d '"'                         # strip quotes out of CSV values
```

Put together:

```bash
# noisiest IP
grep "BLOCK" firewall.log | cut -d' ' -f5 | cut -d: -f1 | sort | uniq -c | sort -nr

# scan patterns in the discovery CSVs (f3 = src IP, f5 = dest IP, f6 = dest port)
cut -d',' -f3,5 file.csv | sort | uniq -c | sort -nr    # big count on one pair = likely vertical
cut -d',' -f3,6 file.csv | sort | uniq -c | sort -nr    # one port hit a lot = likely horizontal
```

### Splunk

`localhost:8000` → Search & Reporting, time range **All Time**.

Start with everything in the index:

```spl
index="network_logs"
```

DNS exfil:

```spl
index="data_exfil" sourcetype="DNS_logs" | stats count by src_ip
```

```spl
index="data_exfil" sourcetype="DNS_logs" | stats count by query | sort -count
```

```spl
index="data_exfil" sourcetype="DNS_logs" | where len(query) > 30
```

HTTP exfil:

```spl
index="data_exfil" sourcetype="http_logs" method=POST
| stats count avg(bytes_sent) max(bytes_sent) min(bytes_sent) by domain
| sort - count
```

```spl
index="data_exfil" sourcetype="http_logs" method=POST bytes_sent > 600
| table _time src_ip uri domain dst_ip bytes_sent
| sort - bytes_sent
```

- `stats count by` groups and counts, like `sort | uniq -c`
- `sort -count` puts the highest on top
- `where len(field) > N` filters by string length
- `table` picks which columns to show

### Kibana

`http://MACHINE_IP:5601` → Discover → Data View **All logs** → **Search entire time range**.

- Click **+** next to a field to add it as a column
- Use filter in/out on values to narrow down
- Ping sweep: `network.protocol` = ICMP
- SYN scan: `zeek.conn.conn_state` = `S0`

### Wireshark

| Protocol | Filter | What it does |
|---|---|---|
| DNS | `dns.flags.response == 0` | Queries only |
| DNS | `dns && frame.len > 70` | Bigger packets (rough filter) |
| DNS | `dns.qry.name.len > 60` | Filters on name length directly, more accurate |
| DNS | `dns && dns.qry.name contains "x"` | One domain |
| FTP | `ftp \|\| ftp-data` | FTP commands and file data |
| FTP | `ftp.request.command == "USER" \|\| ftp.request.command == "PASS"` | Logins |
| FTP | `ftp contains "STOR"` | Uploads |
| FTP | `ftp && frame.len > 90` | Bigger FTP packets |
| HTTP | `http.request.method == "POST" and frame.len > 750` | Large POST uploads |
| ICMP | `icmp.type == 8 and frame.len > 100` | Oversized echo requests |

Right-click a packet → **Follow → TCP/HTTP Stream** to read the full conversation and file contents.

---

## Completed

![All three network security monitoring rooms checked off](images/08-completion-1.jpg)

*Network Security Essentials, Network Discovery Detection and Data Exfiltration Detection, all checked off.*

---

## Takeaway

**What I did:** read raw firewall, IDS, VPN, and WAF logs with Linux command line tools; traced a full attack chain by pivoting on IPs; used Kibana to classify scan types; and hunted DNS, FTP, HTTP, and ICMP exfil in Wireshark and Splunk, confirming log findings against the actual packets.

**What worked / what didn't:**

- `uniq` only merges **adjacent** duplicates. Some of the room's commands skip `sort` first, which splits the counts.
- `cut` field numbers change per log. In the discovery CSVs, a comma inside the timestamp shifted every column by one. Always `head` the file first.
- Forgot to set the time range to **All Time** in both Kibana and Splunk and thought the logs were empty.
- Size thresholds take trial and error. HTTP POSTs over 500 bytes were still noisy, and 750 narrowed it to one hit.
- Finding something in Splunk, then confirming it in the pcap, gave me the full picture.

**What surprised me:**

- C2 beacons fired **every 6 hours like clockwork**, and uploads ran every 4. Seeing "regular intervals" in real timestamps made it click.
- **Context decides severity.** The same scan is low priority from outside and an incident from inside.
- **Service and guest accounts** were behind both the VPN breach and the FTP exfil. Neglected accounts are a real risk, which lines up with my IAM work.
- Every "always allowed" protocol (DNS, HTTP, ICMP) is exactly what attackers abuse.
- The room says a normal ping is ~74 bytes, which is true for **Windows**. A default **Linux** ping is 98, barely under the 100-byte cutoff.

## Analyst review

Check the traffic direction, sensor location and capture gaps before interpreting missing packets.

### From my study notes

- Host-centric logs: what happened on a machine. OS logs, app logs (Apache, Nginx, MySQL), and security tools (antivirus, EDR, HIDS).

### Investigation notes

If a sensor stops reporting after a network change, a sudden drop in alerts can be misleading. I’d compare traffic volume on either side of the change, check the sensor health logs and confirm that a known benign transaction still reaches the sensor.
