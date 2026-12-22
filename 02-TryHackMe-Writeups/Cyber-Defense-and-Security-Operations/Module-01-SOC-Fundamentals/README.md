# SOC Fundamentals

TryHackMe | Cyber Defense and Security Operations path

How a SOC is built, who does what on the blue team, and why people and systems are both attack vectors. I also went back over the networking basics every analyst needs: the OSI model, TCP and UDP, and the common ports.

**Rooms covered:** Junior Security Analyst Intro, SOC Role in Blue Team, Humans as Attack Vectors, Systems as Attack Vectors, Networking Concepts

**On this page:** [SOC roles](#soc-roles-and-teams) | [Humans as attack vectors](#humans-as-attack-vectors) | [Systems as attack vectors](#systems-as-attack-vectors) | [Networking concepts](#networking-concepts) | [Common ports](#common-protocols-and-ports) | [Completed](#completed) | [Takeaway](#takeaway)

---

## SOC roles and teams

SOC stands for **Security Operations Center**. It's made up of a lot of different roles:

- SOC Analyst
- SOC Engineer
- SOC Manager
- Incident Responder, and more

Where the teams fit:

- **Red Team**: the offensive side. Offensive security experts, pentesters or ethical hackers who look for security issues.
- **Blue Team**: the defensive side. SOC analysts, engineers and incident responders.
- **GRC Team**: specialists who manage policies and make sure the company complies with regulations.
- **CISO**: the top security role in a company. They're responsible for the whole security program.

### MSSP vs internal SOC

| MSSP | Internal SOC |
|---|---|
| Manages security for many companies | Protects one company |
| Has to work across many customer environments | Works with a smaller set of tools |
| Sees many more breaches and attacks that have to be handled | Sees only what hits its own network |

---

## Humans as attack vectors

- Humans are the weakest link in cybersecurity.
- When attackers target a person, what they're really after is access.
- **Social engineering**: a tactic that manipulates human psychology.
- **Impersonation**: pretending to be someone else.
- **Mitigation**: preventing an attack or reducing the chance of one.
- To train employees, companies run **security awareness training**. It's the main mitigation on the people side.

---

## Systems as attack vectors

- Some attacks happen without any human stepping in.
- A single breach can have disastrous consequences.
- **Vulnerability**: a security flaw that can be exploited.
- Known vulnerabilities get an ID (a CVE number) so everyone is talking about the same flaw.
- **Supply chain attack**: malware that comes in through a trusted app.
- **Patching** is how you respond to vulnerabilities once they're detected.
- **Penetration testing**: an authorized attack to find misconfigurations and weaknesses before a real attacker does.

---

## Networking concepts

### OSI model

The way I remember it, from Layer 1 up to Layer 7: **P**lease **D**o **N**ot **T**hrow **S**pinach **P**izza **A**way.

| Layer | Name | What it does | Examples |
|---|---|---|---|
| L1 | Physical | The actual medium the bits travel over | Electrical, optical and wireless signals |
| L2 | Data Link | Moves data reliably between two devices on the same network segment | Ethernet (802.3), Wi-Fi (802.11) |
| L3 | Network | Logical addressing and routing between networks | IP, ICMP, IPsec |
| L4 | Transport | End-to-end communication and splitting data into segments | TCP, UDP |
| L5 | Session | Sets up, maintains and synchronizes sessions | NFS, RPC |
| L6 | Presentation | Encoding, encryption and compression | Unicode, MIME, JPEG, PNG, MPEG |
| L7 | Application | Gives applications their network services | HTTP, FTP, DNS, POP3, SMTP, IMAP |

### Looking up an IP address

`ipconfig` looks up IP addresses on Windows. It shows the host's IP, subnet mask and default gateway, and `/all` adds the MAC address and DNS servers.

```powershell
ipconfig
ipconfig /all
```

### TCP vs UDP

| | TCP | UDP |
|---|---|---|
| Connection | Three-way handshake: SYN, SYN/ACK, ACK | No handshake, doesn't wait for confirmation |
| Trade-off | Reliable, in-order delivery, but takes longer | Fast, but nothing confirms the data arrived |
| Data unit | Segment | Datagram |
| Example | SMTP (Simple Mail Transfer Protocol) | Most DNS lookups |

- There are about 65,000 ports (0 to 65535).
- On Wi-Fi, IP packets are encapsulated inside a **frame**.

### Common protocols and ports

| Protocol | Port | What it's for |
|---|---|---|
| **FTP** (File Transfer Protocol) | 21 | Client-server file sharing. Files are downloaded from one central place. |
| **SSH** (Secure Shell) | 22 | Encrypted text-based login for managing a system. |
| **HTTP** (Hypertext Transfer Protocol) | 80 | How a browser pulls down web pages: text, images and video. |
| **HTTPS** (Hypertext Transfer Protocol Secure) | 443 | Same job as HTTP, but encrypted. |
| **SMB** (Server Message Block) | 445 | File sharing like FTP, but it can share devices such as printers too. |
| **RDP** (Remote Desktop Protocol) | 3389 | Remote login with a full visual desktop, where SSH only gives you text. |

---

## Completed

![Junior Security Analyst Intro room at 100 percent](images/01-completion-1.jpg)

*Junior Security Analyst Intro, 100% complete.*

![SOC Role in Blue Team room at 100 percent](images/01-completion-2.jpg)

*SOC Role in Blue Team, 100% complete.*

![Humans as Attack Vectors room at 100 percent](images/01-completion-3.jpg)

*Humans as Attack Vectors, 100% complete.*

![Networking Concepts room at 100 percent](images/01-completion-4.jpg)

*Networking Concepts, 100% complete.*

![Packets, frames, handshake and ports tasks all checked off](images/01-completion-5.jpg)

*Packets and frames, the three-way handshake, UDP and ports practicals, every task done.*

---

## Takeaway

Humans are still the weakest link. A lot of what a SOC catches starts with a person clicking something or a system nobody patched.

## Analyst review

Distinguish a queue, an escalation and a confirmed incident. Record who owns the next action.

### From my study notes

- Red Team: Offensive security experts, pentesters, or ethical hackers who look for security issues
- GRC Team: Specialists managing policies and ensuring compliance with regulations
- Blue Team: Defensive security experts like SOC analysts, engineers, or incident responders

### Investigation notes

A useful escalation gives the next analyst a question they can answer. For an unfamiliar sign-in, I’d include the account, the device, the UTC time and the reason the source looks unusual. A confirmed travel itinerary could change the decision. The next shift should know whether anyone has contacted the user yet.
