# Wireshark Network Analysis Labs

Tools: Wireshark, `ping`, `tracert`, `ipconfig`

Packet analysis across seven areas, where I pulled core protocols apart one packet at a time. Some captures are my own traffic and some are provided practice traces. Reading raw traffic is the skill an analyst falls back on when a dashboard can't answer the real question: what exactly did this host send, to whom, and did the connection actually finish?

**On this page:** [HTTP and DNS](#http-and-dns) | [TCP](#tcp) | [NAT](#nat) | [ICMP](#icmp) | [DHCP](#dhcp) | [802.11 Wi-Fi](#80211-wi-fi) | [TLS](#tls) | [Why these matter](#why-these-matter)

| Topic | What it's good for in a SOC |
|---|---|
| HTTP and DNS | First capture, display filters, reading protocol layers |
| TCP | Handshakes, sequence numbers, round-trip time, throughput |
| NAT | Following traffic across a translated address |
| ICMP | Ping and traceroute, why ICMP has no ports |
| DHCP | Tying an IP address back to a host |
| 802.11 Wi-Fi | Beacons, association and authentication frames |
| TLS | The handshake and what stays visible when traffic is encrypted |

---

## HTTP and DNS

I captured my own traffic while loading a test page, `http://gaia.cs.umass.edu/wireshark-labs/INTRO-wireshark-file1.html`. The capture held HTTP, TCP and DNS. To get down to the one conversation I cared about, I used a display filter:

```text
ip.addr == <address>
```

I then opened an HTTP 200 OK and could see each layer stacked in the packet details: Ethernet, IP, TCP, then the HTTP response itself.

![HTTP 200 OK packet with every layer expanded](images/http-200-ok-packet.jpg)
*One HTTP 200 OK broken down layer by layer. My MAC addresses are blurred.*

What this packet shows:

- It came from `142.250.190.78` on port 80 to my machine on port 50024.
- The answer took about 19 ms from the request.
- It isn't the page I loaded. It's a 35-byte GIF from `google-analytics.com`, a tracking pixel that went out in the background. That's a good reminder that a capture always holds more than what you did on purpose.

---

## TCP

I looked at two uploads to the same test server, `gaia.cs.umass.edu`: one in a provided trace and one I captured myself.

| Trace | Client | Server |
|---|---|---|
| Provided trace | `192.168.1.102`, port 1161 | `128.119.245.12`, port 80 |
| My own upload | `192.168.86.197`, port 53712 | `128.119.245.12`, port 80 |

### The handshake

The SYN carries sequence number 0, and the `[SYN]` flag is what identifies it. The server answers with a SYN/ACK, also sequence number 0, with an acknowledgement of 1. That's one more than the client's sequence number. The `[SYN, ACK]` flags are what identify that one. Wireshark shows relative numbers here, which is why they start at 0.

![SYN and SYN/ACK packets](images/tcp-syn-and-syn-ack.jpg)
*The SYN from my machine and the SYN/ACK coming back from the server.*

After the handshake, the segment carrying the HTTP POST starts at sequence number 1.

### Sequence numbers, lengths and round-trip time

These are the six segments I pulled from my upload:

| Frame | Time (s) | Client port | Sequence number | Frame length (bytes) | What it is |
|---|---|---|---|---|---|
| 417 | 3.411797 | 53711 | 0 | 66 | SYN |
| 438 | 3.467617 | 53712 | 1 | 54 | ACK, no data |
| 466 | 3.491638 | 53711 | 1 | 54 | ACK, no data |
| 598 | 3.634483 | 53712 | 101448 | 1514 | Data |
| 599 | 3.634483 | 53712 | 102908 | 1514 | Data |
| 600 | 3.634483 | 53712 | 104368 | 1514 | Data |

![TCP segments during the file upload](images/tcp-upload-segments.jpg)
*Handshake packets followed by full-size data segments heading to the server.*

- There are two client ports in there, 53711 and 53712. My browser opened two connections at almost the same time, so you have to filter to one port before following the numbers.
- The data segments are 1514 bytes on the wire, and 1460 of that is actual data. The rest is headers. That's why the sequence number climbs by 1460 each time.

Round-trip time is when the ACK was received minus when the segment was sent:

| What I measured | RTT |
|---|---|
| Handshake on port 53712 (SYN to SYN/ACK) | about 55.7 ms |
| Handshake on port 53711 (SYN to my ACK) | about 79.8 ms |
| Each of the three data segments (frames 598 to 600) | 46.5 ms |

### Receive window

The smallest window value I noted was 297. The server's SYN/ACK set a window scale of 128, so a raw value of 297 works out to about 38,000 bytes of free buffer. If the window ever drops to 0, the sender has to stop, because the receiver has no space for more data.

### Retransmissions

I didn't notice any. I looked for the same data being sent twice. The sign to look for is a sequence number that repeats.

### How the receiver acknowledges data

The ACK number is the next byte the receiver expects, so one ACK can cover several segments. Receivers often ACK every other full segment, and that's normal (delayed ACKs). When packets are lost, you see duplicate ACKs instead, with the same number over and over.

### Throughput

Throughput is bytes sent divided by time. Between the SYN at 3.411888 and frame 600 at 3.634483, my upload got through 105,827 bytes in 0.222595 seconds. That's roughly 475,000 bytes per second, counting the time spent on the handshake.

### The sequence number graph

![TCP sequence number graph](images/tcp-sequence-graph.jpg)
*Stevens-style sequence graph for my upload, from the server's side of the conversation.*

This one is easy to misread, and I did at first. The title says `128.119.245.12:80` to my machine, so it plots what the **server** sent, not my upload. That's why it sits flat and then jumps at about 5.3 seconds, when the server finally sends its response. The graph for the provided trace was flat at 1 for the same reason. To see slow start, and where congestion avoidance takes over, you have to switch the graph to the client-to-server direction.

---

## NAT

This used two provided captures of the same client talking to Google: one taken on the home side of a NAT router and one on the ISP side.

### Home side

| What | Time (s) | Source | Destination |
|---|---|---|---|
| SYN | 7.075657 | `192.168.1.100:4335` | `64.233.169.104:80` |
| SYN/ACK | 7.108986 | `64.233.169.104:80` | `192.168.1.100:4335` |
| HTTP GET | 7.109267 | `192.168.1.100:4335` | `64.233.169.104:80` |

![Client side of the NAT router](images/nat-client-side.jpg)
*Home side: SYN, SYN/ACK and the HTTP GET from the private address.*

### ISP side

| What | Time (s) | Source | Destination |
|---|---|---|---|
| SYN | 6.613690 | `71.192.34.104:4337` | `64.233.169.104:80` |
| SYN/ACK | 6.668189 | `64.233.169.104:80` | `71.192.34.104:4338` |
| ACK | 6.871656 | `71.192.34.104:4337` | `64.233.169.104:80` |

![ISP side of the NAT router](images/nat-isp-side.jpg)
*ISP side: the router's public address has replaced the private one.*

### What changed and what didn't

- **Changed:** the client's address. `192.168.1.100` never shows up on the ISP side. The router swaps in its public address, `71.192.34.104`.
- **Stayed the same:** Google's address and port 80. On replies, source and destination are just flipped, which makes sense.
- **Inside the IP header:** version, header length and flags have no reason to change, but the checksum has to. It's calculated over the header, and the source address (and TTL) in that header changed.
- **The HTTP GET itself** isn't touched. NAT rewrites addressing, not the message.

The packets I pulled on the ISP side are from ports 4337 and 4338, not 4335. So they're neighboring connections from the same client, not the exact same one. The two captures also have different clocks, so you can't line them up by time alone.

### What didn't work

I couldn't find the 200 OK in either trace, even searching for it:

```text
http.response.code == 200
```

Wireshark was listing even the GET as plain TCP (`[PSH, ACK]`), so it wasn't decoding that traffic as HTTP. An `http` filter can't match a packet that Wireshark hasn't labeled as HTTP.

---

## ICMP

### Ping

I pinged a university web server in Hong Kong ten times and captured it.

```powershell
ping -n 10 www.ust.hk
```

![Ping command output](images/ping-command.jpg)
*Ten pings, no loss, 181 ms average round trip.*

The first packet shows my host at `192.168.86.234` and the destination at `143.89.12.134`.

There are no port numbers. ICMP isn't a transport protocol like TCP or UDP. It sits at the network layer for error and status messages, so there's no application port to deliver to.

![ICMP echo request](images/icmp-echo-request.jpg)
*Echo request: type 8, code 0.*

![ICMP echo reply](images/icmp-echo-reply.jpg)
*Echo reply: type 0, code 0, matched to its request frame.*

| Field | Request | Reply |
|---|---|---|
| Type | 8 | 0 |
| Code | 0 | 0 |
| Checksum (2 bytes) | `0x4d2b` | `0x552b` |
| Identifier (2 bytes) | 1 | 1 |
| Sequence number (2 bytes) | 48 | 48 |
| Data | 32 bytes | 32 bytes |

The identifier and sequence number do the job ports would normally do. They're how a reply gets matched to its request. Wireshark linked these two and showed a response time of 181.801 ms.

### Traceroute

Next I traced the route to a research institute in France, `128.93.162.83`.

```powershell
tracert www.inria.fr
```

Windows `tracert` sends the same type 8 echo requests, but starts with a TTL of 1 and raises it to reveal each hop. On Linux, traceroute uses UDP by default, so the IP protocol number would be 17 instead of 1.

![ICMP echo request sent by tracert](images/icmp-traceroute-probe.jpg)
*A tracert probe. It looks just like a ping, with a different sequence number and 64 bytes of data.*

- **Probe vs. ping:** very similar. Same type, code and identifier. The sequence number, checksum and data size are different.
- **Error packets:** when the TTL runs out, the router sends back an ICMP error. It has more in it than an echo packet, because it includes the original packet's IP header plus at least the first 8 bytes of what came after it. That's how the sender knows which packet failed.
- **The last three packets:** these are normal echo replies, not errors. The TTL was finally high enough to reach the destination, so the destination answered.

The first five hops are my home network and local providers, so I left those out. The rest:

| Hop | Times | Router |
|---|---|---|
| 6 | \*, 40 ms, 43 ms | `port-channel20.core3.nyc4.he.net` |
| 7 | \*, 165 ms, \* | `port-channel12.core2.par2.he.net` |
| 8 | 110, 109, 109 ms | `renater.par.franceix.net` |
| 9 | 111, 111, 108 ms | `hu0-4-0-1-ren-nr-orsay-rtr-091.noc.renater.fr` |
| 10 | 112, 112, 111 ms | `inria-rocquencourt-vl1631-te1-4-inria-rtr-021.noc.renater.fr` |
| 11 | 112, 109, 111 ms | `unit240-reth1-vfw-ext-dc1.inria.fr` |
| 12 | 112, 110, 110 ms | `prod-inriafr-cms.inria.fr` |

The big jump is between hops 6 and 7. The router names give it away: `nyc4` is New York and `par2` is Paris, so that link crosses the Atlantic. I couldn't place it at first. Reading router names is a handy habit.

---

## DHCP

I released and renewed my IP address and caught the whole DHCP exchange.

```powershell
ipconfig /release
ipconfig /renew
```

![DHCP Discover, Offer, Request and ACK](images/dhcp-dora-exchange.jpg)
*The full DORA exchange. The client starts at 0.0.0.0 and ends up with an address.*

It all runs over UDP, on the standard ports:

| Message | Source port | Destination port |
|---|---|---|
| Discover | 68 | 67 |
| Offer | 67 | 68 |
| Request | 68 | 67 |
| ACK | 67 | 68 |

### Transaction IDs

| Message | Transaction ID |
|---|---|
| Discover | `0x67e70e49` |
| Offer | `0xe5a93d1d` |
| Request and its ACK | `0x13627219` |
| A later Request and its ACK | `0xaa7326e5` |

The transaction ID identifies one exchange, so messages can be tracked and matched to each other. Both Request/ACK pairs match. The Discover and Offer I wrote down have different IDs, so they came from separate exchanges in the capture. In one clean exchange they'd be the same.

### What each field told me

- **Client IP address:** `0.0.0.0` in the Discover, because the client has nothing yet. In a renewal Request it's already filled in with `192.168.86.250`.
- **Server:** option 54, the DHCP Server Identifier, is `192.168.86.1`.
- **Offered address:** the Offer carries `192.168.86.250` in the "Your (client) IP address" field.
- **Requested address:** the client asks for that same address in the Request, using option 50.
- **Relay agent:** none. The client and server were on the same network.
- **Router option:** the default gateway for the client.
- **Subnet mask option:** which part of the IP is the network portion.

![DHCP server identifier, offered address and requested address](images/dhcp-server-and-address-options.jpg)
*Server identifier, the address in the Offer, and the address in the Request.*

**Lease time** is how long the client can use the IP before having to renew it.

![DHCP lease time option](images/dhcp-lease-time.jpg)
*Lease time option: one day (86,400 seconds).*

**DHCP Release** is how the client gives the address back before the lease expires. The server doesn't acknowledge it. If the release gets lost, the server just gets the IP back when the lease runs out.

**ARP** showed up during this too. Hosts use it to check whether an IP is already in use before taking it. The one I caught was an ARP Announcement for `169.254.205.235`. That's a self-assigned address, which Windows falls back to when it has no DHCP lease.

For a SOC, DHCP is how you work out which machine had a given IP at a given time.

---

## 802.11 Wi-Fi

This used a provided wireless trace, so the addresses below aren't mine.

### Beacons

Access points announce themselves with beacon frames. Two networks were broadcasting most of them: `30 Munroe St` and `linksys12`.

![Beacon frames and SSIDs](images/wifi-beacon-frames-ssids.jpg)
*Beacon frames and the SSIDs they advertise.*

Both sent beacons every 0.1024 seconds.

![Beacon interval](images/wifi-beacon-interval.jpg)
*Beacon interval in the fixed parameters.*

For the `30 Munroe St` beacon:

| Field | Value |
|---|---|
| Source address | `00:16:b6:f7:1d:51` (the access point) |
| Destination address | `ff:ff:ff:ff:ff:ff` (broadcast) |
| BSS ID | `00:16:b6:f7:1d:51` (same as the source) |
| Extended rates | 6, 9, 12, 18, 24, 36, 48, 54 Mbps |

### Following one TCP connection over Wi-Fi

A wireless frame going out through an access point carries three MAC addresses that matter, not two. Here's the frame carrying the host's TCP SYN:

![MAC addresses in an 802.11 data frame](images/wifi-frame-mac-addresses.jpg)
*Receiver, transmitter and destination in one frame.*

| Role | Address |
|---|---|
| Wireless host (transmitter) | `00:13:02:d1:b6:4f` |
| Access point (receiver) | `00:16:b6:f7:1d:51` |
| First-hop router (destination) | `00:16:b6:f4:eb:a8` |
| Source IP | `192.168.1.109` |
| Destination IP | `128.119.245.12` |

The destination IP isn't the wireless host, the access point or the router. It belongs to a different device out on the internet. The destination MAC is the router, because that's the next stop on the local network.

The SYN/ACK comes back from `128.119.245.12`, and the access point (`00:16:b6:f7:1d:51`) transmits it to the host. The web server's own MAC address never shows up. MAC addresses only cover the local link, so the IP says who sent it and the MAC says who handed it over.

### Leaving one network and trying another

| Frame | Time (s) | What happened |
|---|---|---|
| 1733 | 49.583615 | The host sends a DHCP Release to `192.168.1.1` |
| 1735 | 49.609617 | It deauthenticates from the `30 Munroe St` access point |
| 1740 | 49.638857 | It sends an authentication request to a different access point, `linksys_SES_24086` |
| 1751 | 49.653218 | It sends that access point an association request too |

The host wanted open system authentication.

![Open system authentication](images/wifi-open-system-auth.jpg)
*Authentication algorithm: open system.*

`linksys_SES_24086` never replied to its authentication requests, so the attempt failed.

At about 63 seconds the host went back to `30 Munroe St`. This time the access point answered:

| Frame | Time (s) | What happened |
|---|---|---|
| 2156 | 63.168087 | The host sends an authentication request |
| 2158 | 63.169071 | The access point replies |
| 2164 | 63.170692 | The access point sends another authentication reply |

With authentication accepted, the host could go on to reassociate.

### Supported rates

The host and the access point both supported:

- 1, 2, 5.5 and 11 Mbps (802.11b)
- 6, 9, 12, 18, 24, 36, 48 and 54 Mbps (802.11g)

---

## TLS

This is a provided trace of a secure web session. The first eight frames weren't encrypted traffic at all, just normal network chatter: STP, HSRP, ARP three times, STP, BROWSER, HSRP. You have to filter past that to get to the handshake.

### The record layer

Every record starts with the same three fields:

| Field | What it does |
|---|---|
| Content type | Identifies the record type. A handshake record is 22 (`0x16`) |
| Version | The SSL/TLS version. TLS 1.2 is `0x0303`, and SSL 3.0 is `0x0300` |
| Length | The size of the payload. A record holds up to 16,384 bytes of data before encryption |

![TLS record layer and cipher suite](images/tls-record-and-cipher-suite.jpg)
*An encrypted handshake record (content type 22, 56 bytes) and a cipher suite from the handshake.*

Look at the version: `0x0300`. This trace is SSL 3.0, the old protocol TLS replaced. The cipher suite, `TLS_RSA_WITH_RC4_128_MD5`, is just as dated. Neither should be in use today.

### The handshake, step by step

1. **Client Hello.** Carries a nonce (a random value) and advertises the cipher suites the client supports.
2. **Server Hello.** Carries the server's own 32-byte nonce. The randomness helps prevent replay attacks. It also includes a session ID, so the session can be resumed later without a full handshake. That makes reconnecting faster.
3. **Certificate.** Sent in a separate record, not inside the Server Hello.
4. **Client Key Exchange.** Carries the pre-master secret, encrypted, with a length of 132 bytes. Both sides use it to generate the master secret, and the session keys come from that.
5. **Change Cipher Spec.** Says that everything after this point uses the new keys.
6. **Finished.** The first handshake message protected with the new session keys. Wireshark shows it as "Encrypted Handshake Message."
7. **The server does the same.** It sends its own Change Cipher Spec and Finished, which confirms both sides are now using encryption.

After that it's all application data. Wireshark shows it as one encrypted block and doesn't separate the message from the MAC (message authentication code, the integrity check).

Even when the payload is encrypted, the handshake still shows the versions, cipher suites and session IDs, which is where odd or outdated choices stand out.

---

## Why these matter

Each one builds fluency in something I'd need to recognize in a real capture: the TCP handshake for connection analysis, DHCP for host attribution, 802.11 management frames for wireless incidents, and the TLS handshake for spotting anomalies in encrypted sessions.
