# Cyber Defence Frameworks

TryHackMe | Cyber Defense and Security Operations path | Tools: MITRE ATT&CK Navigator, Summit detection simulator

The models a SOC uses to describe attacks: Pyramid of Pain, Cyber Kill Chain, Unified Kill Chain and MITRE ATT&CK. I also used them hands-on in two challenges, Summit and Eviction.

**Rooms covered:** Pyramid of Pain, Cyber Kill Chain, Unified Kill Chain, MITRE, Summit, Eviction

**On this page:** [Pyramid of Pain](#pyramid-of-pain) | [Cyber Kill Chain](#cyber-kill-chain) | [Unified Kill Chain](#unified-kill-chain) | [MITRE ATT&CK](#mitre-attck) | [Hands-on challenges](#hands-on-challenges) | [Completed](#completed) | [Takeaway](#takeaway)

---

## Pyramid of Pain

Ranks IOCs by how much pain they cause attackers when you detect them. Listed from the bottom of the pyramid to the top:

| Level | Pain for the attacker | Why |
|---|---|---|
| 1. **Hash values** | Trivial | One bit change = new hash. Useless as a long-term IOC. |
| 2. **IP addresses** | Easy | Attackers rotate IPs or use Fast Flux to hide behind constantly changing addresses. |
| 3. **Domain names** | Simple | Cheap to register new ones, or hide behind shorteners. |
| 4. **Host artifacts** | Annoying | Dropped files, registry changes, weird processes. Makes them rebuild tooling. |
| 5. **Network artifacts** | Annoying | User-agents, beacon patterns, URI structures. Caught with Wireshark/TShark or Snort. |
| 6. **Tools** | Challenging | Take away their malware or backdoor and they have to build or source new ones. |
| 7. **TTPs** | Tough | Their actual behavior and methodology (MITRE ATT&CK territory). Hitting this level forces a total rework, not just a swap. |

The higher up you detect, the more you cost the attacker.

---

## Cyber Kill Chain

Lockheed Martin's 7-stage model (2011) for how an intrusion unfolds.

1. **Reconnaissance**: OSINT, email harvesting (theHarvester, Hunter.io), scraping social media.
2. **Weaponization**: bundling malware and an exploit into a payload (infected docs, malicious macros, infected USB drives).
3. **Delivery**: getting it to the victim through phishing, USB drops or watering holes.
4. **Exploitation**: triggering it. A clicked link, an opened attachment, a zero-day.
5. **Installation**: setting up persistence with web shells, Meterpreter or run keys, and timestomping to hide the files.
6. **Command & Control**: beaconing home over HTTP/HTTPS or DNS tunneling.
7. **Actions on Objectives**: the actual goal. Creds, lateral movement, exfil, deleting backups.

**Where it falls short:** it hasn't really been updated since 2011, it doesn't cover insider threats well, and modern attackers chain TTPs in ways this linear model doesn't capture.

**Practice:** I mapped the 2013 Target breach onto the chain, from spearphishing through to data exfil.

---

## Unified Kill Chain

An 18-phase framework (2017) meant to complement, not replace, the Kill Chain and ATT&CK. It accounts for attackers looping back through phases instead of moving in a straight line.

| Stage | Phases |
|---|---|
| **In** (foothold) | Reconnaissance → Weaponization → Delivery → Social Engineering → Exploitation → Persistence → Defense Evasion → Command & Control |
| **Through** (spreading out) | Pivoting → Discovery → Privilege Escalation → Execution → Credential Access (Mimikatz, etc.) → Lateral Movement |
| **Out** (objectives) | Collection → Exfiltration → Impact (ransomware, wipes, DoS) → Objectives (the actual endgame: money, sabotage, reputation damage) |

---

## MITRE ATT&CK

A knowledge base of real-world adversary behavior, built by MITRE since 2013. It covers Windows, macOS, Linux and cloud, plus separate Mobile and ICS matrices.

**TTP = the anatomy of an attack:**

- **Tactic** = why (e.g. Reconnaissance)
- **Technique** = how (e.g. Active Scanning)
- **Sub-technique** = the specific flavor (IP block scan, vuln scan, wordlist scan)
- **Procedure** = the real-world execution

Every technique has an ID (e.g. T1136), a description, known groups and software that use it, mitigations, and detections. The **Navigator** tool lets you map and annotate all this visually.

**Why people bother with it:** it's a shared vocabulary.

- CTI teams build actor profiles
- SOC analysts add context to alerts
- Detection engineers map rules to it
- IR teams reconstruct timelines
- Red teams build emulations off it

**Example (Mustang Panda, China-based):** phishing → scheduled tasks for persistence → file obfuscation → Cobalt Strike for C2.

---

## Hands-on challenges

- **Summit**: I kept raising detections up the Pyramid of Pain until the simulated attacker ran out of options.
- **Eviction**: I used ATT&CK Navigator to look up a threat group's techniques and plan defenses against them.

---

## Completed

![All six framework rooms checked off](images/05-completion-1.jpg)

*Pyramid of Pain, Cyber Kill Chain, Unified Kill Chain, MITRE, Summit and Eviction, all checked off.*

---

## Takeaway

Blocking a hash is trivial to dodge. Detecting behavior forces the attacker to rebuild everything.

## Analyst review

Use observable behavior to support a technique mapping. Record the evidence separately from the label.

### Investigation notes

A technique label helps another analyst find related activity. I’d keep the original event and explain the mapping in one sentence. If the only clue is a process name, the parent process, arguments and surrounding activity may change how I classify it.
