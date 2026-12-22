# Linux Security Monitoring

TryHackMe | Cyber Defense and Security Operations path | Tools: grep, auditd, ausearch, auth.log, syslog, nginx logs

Investigating Linux hosts with auth.log, app logs and auditd to catch SSH abuse, web exploitation, privilege escalation and persistence. I judged SSH logins, walked process trees back to the entry point, and followed full attack chains like the Dota3 cryptominer.

**On this page:** [Hands-on work](#hands-on-work) · [Quick reference](#quick-reference) · [Linux Logging for SOC](#linux-logging-for-soc) · [Detecting Initial Access](#detecting-initial-access) · [Detecting Discovery and Tool Transfer](#detecting-discovery-and-tool-transfer) · [Detecting Attack Chains](#detecting-attack-chains) · [Detecting Persistence](#detecting-persistence) · [Takeaway](#takeaway)

**Rooms covered:** Linux Logging for SOC, Linux Threat Detection 1, Linux Threat Detection 2, Linux Threat Detection 3

## Hands-on work

- Pulled Accepted and Failed SSH logins from auth.log and judged them by auth method, source IP and time.
- Tracked user creation, group changes and sudo commands.
- Used auditd to walk a process tree from a web server process to a reverse shell.
- Found persistence in cron, systemd services and authorized_keys.

## Quick reference

### Attack types

- **SSH brute force:** a botnet guesses weak passwords on an exposed SSH port until one works.
- **Web exploitation (T1190):** a bug in a public service, like command injection in a web app, gives the attacker a foothold.
- **Supply chain compromise:** a trusted package or library is backdoored and infects everyone who installs it (XZ Utils, tj-actions).
- **Typosquatting:** a malicious package with a name one letter off, like `fastpi` instead of `fastapi`.
- **Discovery:** built-in commands to learn about the host, users, processes and network.
- **Ingress tool transfer:** downloading more tools with wget, curl or scp.
- **Reverse shell:** the victim connects out to the attacker, who then runs commands.
- **Privilege escalation:** going from a low-privilege service user to root (PwnKit exploit, SUID binary, stolen SSH key).
- **Persistence:** cron job, systemd service, new user, backdoored SSH key or web shell.
- **Cryptominer / botnet (Hack and Forget):** automated attacks at scale, like Dota3 running XMRig.
- **Targeted attacks:** espionage and ransomware against specific victims, often through hypervisors.

### Abbreviations

| Short | Meaning |
|---|---|
| SOC | Security Operations Center |
| SIEM | Security Information and Event Management |
| PID / PPID | Process ID / Parent Process ID |
| AUID | Audit User ID |
| SUID | Set User ID permission bit |
| C2 | Command and Control |
| EDR | Endpoint Detection and Response |
| DFIR | Digital Forensics and Incident Response |
| TI | Threat Intelligence |
| APT | Advanced Persistent Threat |

### Key terms

- **auid vs uid:** auid is the account that originally logged in. uid is who ran the command, which changes after sudo or su.
- **System call:** how a program asks the OS to do something, like `execve` to run a program. EDRs and auditd all watch these.
- **Process tree:** follow the parent of a process up to PID 1 to see what really started it.
- **Auditd rule key:** a tag on a rule, like `proc_wget`, that makes events easy to filter.
- **Hack and Forget:** fast, automated attacks that do not care who the victim is.
- **Hypervisor:** the host that runs many VMs. One breach there hits all of them.
- **Shell builtin:** a command like `echo` that is part of bash. It never starts its own process, so auditd only shows "bash".

### Commands to know

| Command | What it does |
|---|---|
| `cat /var/log/auth.log \| grep Accepted` | Successful SSH logins. Swap in `Failed` for failures. |
| `grep -E 'useradd\|usermod' /var/log/auth.log` | User creation and group changes. |
| `grep COMMAND= /var/log/auth.log` | Commands run with sudo. |
| `ausearch -i -k <key>` | Events matching an auditd rule key. `-i` turns uids and syscall numbers into names. |
| `ausearch -i -x <command>` | Events for one command, like `whoami`. |
| `ausearch -i --pid <pid>` | Walk up to the parent of a process. |
| `ausearch -i --ppid <pid>` | List the children of a process. |
| `ausearch -i -f <path>` | File changes, like `/etc/systemd` or `authorized_keys`. |
| `ausearch -i -if <file>` | Read an exported audit log. |

- `whoami`, `id`, `uname -a`, `ps aux`, `ss -tnlp`: typical discovery commands.
- `wget`, `curl`, `scp`: typical tool download commands.

## Linux Logging for SOC

### Text logs

- Linux logs most things as plain text in **/var/log**, so any text editor works. No Event Viewer.
- The downside is no event codes and no strict format, so you search with grep.
- **/var/log/syslog** is a stream of many system events. Use `grep` to keep or `grep -v` to remove a word like CRON.
- Not sure where something is logged? `ls -l /var/log` shows what the system keeps.
- Unlike Windows, admins can easily change log format, detail and location, so logs can differ between servers.

### Authentication logs

- **/var/log/auth.log** (or `/var/log/secure` on RHEL) is the first file to check.
- Look for "session opened" and "session closed" to see local, SSH, cron and sudo logins.
- sshd lines show Accepted and Failed logins with the method, user and source IP.
- User management shows up too: passwd, useradd, usermod and userdel.
- Sudo logs the full command after `COMMAND=`.

### Other common logs

- **kern.log** for the kernel, **dpkg.log** or **apt** for Debian packages, **dnf.log** or **yum.log** for RHEL packages. Useful in DFIR but rarely checked day to day.
- App logs like nginx `access.log` show every web request.
- **Bash history** (`~/.bash_history`) stores typed commands but is easy to dodge. A leading space (on most default setups), putting the commands in a script, or using another shell like `/bin/sh` all keep them out of it.
- Top three SOC sources: auth.log, app logs and runtime logs.

### Runtime monitoring and auditd

- Normal logs cannot reliably say which process ran or which file was opened. Runtime tools can.
- They all watch **system calls**. Programs cannot open files or start processes without them.
- **Auditd** is the native Linux option, since the audit framework is part of the kernel. Rules live in `/etc/audit/rules.d/` and logs go to `/var/log/audit/audit.log`.
- Logging everything makes too much noise, so SOC teams build balanced rulesets for high-risk events.
- File rules can watch things like `sshd_config` for changes.
- Alternatives that are easier to read and ingest: Sysmon for Linux, Falco (containers), Osquery and EDRs.

One event is several lines:

| Record | What it holds |
|---|---|
| PROCTITLE | The command line |
| CWD | The folder it ran from |
| EXECVE | The program and its arguments |
| SYSCALL | pid, ppid, auid, uid, tty, exe and key |

## Detecting Initial Access

### SSH

- Over 40 million machines had SSH exposed in 2025. Same idea as RDP on Windows (External Remote Services).
- Key-based risks: keys stored in a GitHub repo or Ansible server, or stolen by an infostealer.
- Password-based risks: weak test passwords, a contractor using 12345678, or an old forgotten server on the Internet.
- To judge a login, list the Accepted lines. Red flags are password auth, an external IP, and an odd time of day.
- A login with a public key from an internal IP at a regular time (like Ansible) is likely fine, but still verify it.
- Also check who owns the user, what TI says about the IP, and whether brute force came before the login.

### Public services

- Web servers, mail servers, databases, VPNs and firewalls can all be entry points (T1190). Examples: Zimbra CVE, exposed Docker API, Palo Alto CVE, WordPress plugins.
- App logs rarely say "I am being exploited," but they still help. Web logs show web attacks, DB logs show odd queries, VPN logs show odd logins.
- TryPingMe example: the app runs `ping` with unfiltered input. Requests like `/ping?host=;whoami` show command injection. The IP sending commands is likely the attacker.

### Process tree analysis

- The universal way to find initial access. Start at the suspicious command and walk up with `--pid` until PID 1.
- Example: `whoami` was launched by `sh`, which was launched by a Python web app. That points to a service breach.
- Then list the app's other children with `--ppid`. A `curl` piped into `sh` is clear evidence.

```bash
ausearch -i -x whoami        # find the suspicious command, note its ppid
ausearch -i --pid <ppid>     # who started it? repeat until PID 1
ausearch -i --ppid <app pid> # what else did that app launch?
```

### Human-led and supply chain

- Phishing and USB are rarer on servers, but admins still run things like `curl | bash` from a forum, or mistype a package name.
- Supply chain: a backdoor in XZ Utils nearly hit millions of servers. A breach of the tj-actions GitHub Action leaked secrets from projects that used it.
- If a trusted app suddenly runs malicious commands, think service breach.

## Detecting Discovery and Tool Transfer

### Discovery

- Most Linux breaches are automated first. The human joins once the entry point works.
- OS and files: `pwd`, `ls /`, `env`, `uname -a`, `hostname`.
- Users: `id`, `whoami`, `w`, `last`, `cat /etc/passwd`.
- Processes and network: `ps aux`, `ip a`, `arp -a`, `ss -tnlp`.
- Cloud or sandbox checks: `systemd-detect-virt`, `lsmod`, `uptime`, `pgrep` for EDR names.
- **whoami** is the one to watch. Real apps rarely need it, so a detection rule on it can catch attackers.

### Specialized discovery

- Data stealers: `history | grep pass`, `find / -name .env`, `find` for `id_rsa`.
- Miners: `cat /proc/cpuinfo`, `lscpu`, `free -m`.
- Network scanners: `ping` or an `nc` loop across a subnet on port 22.
- Context is the hard part. A web server running whoami is bad. A monitoring tool pinging the network is normal. Build the process tree to tell them apart.

### Ingress tool transfer

- Three preinstalled commands do most of it: **wget**, **curl** and **scp**.
- If the attacker pushes a file in over SSH from their side, their command never shows on the victim. The main trace is a new SSH login in auth.log.
- If the victim pulls the file with `scp`, the command shows in auditd.
- Other signs: a download from a bad IP or domain or from GitHub, a new file in `/tmp` or `/var/tmp`, files named like `exploit` or `shell.php`, and EDR alerts.

## Detecting Attack Chains

### Dota3 cryptominer

- A botnet of more than 2000 IPs in 94 countries scans for SSH and brute forces root with the top 1000 passwords.
- Discovery asks for CPU and RAM, which points to a miner.
- It changes the user's password and replaces `authorized_keys` with its own key (the "mdrfckr" comment), which locks the owner out.
- It uploads `dota3.tar.gz` with scp, unpacks it into a hidden folder like `/tmp/.X26-unix`, then runs **tsm** (SSH scanner) and **initall** (starts the XMRig miner) with `nohup`.
- Detect it with: Accepted password logins from external IPs, spikes of discovery commands, hidden files in `/tmp`, `nohup`, and SSH scans of `192.168.*` and `172.16.*`.

### Reverse shells

- Used when the entry point is awkward (web bugs, exploits) and the attacker needs a real shell. SOC treats them as critical.
- Common ways: bash with `/dev/tcp`, `socat`, and Python with `pty.spawn`.
- Find it with `ausearch -i -x socat`, go up with `--pid` to the app (TryPingMe), then list what the shell ran with `--ppid`.

### Privilege escalation

- Initial access is often a low-privilege service user. Attackers use discovery results to pick an escalation.
- There are too many exploits to detect each one, so look at the events around it: a discovery spike, a download or compile in `/tmp`, then exfiltration with `tar` and `scp`.
- To confirm success, compare the uid. If PwnKit ran as `serviceuser` and its child bash runs as root, it worked.

| What they find | How they use it |
|---|---|
| Unpatched system software | An exploit like PwnKit, which abuses the `pkexec` program in polkit |
| A SUID binary like `env` | `/bin/env /bin/bash -p` |
| An exposed backup SSH key | `ssh` in as root |

## Detecting Persistence

### Malware persistence

- **Cron:** the simplest and most popular. APT29 used an `@reboot` line in the user's crontab under `/var/spool/cron`. Rocke put a `*/10` job in `/etc/cron.d/root` that re-downloads its script.
- **Systemd:** a `.service` file in `/lib/systemd/system` or `/etc/systemd/system`. Sandworm used a fake "cloud-online" service.
- Both are text files, so auditd can watch them: `/etc/crontab`, `/etc/cron.d`, `/var/spool/cron`, and the systemd folders.
- Also watch the processes: `crontab -e`, `nano /etc/crontab`, and `systemctl enable`.

### Account persistence

- **New user:** `useradd`, then `usermod` to the sudo group. Shows in auth.log, and auditd can rebuild the tree with `--ppid`.
- **Backdoored SSH key:** one extra line in `~/.ssh/authorized_keys`. Hard to spot since it blends in with real keys.
- Watch the `authorized_keys` file with auditd rather than process events, because an `echo` into the file only shows up as "bash".
- **Application persistence:** a web shell added through a breached admin account (like WordPress). Auditd and system logs often never see it. If malware keeps coming back, suspect a public app.

### Targeted attacks and impact

- One Linux server (firewall, web or mail) can open the door to a mostly Windows network.
- Espionage: Kimsuky installed a backdoor on Linux targets using systemd persistence.
- Ransomware: hypervisors are a top target. A few Linux hosts can hold hundreds of Windows VMs.

## Completed

![TryHackMe checklist showing the four Linux Security Monitoring rooms completed](images/12-completion-1.jpg)

*All four rooms finished.*

## Takeaway

auid vs uid matters. auid is who originally logged in, so it survives sudo and su and shows who really did it.

**What surprised me:**

- Linux has no event IDs like Windows, so you really do search plain text with grep.
- An attacker can scp a file onto a server and their command never shows on it. The main trace is just another SSH login.
- `echo ... >> authorized_keys` is logged as just "bash" because echo is a builtin.
- Bash history is easy to skip with a leading space, so it is not a reliable log.
- Dota3 changes the victim's password so competing botnets cannot get in.

## Analyst review

Check the time zone, authentication service and session owner before merging Linux logs.

### From my study notes

- Typosquatting: a malicious package with a name one letter off, like fastpi instead of fastapi.
- Discovery: built-in commands to learn about the host, users, processes and network.
- Ingress tool transfer: downloading more tools with wget, curl or scp.
- Targeted attacks: espionage and ransomware against specific victims, often through hypervisors.

### Investigation notes

On a shared Linux server, the identity originally authenticated can differ from the effective user running a process. I’d retain both where available, record the host time zone and compare the service logs with the audit trail before assigning an action to a person.
