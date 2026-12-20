# Linux Security Monitoring

**ITEC 426, Module 12** | TryHackMe

Investigating Linux hosts with auth.log, app logs and auditd to catch SSH abuse, web exploitation, privilege escalation and persistence.

## Rooms

- Linux Logging for SOC
- Linux Threat Detection 1
- Linux Threat Detection 2
- Linux Threat Detection 3

## Tools used

- grep
- auditd / ausearch
- auth.log, syslog, nginx logs

## What I did

- Pulled Accepted and Failed SSH logins from auth.log and judged them by auth method, source IP and time.
- Tracked user creation, group changes and sudo commands.
- Used auditd to walk a process tree from a web server process to a reverse shell.
- Found persistence in cron, systemd services and authorized_keys.

## Main commands

| Command / filter | What it does |
|---|---|
| `grep Accepted /var/log/auth.log` | Successful SSH logins. Swap in `Failed` for failures. |
| `grep -E 'useradd\|usermod'` | User creation and group changes. |
| `ausearch -i -k <key>` | Events for an audit rule key. `-i` makes uid/syscalls readable. |
| `ausearch -i --ppid <pid>` | List children of a process to walk the tree down. |
| `ausearch -i -f <path>` | Changes to a file like sshd_config or authorized_keys. |

## Takeaway

auid vs uid matters. auid is who originally logged in, so it survives sudo and su and shows who really did it.

## Screenshots

![Linux Security Monitoring completion screenshot 1](images/12-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
