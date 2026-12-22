# Core SOC Solutions: SIEM, Splunk and Elastic

TryHackMe | Cyber Defense and Security Operations path | Tools: Splunk (SPL), Elastic Stack (KQL)

Why SIEMs exist, and how to search Splunk and Elastic to answer real investigation questions. I uploaded and searched VPN logs in Splunk, built saved searches, visualizations and a dashboard in Kibana, and wrote KQL to find failed logins and activity from an account after its termination date.

**Rooms covered:** Introduction to SIEM, Splunk: The Basics, Elastic Stack: The Basics

**On this page:** [SIEM basics](#siem-basics) | [Detection rules](#detection-rules) | [Splunk](#splunk) | [SPL basics](#spl-basics-from-the-vpn-log-lab) | [ELK](#elk) | [KQL basics](#kql-basics) | [Query patterns](#query-patterns-i-want-to-remember) | [Takeaway](#takeaway)

---

## SIEM basics

### Why SIEM exists in the first place

Basically: too many log sources, no way to check them all manually, and one log by itself usually doesn't tell you anything. A SIEM pulls everything into one place, makes the formats consistent, and correlates events so patterns actually show up.

Example that stuck with me: VPN login + opening shared docs + running PowerShell + an outbound connection. None of those alone mean anything, but together it's basically a textbook exfil pattern.

### Host-centric vs network-centric logs

- **Host-centric** = stuff happening on the machine itself (file access, auth attempts, process execution, registry changes, PowerShell).
- **Network-centric** = stuff happening between machines (SSH, FTP, web traffic, VPN, file shares).

Easy way to remember it: if it's "on" a box it's host-centric, if it's "between" boxes it's network.

### Parsing vs normalization

Kept mixing these up, so writing it down:

- **Parsing** = breaking one log into its fields.
- **Normalization** = making logs from different sources look consistent so they can actually be compared to each other.

### Linux log locations worth remembering

| Path | What's in it |
|---|---|
| `/var/log/httpd` | HTTP requests/responses and errors (Apache on Red Hat based systems) |
| `/var/log/cron` | Cron job stuff |
| `/var/log/auth.log` or `/var/log/secure` | Auth logs (Debian/Ubuntu or Red Hat) |
| `/var/log/kern.log` | Kernel events |

### How logs actually get into a SIEM

- **Agent/forwarder** installed on the endpoint
- **Syslog** for real-time shipping
- **Manual upload** for one-off stuff
- **Port forwarding**, where the SIEM just listens on a port and things send to it

---

## Detection rules

Just if/then logic against field-value pairs. Two examples I want to remember:

- Windows Event ID **104** = someone cleared an event log (classic post-exploit cleanup move). It shows up in the System log. Clearing the Security log is its own event, **1102**.
- Windows Event ID **4688** = process creation. Pair it with `NewProcessName contains "whoami"` to catch recon commands.

This is also why normalized fields matter so much. You can't write a rule against a field that isn't consistent across log sources.

### Alert triage flow

Alert fires → check what actually triggered it → decide true positive or false positive.

- **False positive**: usually means the rule needs tuning.
- **True positive**: keep digging, maybe contact the asset owner, isolate the host, block the IP if it's confirmed bad.

---

## Splunk

### The three pieces

- **Forwarder** sits on the endpoint and just ships data out. Barely touches performance.
- **Indexer** is where the heavy work happens. It parses incoming data into events, indexes it and stores it so it can be searched as field-value pairs.
- **Search Head** is where I actually search, using SPL, and where visualizations get built.

Flow: Forwarder collects → Indexer processes and stores → Search Head is where I query it.

### Splunk UI bits

- The Splunk Bar up top has messages, settings, activity, help and search.
- Search & Reporting is the default app.
- The Home dashboard is empty until you pick one or build your own (shows under "Yours").

### Adding data in Splunk

- **Upload** = one-time file upload.
- **Monitor** = watches files and ports continuously.
- **Forward** = brings in data from a forwarder.

The upload wizard is basically: pick source → pick source type → pick index/hostname → review → done.

### SPL basics from the VPN log lab

```spl
index=VPN_Logs
| spath
| search UserName="<user>"
| stats count
```

| Piece | What it does |
|---|---|
| `spath` | Pulls JSON into searchable fields. If fields aren't showing up in the results, this is the first thing I check. |
| `search Field="value"` | Filters on a field |
| `stats count` | Counts hits |
| `stats values(field)` | Pulls back the distinct values. Handy for "which user is tied to this IP" type questions. |
| `!=` | Excludes a value |

---

## ELK

### The four pieces

- **Elasticsearch** = the actual database. Stores, searches and correlates JSON docs.
- **Logstash** = the pipeline: input → filter → output. This is where normalization happens.
- **Beats** = lightweight single-purpose shippers on each endpoint (Winlogbeat for Windows events, Packetbeat for network traffic, etc).
- **Kibana** = the front end. This is what you actually look at and click around in.

Flow: Beats collect → Logstash normalizes and sends to Elasticsearch → Elasticsearch stores and indexes → Kibana visualizes it.

Note to self: Logstash does NOT do visualization, that's all Kibana.

### Kibana's Discover tab

This is basically where I live. Same idea as Splunk's Search & Reporting.

- The left panel shows the normalized fields with their top values. Clicking **+** filters to include, **-** filters to exclude.
- The index pattern decides which data source you're even looking at (e.g. `vpn_connections` for the VPN logs).
- The timeline bar chart at the top is genuinely useful for eyeballing spikes before writing any query.
- You can build a clean table out of just the fields that matter and save it.

### KQL basics

**Free text search** matches whole terms across every field, not pieces of them. In the lab, searching `United` didn't match "United States". It needed the wildcard:

```kql
United*
```

**Logical operators** work like you'd expect: `AND`, `OR`, `AND NOT (...)`.

**Field-based search** uses a colon:

```kql
Source_ip : <ip> AND UserName : <user>
```

### Visualizations and dashboards

- Build a viz from a field in Discover, or from the Visualize tab directly.
- The correlation option lets you drag in a second field to compare against the first.
- Always remember to actually save it and add it to the library, or it's gone.
- Dashboards are just: Create dashboard → Add from Library → drop in the saved searches/visualizations → arrange → save. Basically the last step after you've already built out the individual pieces.

### Query patterns I want to remember

**Country + specific users:**

```kql
Source_Country: "United States" AND (UserName: <user1> OR UserName: <user2>)
```

**Checking activity after someone got terminated:** filter on the username plus a time range starting at the termination date. Any hit at all is the finding.

**IP minus a region:**

```kql
Source_ip: "<ip>" AND NOT (state: "New York")
```

**Failed VPN attempts:** filter on failed actions, then table on `UserName` and `Source_ip` to spot brute-forcing or one user failing a ton.

```kql
action: failed
```

---

## Completed

![Introduction to SIEM, Splunk and Elastic Stack rooms checked off](images/04-completion-1.jpg)

*Introduction to SIEM, Splunk: The Basics and Elastic Stack: The Basics, all checked off.*

---

## Takeaway

Single logs rarely mean anything. The SIEM is what lines up a VPN login, a PowerShell run and an outbound connection into one story.

## Analyst review

Compare the raw event with extracted fields and verify the search window and time zone.

### From my study notes

- Failed VPN attempts - filter action: failed, table on UserName + Source_ip to spot brute-forcing or one user failing a ton

### Investigation notes

When a search unexpectedly returns zero rows, I’d check whether the source sent any data in that window. Then I’d compare a single raw event with the parsed user, host and time fields. A field rename after a parser update can make an active source appear quiet.
