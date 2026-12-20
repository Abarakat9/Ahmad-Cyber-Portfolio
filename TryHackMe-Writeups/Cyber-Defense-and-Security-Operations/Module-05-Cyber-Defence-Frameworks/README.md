# Cyber Defence Frameworks

**ITEC 426, Module 5** | TryHackMe

The models a SOC uses to describe attacks: Pyramid of Pain, Cyber Kill Chain, Unified Kill Chain and MITRE ATT&CK, with two hands-on challenges.

## Rooms

- Pyramid of Pain
- Cyber Kill Chain
- Unified Kill Chain
- MITRE
- Summit
- Eviction

## Tools used

- MITRE ATT&CK Navigator
- Summit detection simulator

## What I did

- Ranked IOCs from hashes up to TTPs and why detecting higher up costs the attacker more.
- Mapped the 2013 Target breach onto the Kill Chain.
- Broke the Unified Kill Chain into In, Through and Out phases.
- Used ATT&CK Navigator to look up a threat group's techniques and plan defenses (Eviction).
- In Summit, kept raising detections up the pyramid until the simulated attacker ran out of options.

## Main commands

| Command / filter | What it does |
|---|---|
| `TTP breakdown` | Tactic = why, Technique = how (e.g. T1136), Sub-technique = flavor, Procedure = real-world execution. |
| `Pyramid levels` | Hash, IP, Domain, Host artifact, Network artifact, Tool, TTP. |

## Takeaway

Blocking a hash is trivial to dodge. Detecting behavior forces the attacker to rebuild everything.

## Screenshots

![Cyber Defence Frameworks completion screenshot 1](images/05-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
