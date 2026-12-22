# Security Operations

My full investigations, start to finish, with screenshots at each step. New here? Start with **Boogeyman 1**.

## Malware and intrusion cases

| Case | What happened |
|---|---|
| [**Boogeyman 1: Phishing to DNS Exfiltration**](Boogeyman-1-Phishing-to-DNS-Exfiltration/) | Rebuilt a full intrusion from an email, PowerShell logs and a packet capture, then recovered a password database stolen over DNS |
| [**Benign: LOLBIN Payload Download**](Benign-LOLBIN-Payload-Investigation/) | Used Splunk to find an imposter account, a rogue scheduled task and a certutil.exe payload download on an HR machine |
| [**PowerShell Suspicious Web Request**](PowerShell-Suspicious-Web-Request/) | Wrote the Sentinel detection, proved three scripts had run (one a ransomware simulator), isolated the host |
| [**Phishing Unfolding: Live SOC Simulation**](Phishing-Unfolding-Live-SOC-Simulation/) | Splunk triage of PowerShell, DNS and outbound connections in a simulated incident |

## Detection and hunting

| Case | What happened |
|---|---|
| [VM Brute Force Detection](VM-Brute-Force-Detection/) | Analytics rule for brute force, checked every attacking IP for a successful login, contained the host |
| [Threat Hunting: Failed Logons](Threat-Hunting-Failed-Logons/) | Went looking for password guessing before any alert fired |
| [Wireshark Network Analysis](Wireshark-Network-Analysis/) | Packet by packet: HTTP and DNS, TCP, NAT, ICMP, DHCP, Wi-Fi and TLS |

## The attacker's side

| Case | What happened |
|---|---|
| [Domino: Web App Pentest to Root](Domino-Web-App-Pentest-to-Root/) | Chained nine small weaknesses from an open backup folder to root, with a fix for each |

**Tools:** Microsoft Sentinel, KQL, Defender for Endpoint, Splunk, Wireshark, tshark, jq, CyberChef, MITRE ATT&CK


## Blue Team · Identity monitoring

[Audit Trails and Accountability](../03-Identity-and-Access-Management/Audit-Trails-and-Accountability/) covers Windows logon and object access auditing through Group Policy, Event Viewer and PowerShell.
