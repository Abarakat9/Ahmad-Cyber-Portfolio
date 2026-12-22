# SIEM Triage for SOC

TryHackMe | Cyber Defense and Security Operations path | Tools: Splunk (SPL), Elastic / Kibana (KQL), Sysmon, Windows Security and System logs

Triaging alerts end to end in Splunk and Elastic across Windows, Linux and web logs. I rebuilt attacks from raw events, decided whether each alert was real, and wrote down what L2 would still need to figure out.

**On this page:** [Hands-on work](#hands-on-work) · [Quick reference](#quick-reference) · [Log Analysis with SIEM](#log-analysis-with-siem) · [Alert Triage With Splunk](#alert-triage-with-splunk) · [Alert Triage With Elastic](#alert-triage-with-elastic) · [ItsyBitsy challenge](#itsybitsy-challenge) · [Takeaway](#takeaway)

**Rooms covered:** Log Analysis with SIEM, Alert Triage With Splunk, Alert Triage With Elastic, ItsyBitsy

## Hands-on work

- Rebuilt a Windows host compromise from four searches: script dropper, outbound C2, backup account, malicious service.
- Used `rex` to pull usernames out of SSH logs in Splunk.
- Traced an Exchange exploit, web shell and data staging in Elastic by sorting Old-New like a timeline.
- Spotted brute force, web shell and DDoS patterns in web logs.
- Got caught by a time zone mismatch and learned to check the SIEM's time first.

## Quick reference

### Key terms

- **Normalisation:** turning JSON, XML and plain text logs into one format so they can be searched together.
- **Time pitfalls:** my local time and the SIEM's time zone might not match, so the timestamps in the logs can be hours off from what I expect.
- **rex:** Splunk command that pulls a field out of the raw log with regex. I used it to get usernames out of the SSH logs.
- **Data view:** Kibana's setting for which indices you're searching. Wrong one = no results.
- **Old-New sort:** sorting Kibana results oldest first so the attack reads like a timeline.
- **LOLBin:** a built-in Windows tool like certutil or bitsadmin used to download stuff so it doesn't look suspicious.
- **ProxyLogon:** the Exchange exploit the attacker used in the Elastic room (POSTs to `proxyLogon.ecp`).
- **b374k:** a well-known PHP web shell. Showed up in the Splunk room with its original name still on it.
- **Data staging:** zipping up files before stealing them, like the Rar.exe archive in the Elastic room.

### Abbreviations

| Short | Meaning |
|---|---|
| SPL | Search Processing Language (Splunk) |
| KQL | Kibana Query Language |
| LOLBin | Living Off the Land Binary |
| BITS | Background Intelligent Transfer Service (what bitsadmin controls) |

### Splunk searches

Start with `index=`, then `table` for just the fields I need and `sort + _time` so it reads in order:

```spl
index=<index> | table _time, host, user | sort + _time
```

Pull usernames out of raw SSH logs with regex and count them:

```spl
index=<index> "Failed password"
| rex field=_raw "password for (invalid user )?(?<user>\S+) from"
| stats count by user
```

Bucket events into 5-minute blocks to spot spikes:

```spl
index=<index> | bin _time span=5m | stats count by _time, src
```

### Kibana searches

Narrow results to one client's POSTs, then add fields as columns and sort Old-New:

```kql
client.ip:203.0.113.55 and http.request.method:POST
```

### Log sources and event IDs

| Source | ID or file | What it shows |
|---|---|---|
| Sysmon | 1 | Process creation |
| Sysmon | 3 | Network connection |
| Windows Security | 4624 | Logon |
| Windows Security | 4698 | Scheduled task created |
| Windows Security | 4720 / 4722 | User created / enabled |
| Windows Security | 4732 | User added to a group |
| Windows System | 7045 / 7036 | New service / service started or stopped |
| PowerShell | 4104 | The actual commands that were run |
| Linux | auth.log | Logins and su/sudo |
| Linux | syslog | Services and cron |

## Log Analysis with SIEM

### Time and normalisation

- The time zone thing caught me off guard. If I'm in UTC-2 and the SIEM uses UTC+2, something I saw at 5 PM shows up at 9 PM in the logs. Easy way to mess up a whole timeline without noticing.
- **Normalisation** is what lets you search Windows, Linux and web logs together even though every system logs differently.
- Each practice task had its own index (task4, task5, task6), so step one was always just scoping the search to the right index.

### Windows logs

For Windows you mostly use **WinEventLog** and **Sysmon**. The WINHOST05 example showed a whole attack just from logs:

| Step | What happened | Event ID |
|---|---|---|
| 1 | A fake `update_config.js` in `C:\Users\Public` ran an encoded PowerShell command | Sysmon 1 |
| 2 | Something from the Temp folder connected out on port 9999 | Sysmon 3 |
| 3 | A backup account got created and enabled | 4720 / 4722 |
| 4 | A service called "User Updates" ran an exe from Temp as SYSTEM | 7045 / 7036 |

Four searches and you basically have the full picture.

### Linux logs

- Linux was simpler. **auth.log** shows SSH logins ("Accepted password" vs "Failed password") and when someone used **su** to get root.
- **syslog** with CRON plus `.sh` or `python` is how you find cron jobs being used for persistence.

### Web logs

Web logs had three patterns to know:

- **Brute force:** tons of POSTs to `/wp-login.php` from one IP, with **Hydra** as the user agent.
- **Web shell:** a 200 on some `.php` or `.aspx` file that shouldn't be getting hit.
- **DDoS:** a bunch of **503** errors in a short time.

Honestly, the hard part is knowing which event ID or log file to even look at, not writing the query.

## Alert Triage With Splunk

### How to start on an alert

- Biggest thing from this room: don't jump into Splunk right away. Read the alert first, mainly the **host** and the **user**.
- The host name tells you a lot. **SRV**, **WEB**, **MSQL** are usually servers, **WIN** or **HOST** are usually workstations. A scheduled task running every day on a server could be normal. On some regular employee's laptop, not so much.
- Same with the user. Check what their role is and whether the activity even makes sense for them.
- After that, search using what the alert gave you (IP, task name, time) and use `| table` and `| sort + _time` to make it readable.
- Every scenario ended with calling it a **True Positive** and writing down what L2 still needs to figure out. As L1 I don't have to solve everything, I just need to prove it's real and hand it over with good notes.

### Linux brute force

- At first nothing looked off. Once I used **rex** to pull out usernames, it showed hundreds of **failed logins** on one user within minutes, then a successful one.
- After that they got root and made a new account.
- The attacker had a **local IP** too, which means they were probably already inside the network.

### Windows scheduled task

- One **4698** event on WIN-H015 for a task called AssessmentTaskOne.
- Reading the Message field, it ran every day, used **certutil** to download a file from a fake domain ("tryhotme"), and started it with PowerShell.
- certutil isn't something a normal user would be running.

### WordPress web shell

- Most of the traffic was **Hydra** brute forcing `wp-login.php`, which kind of buried everything else.
- Once I filtered Hydra out with `useragent!=`, there was a POST to the theme editor with **b374k.php**, and then requests to that file.
- Googling it confirmed it's a known web shell. They didn't even rename it.
- Filtering out the noise to see what's left over is probably the most useful thing I'll keep from this room.

## Alert Triage With Elastic

### Kibana setup and the web attack

- Pick the right **data view**, set the time range to everything, write KQL, and add fields as columns so you're not reading raw JSON.
- The setup was an MSSP watching a few small businesses, with five alerts on the same day. They all ended up being one attack from the same IP, **203.0.113.55**.
- First alert was **POST** requests to `proxyLogon.ecp` using a **python-requests** user agent. That's **ProxyLogon**, the Exchange exploit. A Python script talking to Exchange is not normal.
- Seven minutes later there were GET requests to an odd `.aspx` error page with `cmd=` in the URL. So they had a web shell and were just typing commands like `id` and `hostname` into the URL. Sorting Old-New let me see them in order.

### Account activity and commands

- Next was an **Administrator login outside business hours**. Searching **4624** and adding TargetUserName, logon type and IpAddress showed it came from that same attacker IP. Sysmon **1** showed what they ran right after.
- Then a new account with a service-style `svc_` name showed up (**4720**). Naming it like a service account is sneaky, it'd be easy to skip over.
- The new account got added to Administrators and Remote Desktop Users, which shows up as **4732**.
- PowerShell **4104** showed them running `whoami`, `whoami /priv` and `net group "Domain Admins" /domain`. So they were already looking around the domain for what to hit next.
- The last part had **no alert at all**. They used **Rar.exe** to zip up what looked like finance files, which looks like they were getting ready to take data out. This stuck with me the most. If I only looked at alerts I would have missed it completely.

My steps for the command line alert:

1. See what `cmd.exe` launched.
2. Check who launched `cmd.exe`.
3. Look for `net` commands adding users to groups.
4. Match it up between Sysmon and Security logs.

## ItsyBitsy challenge

### The scenario

- This one's a challenge room, so no step-by-step. The IDS flagged possible **C2** traffic from a user in HR, and you dig through the **connection_logs** index in Kibana.
- Start by setting the time range to March 2022 and seeing how many events there are, then find the IP for that user.
- From there it's mostly looking at **user agents** and where the traffic was going.

### What to look for

- The machine used a normal built-in Windows tool to download a file. Same idea as certutil from the Splunk room.
- The C2 was on a popular **paste / file sharing site**. Pretty smart, since traffic to a site like that doesn't stand out and a lot of companies don't block it.
- You have to look at the full URL and not just the domain. The domain looks fine, the path is what gives it away.
- Something I noticed across the whole module: the user agent gave the attacker away almost every time. Hydra, python-requests, a Windows download tool. I'm definitely checking that field first from now on.

## Completed

![TryHackMe checklist showing Log Analysis with SIEM, Alert Triage With Splunk, Alert Triage With Elastic and ItsyBitsy completed](images/15-completion-1.jpg)

*All four rooms finished, including the ItsyBitsy challenge.*

## Takeaway

Read the alert before touching the SIEM. The queries aren't hard. Knowing which event ID or log to look at is the real skill.

**What surprised me:**

- A time zone difference between me and the SIEM can throw off a whole timeline, and I wouldn't have even thought to check.
- Attackers download malware with normal Windows tools like certutil and bitsadmin, so a familiar process name doesn't mean it's safe.
- The b374k web shell still had its original name. One Google search and that was it.
- C2 can just sit on a regular paste site that most companies would never block.
- The Rar.exe part never set off an alert. That's kind of scary, because that's the step right before the data leaves.

## Analyst review

Close the alert with a disposition, evidence, uncertainty and an escalation decision.

### From my study notes

- Normalisation: turning JSON, XML, plain text logs into one format so they can be searched together.
- Time pitfalls: my local time and the SIEM's time zone might not match, so the timestamps in the logs can be hours off from what I expect.
- rex: Splunk command that pulls a field out of the raw log with regex. Used it to get usernames out of the SSH logs.
- Old-New sort: sorting Kibana results oldest first so the attack reads like a timeline.
- LOLBin: a built-in Windows tool like certutil or bitsadmin used to download stuff so it doesn't look suspicious.

### Investigation notes

My closing note would include the original alert, the scope I searched, the evidence that changed my assessment and any gaps. If a source was offline, I’d state which conclusion it prevented and who will follow up.
