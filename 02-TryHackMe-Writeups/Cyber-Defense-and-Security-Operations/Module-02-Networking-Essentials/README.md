# Networking Essentials

TryHackMe | Cyber Defense and Security Operations path | Tools: nslookup, whois, ping, traceroute, telnet

The protocols a SOC analyst reads in logs every day: DHCP, ARP, DNS, HTTP, FTP, mail, TLS, SSH and VPNs. I looked up records and WHOIS data, talked to the core protocols by hand to see the raw commands, and compared the cleartext ones to their TLS and SSH versions.

**Rooms covered:** Networking Essentials, Networking Core Protocols, Networking Secure Protocols

**On this page:** [DHCP](#dhcp) | [ARP](#arp-bridging-layer-3-to-layer-2) | [Ping and traceroute](#ping-and-traceroute) | [Core protocols](#core-protocols) | [Ports to know](#ports-to-know) | [Secure protocols](#secure-protocols) | [VPN](#vpn-virtual-private-network) | [Takeaway](#takeaway)

---

## DHCP

Say I have an IP address at home, then I take my computer to a coffee shop. I need a new IP address there, and DHCP hands it out. It also tells my computer the gateway and the DNS server.

The four steps (DORA):

1. **Discover**: "Hey, is there a DHCP server, and where?"
2. **Offer**: "Hey yes, right here. Here is an IP for this network."
3. **Request**: a message saying I accept the offer.
4. **Acknowledge**: "Here is your new IP address."

---

## ARP: bridging Layer 3 to Layer 2

ARP connects Layer 3 addressing (IP) to Layer 2 addressing (MAC). It finds the MAC address that goes with an IP on the local network.

- Every frame has a source and a destination MAC address.
- An ARP Request goes to the broadcast MAC address, `ff:ff:ff:ff:ff:ff`, so every device on the local network sees it.
- The answers get saved in the **ARP cache**.

---

## Ping and traceroute

- **ping**: checks if I can reach an IP address, using ICMP.
- **traceroute**: discovers the routers between my system and a target, such as a website. It relies on ICMP replies from each router along the way.
- **TTL (Time to Live)**: the limit on how many routers a packet can go through. Each router lowers it by one. Traceroute uses that to find each hop.

```bash
ping <host>
traceroute <host>
```

---

## Core protocols

### DNS records

| Record | What it does |
|---|---|
| **A** | Maps a hostname to one or more IPv4 addresses |
| **AAAA** | Same thing for IPv6 |
| **CNAME** | Maps a domain name to another domain name |
| **MX** | Mail Exchange, says which mail server handles email for the domain |

`nslookup` looks up the IP address of a domain from the command line. Adding `-type` pulls a specific record.

```bash
nslookup www.example.com
nslookup -type=MX example.com
nslookup -type=TXT example.com
```

### WHOIS

I can look up the WHOIS record of a registered domain with an online service or with the `whois` command on Linux. It shows the registrar, the creation date and contacts (when they aren't hidden). A brand new domain is a red flag in phishing.

```bash
whois example.com
```

### HTTP and HTTPS

- **GET**: receive data from a server.
- **POST**: submit new data to a server.

### FTP: transferring files

| Command | What it does |
|---|---|
| `USER` | Sends the username |
| `PASS` | Sends the password |
| `RETR` | Retrieves (downloads) a file from the FTP server |
| `STOR` | Uploads a file from the client to the FTP server |

All of this is cleartext, so the login and the files can be read straight out of a capture.

### SMTP: sending email

SMTP stands for Simple Mail Transfer Protocol. The `DATA` command tells the server that the client is about to send the contents of the email message.

### POP3: receiving email

| Command | What it does |
|---|---|
| `USER` | Identifies the user |
| `PASS` | The user's password |
| `STAT` | Requests the number of messages and their total size |
| `LIST` | Lists all messages |
| `RETR` | Retrieves one message |

### IMAP: synchronizing email

IMAP keeps messages synchronized across multiple devices, because the mail stays on the server.

---

## Ports to know

**Very important:**

| Protocol | Transport | Port |
|---|---|---|
| TELNET | TCP | 23 |
| DNS | UDP or TCP | 53 |
| HTTP | TCP | 80 |
| HTTPS | TCP | 443 |
| FTP | TCP | 21 |
| SMTP | TCP | 25 |
| POP3 | TCP | 110 |
| IMAP | TCP | 143 |

---

## Secure protocols

### TLS and SSL

- **SSL** came first. It's the older protocol that TLS was built on, and TLS replaced it.
- **TLS** is the cryptographic protocol in use today. It runs on top of the transport layer (TCP) and protects the application data, which is how HTTP becomes HTTPS.
- A **self-signed certificate** should not be used to confirm that a server is authentic, because nobody but the owner vouches for it.

### HTTP on the wire

HTTP uses TCP on port 80, so it starts with a three-way handshake: SYN, SYN/ACK, ACK.

### SSH

**OpenSSH** is the open-source implementation of the SSH protocol. What SSH gives you:

- **Secure authentication**: supports public key and two-factor.
- **Confidentiality**: OpenSSH provides end-to-end encryption.
- **Integrity**: cryptography also protects the exchanged data from being changed on the way.
- **Tunneling**: SSH can create a secure "tunnel" to route other protocols through.

### SFTP and FTPS

Both keep file transfers secure over the network. **SFTP** runs over SSH, and **FTPS** is FTP protected with TLS.

---

## VPN (Virtual Private Network)

- The VPN client encrypts the traffic going into the tunnel, and the VPN server decrypts it.
- Everything in between is safe and secure.
- Once traffic leaves the VPN server for the internet, the VPN isn't protecting it anymore. Anything that isn't encrypted on its own (like plain HTTP) can be read from there.

Example: an employee works from home. Their computer becomes the VPN client, encrypts everything traveling to the main VPN server, and the server decrypts it.

---

## Completed

![Networking Essentials room with all tasks checked](images/02-completion-1.jpg)

*Networking Essentials, all tasks complete.*

![Networking Core Protocols room with all tasks checked](images/02-completion-2.jpg)

*Networking Core Protocols, all tasks complete.*

![Networking Secure Protocols room with all tasks checked](images/02-completion-3.jpg)

*Networking Secure Protocols, all tasks complete.*

---

## Takeaway

Knowing what normal looks like for each protocol (and its port) is what makes the weird stuff stand out later in Wireshark and the SIEM.

## Analyst review

Correlate address assignments with the time of the event before attributing an IP to a device.

### From my study notes

- IMAP: synchronize messages across multiple devices within network

### Investigation notes

The same address can belong to two laptops over the course of a day. I’d line up the lease interval with the event, then check the endpoint record for that device. If the only available address belongs to a shared gateway, the ticket should state that attribution is still open.
