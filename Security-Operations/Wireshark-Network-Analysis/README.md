# Wireshark Network Analysis Labs

A set of packet analysis labs (ITEC 422) where I used Wireshark to pull core protocols apart one packet at a time. Reading raw traffic is the skill an analyst falls back on when a dashboard can't answer the real question: what exactly did this host send, to whom, and did the connection actually finish?

| Lab | Protocol | What it's good for in a SOC |
|---|---|---|
| 1 | HTTP, TCP, DNS | First capture, display filters, reading protocol layers |
| 3 | TCP | Handshakes, sequence numbers, throughput |
| 4 | NAT | Following one connection across a translated address |
| 5 | ICMP | Ping and traceroute, why ICMP has no ports |
| 6 | DHCP | Tying an IP address back to a host |
| 7 | 802.11 Wi-Fi | Beacons, association and authentication frames |
| 8 | TLS | The handshake and what stays visible when traffic is encrypted |

---

## Lab 1: First capture (HTTP, TCP, DNS)

I captured my own traffic while loading a web page, then filtered down with `ip.addr ==` to the one conversation I cared about. The capture held HTTP, TCP and DNS, and I could see each layer stacked in the packet details: Ethernet, IP, TCP, then the HTTP response itself.

![HTTP 200 OK packet with every layer expanded](images/lab1-http-200-ok-packet.jpg)
*One HTTP 200 OK response broken down layer by layer. My MAC addresses are blurred.*

---

## Lab 3: TCP

I uploaded a file to a test server and followed the TCP connection from start to finish. The SYN carried sequence number 0, the SYN/ACK answered with an acknowledgement of 1 (one more than the client's sequence number), and then the data segments started stacking up at full 1514-byte size.

![TCP segments during the file upload](images/lab3-tcp-upload-segments.jpg)
*The handshake followed by full-size data segments heading to the server.*

The time-sequence graph shows how fast the data moved, and where TCP slow start gives way to congestion avoidance.

![TCP sequence number graph](images/lab3-tcp-sequence-graph.jpg)
*Stevens-style sequence graph for the upload.*

---

## Lab 4: NAT

This lab used two captures of the same web request: one taken on the home side of a NAT router and one on the ISP side. On the client side, the host at 192.168.1.100 opens a connection from port 4335 to Google on port 80.

![Client side of the NAT router](images/lab4-nat-client-side.jpg)
*Client side: SYN/ACK, SYN and the HTTP GET from the private address.*

On the ISP side the same conversation shows up with the router's public address and a different source port. Same request, rewritten on the way out.

![ISP side of the NAT router](images/lab4-nat-isp-side.jpg)
*ISP side: the router's public address has replaced the private one.*

---

## Lab 5: ICMP (ping and traceroute)

I pinged a server in Hong Kong ten times and captured it.

![Ping command output](images/lab5-ping-command.jpg)
*Ten pings, no loss, about 181 ms round trip.*

Each echo request is ICMP type 8, code 0, with an identifier, a sequence number and a checksum. There are no port numbers, because ICMP sits at the network layer for error and status messages, not at the transport layer.

![ICMP echo request](images/lab5-icmp-echo-request.jpg)
*Echo request: type 8, code 0.*

The reply is type 0, code 0, and Wireshark links it back to the request and shows the response time.

![ICMP echo reply](images/lab5-icmp-echo-reply.jpg)
*Echo reply: type 0, matched to its request frame.*

I also ran `tracert`, which uses ICMP with rising TTL values to map each hop. On Linux, traceroute uses UDP by default, which would show as IP protocol 17 instead of 1.

---

## Lab 6: DHCP

I released and renewed my IP address with `ipconfig` and caught the whole DHCP exchange: Discover, Offer, Request, ACK. It all runs over UDP, client on port 68 and server on port 67.

![DHCP Discover, Offer, Request and ACK](images/lab6-dhcp-dora-exchange.jpg)
*The full DORA exchange. The client starts at 0.0.0.0 and ends up with an address.*

The transaction ID ties each Discover/Offer and Request/ACK pair together, and the ACK carries the lease terms, like how long the address is good for.

![DHCP lease time option](images/lab6-dhcp-lease-time.jpg)
*Lease time option: one day.*

For a SOC, this is how you work out which machine had a given IP at a given time.

---

## Lab 7: 802.11 Wi-Fi

This lab used a provided wireless trace. Access points announce themselves with beacon frames, and filtering on them showed two networks broadcasting their SSIDs.

![Beacon frames and SSIDs](images/lab7-beacon-frames-ssids.jpg)
*Beacon frames from two access points.*

Both sent beacons every 0.1024 seconds.

![Beacon interval](images/lab7-beacon-interval.jpg)
*Beacon interval in the fixed parameters.*

I followed a host as it deauthenticated, tried to authenticate twice with no reply from the AP, and then associated with a different one. It asked for open system authentication.

![Open system authentication](images/lab7-open-system-auth.jpg)
*Authentication algorithm: open system.*

---

## Lab 8: TLS

I walked through a TLS handshake record by record: the Client Hello offering cipher suites and a 32-byte nonce, the server's reply, the Client Key Exchange carrying the encrypted pre-master secret, then Change Cipher Spec and the encrypted Finished messages. After that it's all application data.

![TLS record layer and cipher suite](images/lab8-tls-record-and-cipher-suite.jpg)
*A handshake record (content type 22) and the negotiated cipher suite.*

Even when the payload is encrypted, the handshake still shows the versions, cipher suites and session IDs, which is where odd or outdated choices stand out.

---

## Why these matter

Each lab builds fluency in something I'd need to recognize in a real capture: the TCP handshake for connection analysis, DHCP for host attribution, 802.11 management frames for wireless incidents, and the TLS handshake for spotting anomalies in encrypted sessions.
