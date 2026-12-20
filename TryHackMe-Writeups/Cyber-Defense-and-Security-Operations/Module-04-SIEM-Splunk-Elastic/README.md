# Core SOC Solutions: SIEM, Splunk and Elastic

**ITEC 426, Module 4** | TryHackMe

Why SIEMs exist and how to search Splunk (SPL) and Elastic (KQL) to answer real investigation questions.

## Rooms

- Introduction to SIEM
- Splunk: The Basics
- Elastic Stack: The Basics

## Tools used

- Splunk
- Elastic Stack (Elasticsearch, Logstash, Beats, Kibana)
- SPL
- KQL

## What I did

- Sorted log sources into host-centric (on the box) and network-centric (between boxes).
- Learned the difference between parsing (split one log into fields) and normalization (make different sources match).
- Uploaded and searched VPN logs in Splunk, using `spath` to turn JSON into fields.
- Built saved searches, visualizations and a dashboard in Kibana.
- Wrote KQL to find failed VPN logins and activity from an account after its termination date.

## Main commands

| Command / filter | What it does |
|---|---|
| `index=<idx> \| spath \| search Field="value" \| stats count` | `spath` extracts JSON fields, `search` filters, `stats count` counts hits. |
| `\| stats values(field)` | Returns the distinct values, good for "which users touched this IP". |
| `KQL: Source_ip : x AND NOT (state : "y")` | Field search with a colon, AND / OR / AND NOT logic. |
| `KQL wildcard: United*` | Free text matches whole words only, so partial matches need `*`. |
| `Detection rule example` | Event ID 104 = log cleared. 4688 with process name containing `whoami` = recon. |

## Takeaway

Single logs rarely mean anything. The SIEM is what lines up a VPN login, a PowerShell run and an outbound connection into one story.

## Screenshots

![Core SOC Solutions: SIEM, Splunk and Elastic completion screenshot 1](images/04-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
