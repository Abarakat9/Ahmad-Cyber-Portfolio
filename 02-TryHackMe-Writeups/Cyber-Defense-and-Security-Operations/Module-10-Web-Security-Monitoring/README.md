# Web Security Monitoring

TryHackMe | Cyber Defense and Security Operations path | Tools: Splunk, Wireshark, auditd, CyberChef, curl

Spotting web attacks in logs and packets: fuzzing, brute force, SQL injection, web shells and DDoS, and where a WAF and CDN help. I worked through access logs, packet captures, Linux audit logs and Splunk to follow each attack from first request to impact.

**On this page:** [Hands-on work](#hands-on-work) · [Quick reference](#quick-reference) · [Web Security Essentials](#web-security-essentials) · [Detecting Web Attacks](#detecting-web-attacks) · [Detecting Web Shells](#detecting-web-shells) · [Detecting Web DDoS](#detecting-web-ddos) · [Takeaway](#takeaway)

**Rooms covered:** Web Security Essentials, Detecting Web Attacks, Detecting Web Shells, Detecting Web DDoS

## Hands-on work

- Read access logs for fuzzing bursts, a login brute force ending in a 302, and SQLi payloads in URLs.
- Used Follow HTTP Stream to see POST bodies the logs didn't show.
- Confirmed a web shell upload by matching a suspicious POST to an auditd file-create event.
- Graphed requests over time in Splunk to find a DDoS spike and the 503s that followed.
- Wrote simple WAF rules for bad User-Agents and rate limits.

## Quick reference

### Attack types

- **XSS (Cross-Site Scripting):** a malicious script runs in a trusted site and hits the visitor's browser.
- **CSRF (Cross-Site Request Forgery):** tricks your browser into sending a request you never meant to make.
- **Clickjacking:** invisible layers on a page make you click something different from what you see.
- **Brute force:** guessing lots of usernames and passwords with automated tools.
- **SQLi (SQL Injection):** user input changes the database query, so attackers can read or dump data.
- **Command injection:** user input gets run as a system command on the server.
- **Web shell:** a malicious file uploaded to a server that lets the attacker run commands remotely.
- **DoS / DDoS:** flooding or crashing a service so real users can't use it. DDoS uses many machines.
- **Slowloris:** sends lots of half-finished requests to tie up the server.
- **Cache bypass:** adds random text to a URL so the CDN can't serve its cached copy and the origin server has to answer.

### Abbreviations

| Short | Meaning |
|---|---|
| WAF | Web Application Firewall |
| CDN | Content Delivery Network |
| SIEM | Security Information and Event Management |
| AV | Antivirus |
| APT | Advanced Persistent Threat (a skilled, long-term attacker group) |
| TLS | Transport Layer Security (the encryption behind HTTPS) |
| PCAP | Packet capture file |
| UA | User-Agent (the string that says what client made the request) |

### Key terms

- **Mitigation:** stopping or limiting damage. A WAF mitigates, logging only gives visibility.
- **Botnet:** a network of infected devices the attacker controls.
- **Origin server:** the real server sitting behind the CDN.
- **Defense in depth:** stacking several protections so one failure isn't fatal.

### Commands to know

| Command or filter | What it does |
|---|---|
| `index="main"` | Starting search in Splunk. |
| `\| timechart count` | Graphs requests over time so spikes stand out. |
| `\| where status="503" \| sort 0 _time` | Filters errors and sorts oldest first. The `0` removes the result limit. |
| `find /var/www -type f -name "*.php"` | Finds PHP files. `-type f` means files only, `-name` matches the pattern. |
| `grep -r "eval(" wp-content` | Searches inside files for risky code. `-r` means recursive. |
| `ausearch -k web_shell` | Searches Linux audit logs by rule key. |
| `http` | Wireshark: HTTP traffic only. |
| `http.user_agent` | Wireshark: requests that carry a User-Agent. |
| `http.request.method == "PUT"` | Wireshark: PUT requests, a way to upload files. |

## Web Security Essentials

### Why the web is a target

- Web apps are always online and open to anyone.
- They connect to databases, so one flaw can lead to a big breach.
- The **app owner** is responsible for users' data.
- Equifax (2017) was a flaw in Apache Struts, a web app framework. Capital One (2019) was a misconfigured WAF.

### The three parts of a web service

- **Application:** the code and content.
- **Web server:** takes requests and sends responses (Apache, Nginx, IIS).
- **Host machine:** the OS underneath.

### How to protect each part

- **App:** validate input, use access control, code securely.
- **Server:** keep logs, use a WAF and CDN.
- **Host:** least privilege, hardening, antivirus.
- **All three:** strong authentication and patching.

### Defense tools

- **CDN:** hides the origin IP, absorbs DDoS traffic, and can force HTTPS.
- **WAF:** checks every request against rules. Think bouncer at a club.
- **AV:** catches known bad files, like uploaded web shells.

## Detecting Web Attacks

### Client-side vs server-side

- **Client-side** attacks hit the user's browser. A SOC can barely see them.
- **Server-side** attacks hit the server and leave evidence in logs and traffic.

### The attack chain in logs

- **Fuzzing:** a burst of requests to many paths. The 200s are usually valid finds.
- **Brute force:** repeated POSTs to a login page. A **302** at the end usually means success, because the app redirects you after login.
- **SQLi:** payloads like `' OR '1'='1` show up in the URL.
- Logs also show the attacker's tool in the User-Agent (like ffuf for fuzzing).

### Logs vs packet captures

- Logs show **what happened and when**, but normally not POST bodies like passwords.
- PCAPs show **full requests**, including credentials and the data that came back.
- Right-click a packet and choose **Follow HTTP Stream** to read the whole conversation.
- Encrypted traffic (HTTPS) hides the payload unless you have the keys.

### WAF rules

- Block known bad User-Agents.
- Block bad IPs or regions.
- Rate limit, like 5 logins a minute per IP.
- **Challenge** (CAPTCHA) instead of blocking when real users might get caught.

Simple rule format:

```text
IF User-Agent CONTAINS "X" THEN block
```

## Detecting Web Shells

### What they are

- A file uploaded through a weak upload form that runs commands for the attacker.
- Used for **initial access** and **persistence** (MITRE T1190 and T1505.003).
- Real cases: HAFNIUM and Conti both used `.aspx` shells on Exchange servers.

### How a basic shell works

- It reads a `cmd` value from the URL, runs it, and shows the output.
- Example: `shell.php?cmd=whoami`
- Spaces and special characters in a command must be URL-encoded when using `curl`. CyberChef can do it.
- Running `whoami` shows which account the web server runs as, which is why least privilege matters.

### Web shell signs in logs

- Repeated GETs, then a POST or PUT to an upload spot.
- Repeated requests to the **same file**.
- **Query strings** with `cmd=` or `exec=`, or Base64 text.
- Odd User-Agents like `curl` or old browsers, and outside IPs.
- Missing referrer (only a hint, not proof).

### Beyond logs

- **auditd** is a Linux tool that records file and process activity.
- A suspicious POST plus a file-create event in auditd (the `creat` system call in this lab) confirms a file was written.
- Check upload folders (`/uploads/`, `/tmp`) for odd names or double extensions like `image.jpg.php`.
- A **SIEM** pulls these sources together so you can correlate them.

## Detecting Web DDoS

### DoS vs DDoS

- **DoS:** one machine, limited power.
- **DDoS:** a botnet floods the target, much stronger.
- A DoS can also be one huge or malformed request that crashes a weak form.

### Why attackers do it

- Money loss, extortion, protest (hacktivism), distraction, competition.
- **Denial of wallet:** running up the victim's cloud bill.
- Real cases: BBC (2015) and Microsoft Azure (2023).

### DDoS signs in logs

- One IP hammering a heavy page like `/login` or `/search`.
- Many requests in the same second.
- IPs from all over the world.
- A spike of **503** errors usually means the server is overwhelmed.
- The pattern: normal traffic, then flood, then real users get 503s.

### Investigating in Splunk

- Find the most requested `uri`, then the top `clientip`.
- Count distinct attacking IPs to size the botnet.
- Check the common `useragent`.
- Use `timechart` to find the peak.
- Filter 503s and sort by time to find the first real user hurt.

```spl
index="main" | timechart count
index="main" | where status="503" | sort 0 _time
```

### Defense

- **Input validation** so weird requests can't slow things down.
- **CAPTCHA** and JavaScript challenges to filter bots.
- **CDN** with load balancing spreads and absorbs traffic.
- **WAF rate limits** block IPs that request too much.
- Attackers get around some of this with random URL parameters and rotating User-Agents.

## Completed

![TryHackMe checklist showing the four Web Security Monitoring rooms completed](images/10-completion-1.jpg)

*All four rooms finished.*

## Takeaway

Logs tell you what and when. Packets tell you what was actually sent. You need both for web attacks.

**What surprised me:**

- A misconfigured WAF was behind the Capital One breach. Tools are only as good as their setup.
- The logs proved an attack happened, but only the PCAP showed what got stolen.
- WordPress stores content in a database, so malicious code can hide where file searches never look.
- A CDN's cache can be dodged with just a random query string.

## Analyst review

Compare gateway and application logs before concluding a request reached the backend.

### From my study notes

- XSS (Cross-Site Scripting): a malicious script runs in a trusted site and hits the visitor’s browser.
- CSRF (Cross-Site Request Forgery): tricks your browser into sending a request you never meant to make.
- Clickjacking: invisible layers on a page make you click something different from what you see.
- SQLi (SQL Injection): user input changes the database query, so attackers can read or dump data.
- Command injection: user input gets run as a system command on the server.

### Investigation notes

A gateway response can be different from what the application recorded. For a disputed request I’d compare the request ID, upstream response, authenticated identity and any resulting database or audit event. A successful HTTP response by itself does not establish a successful change.
