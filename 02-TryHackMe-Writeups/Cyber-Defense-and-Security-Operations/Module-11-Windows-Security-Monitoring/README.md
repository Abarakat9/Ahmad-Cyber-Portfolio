# Windows Security Monitoring

TryHackMe | Cyber Defense and Security Operations path | Tools: Event Viewer, Sysmon, PowerShell Script Block Logging

Using Windows Security logs, Sysmon and PowerShell logging to catch initial access, discovery, collection, C2 and persistence. I followed RDP and phishing breaches through the event logs and rebuilt the attack chain by process tree and Logon ID.

**On this page:** [Hands-on work](#hands-on-work) · [Quick reference](#quick-reference) · [Windows Logging Basics](#windows-logging-basics) · [Detecting Initial Access](#detecting-initial-access) · [Detecting Discovery and Collection](#detecting-discovery-and-collection) · [Detecting C2 and Persistence](#detecting-c2-and-persistence) · [Takeaway](#takeaway)

**Rooms covered:** Windows Logging for SOC, Windows Threat Detection 1, Windows Threat Detection 2, Windows Threat Detection 3

## Hands-on work

- Followed an RDP brute force: a pile of 4625s, then a 4624 type 10 from the same IP.
- Traced a phishing download in Sysmon: browser, zip in Downloads, unzip, user runs it from Explorer.
- Walked process trees by matching ParentProcessId to ProcessId, then filtered by Logon ID for the whole chain.
- Found backdoor accounts, new services and scheduled tasks used for persistence.
- Used Script Block Logging to see the actual PowerShell, not just that it ran.

## Quick reference

### Attack types

- **RDP brute force:** guessing passwords on an exposed Remote Desktop port until one works.
- **Phishing:** an email or download tricks the user into running malware.
- **Double extension:** a file like `invoice.pdf.exe` that looks like a PDF because Windows hides extensions.
- **LNK file:** a shortcut that looks harmless but can run PowerShell to pull down malware.
- **Malicious USB:** an infected drive that skips the firewall and can work offline.
- **Discovery:** the attacker runs built-in commands to learn about the machine.
- **Exfiltration:** zipping up stolen files and sending them out.
- **C2:** the infected machine calls back to the attacker and waits for orders.
- **Persistence:** a service, scheduled task, Run key or backdoor account that keeps access after a reboot.
- **Ransomware:** locks up files or systems, usually the last step.

### Abbreviations

| Short | Meaning |
|---|---|
| RDP | Remote Desktop Protocol |
| C2 | Command and Control |
| LNK | Windows shortcut file |
| PID | Process ID |
| SIEM | Security Information and Event Management |
| AD | Active Directory |
| RAT | Remote Access Trojan |
| IOC | Indicator of Compromise |

### Key terms

- **Logon ID:** the number that ties events from one login session together.
- **Logon type:** how they logged in. 2 = keyboard, 3 = network, 10 = RDP.
- **Process tree:** parent and child processes. Follow it to see how something started.
- **Sysmon:** free Microsoft tool that logs far more than default Windows.
- **Script Block Logging:** records the actual PowerShell code that ran.
- **Ingress tool transfer:** the attacker downloads more tools after getting in.
- **Living off the land:** using built-in Windows tools so nothing new has to be dropped.

### Event IDs to know

| Event ID | Log | Meaning |
|---|---|---|
| 4624 / 4625 | Security | Successful / failed logon |
| 4720 | Security | Account created |
| 4722 | Security | Account enabled |
| 4738 | Security | Account changed |
| 4725 / 4726 | Security | Account disabled / deleted |
| 4732 | Security | User added to a local group |
| 4688 | Security | Process created (off by default) |
| 4697 | Security | Service created |
| 4698 | Security | Scheduled task created |
| 4104 | PowerShell | Script block with the real code |
| 1 | Sysmon | Process created |
| 3 | Sysmon | Network connection |
| 11 | Sysmon | File created |
| 13 | Sysmon | Registry value set |
| 22 | Sysmon | DNS query |

### Attacker commands to recognize

Typical discovery commands:

```powershell
whoami /priv
ipconfig
net user
tasklist /v
```

Typical persistence commands: `sc create` (new service) and `schtasks /create` (new scheduled task).

## Windows Logging Basics

### Why logs matter

- Windows writes down logins, process starts and file creation, with a time and the user.
- Used for incident response, threat hunting and alerts.
- Stored as `.evtx` files in `C:\Windows\System32\winevt\Logs`. Open them in **Event Viewer**.

### Security log: logons

- 4624 is a success, 4625 is a failure. The most useful log that is on by default.
- 4625 can be misleading, so don't jump to conclusions.
- On a 4624 I check the account, **logon type**, source IP and **Logon ID**.
- The Logon ID is the big one because it links everything else to that session.

### Security log: user management

- Attackers make backdoor accounts or add themselves to **Administrators** (4720, 4732).
- They can also disable or delete accounts to slow the SOC down (4725, 4726).
- The lab example was a new account with a name that sounded like a Windows service. Nobody knew it, everyone assumed it was Windows stuff, and that's how ransomware gets in.

### Sysmon

- Logons show who got in, not how. Sysmon **event 1** shows the process, parent, hash and Logon ID.
- Security 4688 does something similar but is off by default and noisy.
- Logs live under Applications and Services Logs > Microsoft > Windows > Sysmon > Operational.
- Sysmon also logs file creates (11), registry changes (13), network connections (3) and DNS (22). You choose what it logs.

### How I check a process

1. Filter for event 1.
2. Look at the process. Red flags: odd folder (`C:\Temp`, `C:\Users\Public`), random name like `aa.exe`, bad hash on VirusTotal.
3. Check the parent the same way. Notepad launching CMD makes no sense.
4. Still not sure, go up the tree by matching ParentProcessId to another event's ProcessId.
5. Filter by the **Logon ID** to see the whole attack chain.

### PowerShell

- Attackers love it because it's trusted and can download, look around and steal.
- Sysmon 1 shows how `powershell.exe` was launched, not what was typed inside the session.
- Turn on **Script Block Logging** (4104) to see the commands.

## Detecting Initial Access

### RDP

- Exposed RDP with a weak password gets breached fast. Nicknamed the "Ransomware Deployment Protocol."
- The order: a scan (not in host logs), then lots of 4625s from one IP, then a 4624 from that same IP.
- Logon type 10 on the success means RDP.
- Many failures followed by a success from the same address is a strong sign of a breach.

### Phishing

- Harder to stop than RDP because users bring the malware in through normal browsing and email.
- Windows hides extensions, so **invoice.pdf.exe** looks like a PDF. `.com`, `.scr` and `.cpl` also run.
- **LNK** files can run PowerShell to download more.

The download chain in Sysmon:

| Step | Sysmon event | What it shows |
|---|---|---|
| 1 | 1 | Browser starts |
| 2 | 11 | Zip lands in Downloads |
| 3 | 11 | Zip gets unzipped |
| 4 | 1 | User runs the file, parent is Explorer |

### USB

- Still works (Raspberry Robin, Camaro Dragon). Skips the firewall.
- Examples: a "gift from HR" drive, or an infected print shop computer that passes malware onto your USB.

## Detecting Discovery and Collection

### Discovery

- Right after getting in, the attacker checks who they are, what the machine does and what security tools run.
- They use built-in commands, so each one shows up as a new process. Easy for them, easy for us to spot.
- Red flag: a weird parent like `invoice.pdf.exe` launching `cmd.exe` and running several in a row.

### Collection

- Depends on the goal: blackmail material, crypto, bank info, or credentials to reach the company network.
- Signs: Notepad opening a CSV it normally wouldn't, searching files for "password," copying app data to a temp folder.
- **A zip made in a temp folder** right after lots of file searching is a good sign of exfil prep.

### Ingress tool transfer

- Attackers start small and download more only when needed: **Seatbelt** (discovery), **Mimikatz** (credentials), **Remcos** (RAT), then ransomware.
- Catch it with Sysmon 1 (the download command), 3 and 22 (network and DNS), and 11 (file on disk).

## Detecting C2 and Persistence

### C2

- How the attacker keeps control. The simplest case is the phishing attachment calling back and waiting (Cobalt Strike was the example).
- Closing off RDP kills a hands-on session, so most set up C2 anyway.

### Persistence

- **Backdoor account:** new user (T1136) added to admins (T1098). Look for 4720 and 4732.
- **New service:** `sc create ... start= auto`. Logs 4697 and Sysmon 1.
- **Scheduled task:** `schtasks /create`. Logs 4698 and Sysmon 1.
- Real services and tasks usually point to system or program folders, not Temp or a user folder.
- **Startup folder** is Sysmon 11. **Run keys** are Sysmon 13. Both wait for a user to log in before they run.

### Impact

- Botnets (Kraken), spying (Volt Typhoon hid in a US electric utility's network for almost a year), or a way into the rest of the network.
- In Windows networks that means AD, and the big fear is ransomware. The McLaren hospitals attack hit 743,000 patients.

## Completed

![TryHackMe checklist showing the four Windows Security Monitoring rooms completed](images/11-completion-1.jpg)

*All four rooms finished.*

## Takeaway

The Logon ID is the thread that ties every event in a session together. Once I had it, the attack chain fell out.

**What surprised me:**

- Windows hides file extensions by default, so a double extension fools a lot of people.
- Sysmon 1 only shows that `powershell.exe` launched and how. Without 4104 you can't see what was typed after that.
- An unknown account got ignored because the name sounded like Windows.
- Default logs alone can catch an RDP breach: failures, then a success from the same IP.

## Analyst review

Tie the account and logon type to a specific computer and event record.

### From my study notes

- Phishing: an email or download tricks the user into running malware.
- Double extension: a file like invoice.pdf.exe that looks like a PDF because Windows hides extensions.
- Malicious USB: infected drive that skips the firewall and can work offline.
- Discovery: attacker runs built-in commands to learn about the machine.
- Exfiltration: zipping up stolen files and sending them out.

### Investigation notes

For a remote logon, I’d check the destination computer, source address, account and logon type together. Then I’d look for process creation and group changes in the same session. A matching username on a different computer may belong to a separate session.
