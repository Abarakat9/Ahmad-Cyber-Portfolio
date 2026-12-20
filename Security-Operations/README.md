# Security Operations

Full investigations, start to finish, with the screenshots at each step. Detection, triage, incident response and one full penetration test.

| Case | What it shows |
|---|---|
| [Phishing Unfolding: Live SOC Simulation](Phishing-Unfolding-Live-SOC-Simulation/) | Triaged a live phishing attack as it moved through a network. 39 alerts closed, 100% true and false positive accuracy, 4-minute average resolution |
| [Boogeyman 1: Phishing to DNS Exfiltration](Boogeyman-1-Phishing-to-DNS-Exfiltration/) | Rebuilt a full intrusion from an email, PowerShell logs and a packet capture, then recovered a password database stolen over DNS |
| [Benign: LOLBIN Payload Download](Benign-LOLBIN-Payload-Investigation/) | Splunk investigation of a compromised HR host: an imposter account, a rogue scheduled task and a certutil.exe payload download |
| [Domino: Web App Pentest to Root](Domino-Web-App-Pentest-to-Root/) | Full pentest report chaining nine small weaknesses from an open backup folder to root, with a fix for each |
| [PowerShell Suspicious Web Request](PowerShell-Suspicious-Web-Request/) | Sentinel KQL detection (T1059.001), confirmed execution, isolated the host in Defender for Endpoint, closed as true positive |
| [VM Brute Force Detection](VM-Brute-Force-Detection/) | Analytics rule for brute force (T1110), checked every attacking IP for a successful login, contained the host |
| [Threat Hunting: Failed Logons](Threat-Hunting-Failed-Logons/) | Proactive hunt for password guessing before any alert fired |
| [Wireshark Network Analysis](Wireshark-Network-Analysis/) | Packet-level labs: TCP handshakes, NAT, ICMP, DHCP, 802.11 and TLS |

**Tools:** Microsoft Sentinel · KQL · Defender for Endpoint · Splunk (SPL) · Wireshark · tshark · jq · CyberChef · Burp Suite · Hydra · MITRE ATT&CK
