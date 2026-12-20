# Web Security Monitoring

**ITEC 426, Module 10** | TryHackMe

Spotting web attacks in logs and packets: fuzzing, brute force, SQLi, web shells and DDoS, and where a WAF and CDN help.

## Rooms

- Web Security Essentials
- Detecting Web Attacks
- Detecting Web Shells
- Detecting Web DDoS

## Tools used

- Splunk
- Wireshark
- auditd
- CyberChef
- curl

## What I did

- Read access logs for fuzzing bursts, login brute force ending in a 302, and SQLi payloads in URLs.
- Used Follow HTTP Stream to see POST bodies the logs didn't show.
- Confirmed a web shell upload by matching a suspicious POST to an auditd file-create event.
- Graphed requests over time in Splunk to find a DDoS spike and the 503s that followed.
- Wrote simple WAF rules for bad user agents and rate limits.

## Main commands

| Command / filter | What it does |
|---|---|
| `index=main \| timechart count` | Requests over time so spikes stand out. |
| `\| where status="503" \| sort 0 _time` | Errors oldest first. The `0` removes the result limit. |
| `find /var/www -type f -name "*.php"` | `-type f` files only, `-name` matches the pattern. |
| `grep -r "eval(" wp-content` | Recursive search for risky code. |
| `ausearch -k web_shell` | Search audit logs by rule key. |

## Takeaway

Logs tell you what and when. Packets tell you what was actually sent. You need both for web attacks.

## Screenshots

![Web Security Monitoring completion screenshot 1](images/10-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
