# Windows Security Monitoring

**ITEC 426, Module 11** | TryHackMe

Using Windows Security logs, Sysmon and PowerShell logging to catch initial access, discovery, persistence and exfil.

## Rooms

- Windows Logging for SOC
- Windows Threat Detection 1
- Windows Threat Detection 2
- Windows Threat Detection 3

## Tools used

- Event Viewer
- Sysmon
- PowerShell Script Block Logging

## What I did

- Followed RDP brute force: a pile of 4625s then a 4624 type 10 from the same IP.
- Traced a phishing download in Sysmon: browser, zip in Downloads, unzip, user runs it from Explorer.
- Walked process trees by matching ParentProcessId to ProcessId, then filtered by Logon ID for the whole chain.
- Found backdoor accounts, new services and scheduled tasks used for persistence.
- Turned on Script Block Logging to see the actual PowerShell, not just that it ran.

## Main commands

| Command / filter | What it does |
|---|---|
| `4624 / 4625` | Logon success / failure. Logon type 2 = keyboard, 3 = network, 10 = RDP. |
| `4720, 4722, 4732` | Account created, enabled, added to a group. |
| `4697 / 4698` | Service created / scheduled task created. |
| `Sysmon 1, 3, 11, 13, 22` | Process, network connection, file create, registry set, DNS query. |
| `4104` | PowerShell script block with the real code. |

## Takeaway

The Logon ID is the thread that ties every event in a session together. Once I had it, the attack chain fell out.

## Screenshots

![Windows Security Monitoring completion screenshot 1](images/11-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
