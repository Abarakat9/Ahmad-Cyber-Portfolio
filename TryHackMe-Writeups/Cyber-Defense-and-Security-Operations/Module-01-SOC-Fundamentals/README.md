# SOC Fundamentals

**ITEC 426, Module 1** | TryHackMe

Intro to how a SOC is built, who does what on the blue team, and why people and systems are both attack vectors.

## Rooms

- Junior Security Analyst Intro
- SOC Role in Blue Team
- Humans as Attack Vectors
- Systems as Attack Vectors
- Networking Concepts

## Tools used

- TryHackMe browser lab
- Windows `ipconfig`
- OSI and TCP/IP models

## What I did

- Mapped out the SOC roles (analyst, engineer, manager, incident responder) and where the red, blue and GRC teams fit.
- Compared an MSSP to an internal SOC. An MSSP covers many customers and sees a lot more incidents.
- Went through social engineering and impersonation, and why security awareness training is the main mitigation for people.
- Covered system-side risk: vulnerabilities, supply chain attacks, patching and pentesting.
- Rebuilt the OSI model and the common ports (21, 22, 80, 443, 445, 3389) from memory.

## Main commands

| Command / filter | What it does |
|---|---|
| `ipconfig` | Shows the host's IP, subnet mask and default gateway on Windows. `/all` adds MAC and DNS servers. |
| `TCP vs UDP` | TCP does the SYN, SYN/ACK, ACK handshake and guarantees delivery (segments). UDP skips it for speed (datagrams). |

## Takeaway

Humans are still the weakest link. Most of what a SOC catches starts with a person clicking something or a system nobody patched.

## Screenshots

![SOC Fundamentals completion screenshot 1](images/01-completion-1.jpg)

![SOC Fundamentals completion screenshot 2](images/01-completion-2.jpg)

![SOC Fundamentals completion screenshot 3](images/01-completion-3.jpg)

![SOC Fundamentals completion screenshot 4](images/01-completion-4.jpg)

![SOC Fundamentals completion screenshot 5](images/01-completion-5.jpg)

---

No flags, answers or passwords from the rooms are included here.
