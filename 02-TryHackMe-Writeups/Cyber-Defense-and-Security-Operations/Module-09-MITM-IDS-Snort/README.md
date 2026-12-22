# Network Security Monitoring II: MITM, IDS and Snort

TryHackMe | Cyber Defense and Security Operations path | Tools: Wireshark, Snort 2, Snort 3

How a man-in-the-middle attack looks in a packet capture, how an IDS detects things, and how to write Snort rules. I traced a chained ARP spoof, DNS spoof and SSL strip attack in Wireshark, then ran Snort on live and saved traffic with my own rules.

**On this page:** [Hands-on work](#hands-on-work) · [Man-in-the-Middle Detection](#man-in-the-middle-detection) · [IDS Fundamentals](#ids-fundamentals) · [Snort](#snort) · [Rule format](#rule-format) · [What worked and what didn't](#what-worked-and-what-didnt) · [Takeaway](#takeaway)

**Rooms covered:** Man-in-the-Middle Detection, IDS Fundamentals, Snort

## Hands-on work

- Found the fake gateway MAC by filtering every ARP reply that claimed the gateway IP.
- Caught spoofed DNS answers coming from something other than the real resolver.
- Saw an SSL strip turn an HTTPS login into a plaintext POST.
- Ran Snort in sniffer, packet logger and IDS modes, and against saved PCAPs.
- Wrote custom rules with the `content`, `flags`, `id` and `sameip` options.

## Man-in-the-Middle Detection

### What MITM is

- A **MITM (Man-in-the-Middle)** attack is when an attacker sits between a user and a site and reads or changes the traffic.
- The usual goal is stealing **credentials**.

### ARP spoofing

- **ARP (Address Resolution Protocol)** matches IP addresses to MAC addresses on a local network.
- ARP has **no authentication**, so anyone can say "the gateway is at MY MAC."
- Once the victim believes it, their traffic goes through the attacker first.

**Red flags:** one IP with **two MACs**, and lots of **gratuitous ARP** (replies nobody asked for).

Every reply claiming to be the gateway. The fake MAC shows up here:

```text
arp.opcode == 2 && arp.src.proto_ipv4 == 192.168.10.1
```

One IP mapped to more than one MAC:

```text
arp.duplicate-address-detected
```

### DNS spoofing

- **DNS** turns site names into IPs, like a phone contact list.
- The attacker answers the victim's DNS query with **their own IP**, so the victim lands on a fake site.

**Red flags:** **two answers to one query**, or an answer from an IP that **isn't the real DNS server** (8.8.8.8 here).

Answers that didn't come from the real DNS server:

```text
dns.flags.response == 1 && ip.src != 8.8.8.8 && dns.qry.name == "corp-login.acme-corp.local"
```

### SSL stripping

- The attacker downgrades the victim from **HTTPS to HTTP**, so everything is sent in **cleartext**.

**Red flag:** a site that normally uses TLS suddenly shows up as plain HTTP.

The victim's plain HTTP traffic to the attacker, including the login POST in plaintext:

```text
http && ip.src == <victim IP> && ip.dst == <attacker IP>
```

## IDS Fundamentals

- A **firewall** is the gatekeeper. An **IDS (Intrusion Detection System)** is the security camera inside.
- **An IDS only alerts. It doesn't block.**

**Where it runs:**

- **HIDS (Host IDS):** on one host.
- **NIDS (Network IDS):** watches the whole network.

**How it detects:**

- **Signature-based:** matches known attacks. It's fast but **misses zero-days**.
- **Anomaly-based:** learns normal traffic (the **baseline**) and flags anything different. It **can catch zero-days**, but you get more **false positives**.
- **Hybrid:** uses both.

## Snort

### IDS vs IPS

- **IDS** detects and alerts. **IPS (Intrusion Prevention System)** detects and **blocks**.
- **NIDS/NIPS:** network. **HIDS/HIPS:** one machine.
- **NBA (Network Behaviour Analysis):** needs a training period called **baselining** before it works.

**Four ways to use it:** Sniffer (view traffic), Packet Logger (save it), IDS/IPS (alert or block using rules), and PCAP investigation (run rules on saved traffic).

### Main commands

| Command | What it does |
|---|---|
| `sudo snort -T -c /etc/snort/snort.conf` | Tests the config. `-T` means test and `-c` points to the config file. |
| `sudo snort -v -d -e` | Sniffer mode. `-v` shows headers, `-d` shows the payload, `-e` shows link-layer info. |
| `sudo snort -dev -l .` | Logs packets to the current folder. `-l` sets the log folder. |
| `sudo snort -r snort.log.<number> -n 10` | Reads a log file. `-r` reads and `-n` stops after that many packets. |
| `sudo snort -c local.rules -A console -l . -r file.pcap` | Runs rules against a PCAP. `-A` sets the alert mode (console, fast or full). |
| `-q` | Quiet mode, no banner. |
| `cat alert \| grep "keyword" \| wc -l` | Counts the lines in the alert file that match a keyword. |

### Rule format

A ping detector, and a rule that matches `GET` in web traffic no matter the case:

```text
alert icmp any any -> $HOME_NET any (msg:"Ping Detected"; sid:1000001; rev:1;)
alert tcp any any -> $HOME_NET 80 (msg:"HTTP GET Detected"; content:"GET"; nocase; sid:1000002; rev:1;)
```

- **Action:** `alert`, `log`, `drop` or `reject`
- **Protocol:** `ip`, `tcp`, `udp` or `icmp`
- **Source, then direction, then destination.** `->` means one way and `<>` means both ways.
- `!` means **NOT**, like `!21`
- **msg:** the text in the alert
- **sid:** a unique ID. Our own rules should be **1,000,000 or higher**.
- **rev:** the revision number. **Bump it every time you edit the rule.**

**Useful options:**

| Option | What it matches |
|---|---|
| `content:"GET";` | Text in the payload. It's case sensitive, so add `nocase;` to ignore case. |
| `flags:S;` | TCP flags. **S** = SYN, **A** = ACK, **P** = PSH, so `flags:PA;` means Push-Ack. |
| `id:12345;` | The IP ID field. |
| `sameip;` | Source and destination IP are the same. |

Rules go in `/etc/snort/rules/local.rules`.

### What worked and what didn't

- **Clear the old alert and log files** and **comment out old rules with `#`** between exercises, or your counts will be off.
- On the `sameip` exercise, using `ip` caught too much. Filtering **TCP and UDP** fixed it.
- Build rules **one option at a time** so errors are easy to spot.

## Completed

![TryHackMe checklist showing Man-in-the-Middle Detection, IDS Fundamentals and Snort completed](images/09-completion-1.jpg)

*All three rooms finished.*

## Takeaway

None of the three MITM steps is that strong alone. Chained together, they turned a TLS-protected login into a plaintext password.

**What else surprised me:** the IDS Fundamentals room uses **Snort 3** (`snort.lua`), while the Snort room uses **Snort 2** (`snort.conf`).

## Analyst review

A signature match needs packet context and a check for expected activity.

### From my study notes

- Signature-based: matches known attacks. It’s fast but misses zero-days.
- What surprised me: This room uses Snort 3 (snort.lua), while the Snort room uses Snort 2 (snort.conf).
- NBA (Network Behaviour Analysis): needs a training period called baselining before it works.
- sid: a unique ID. Our own rules should be 1,000,000 or higher.

### Investigation notes

If the same signature fires across many hosts just after a software update, I’d compare the destination and request details with the deployment schedule. Any proposed suppression needs a narrow scope, an owner and an expiry so it doesn’t hide unrelated traffic later.
