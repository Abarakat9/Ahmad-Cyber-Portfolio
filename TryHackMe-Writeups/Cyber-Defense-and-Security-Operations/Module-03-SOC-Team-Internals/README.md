# SOC Team Internals

**ITEC 426, Module 3** | TryHackMe

How an L1 actually works an alert queue: triage, reporting, escalation, enrichment, metrics, EDR and SOAR.

## Rooms

- SOC L1 Alert Triage
- SOC L1 Alert Reporting
- SOC Workbooks and Lookups
- SOC Metrics and Objectives
- Intro to EDR
- Intro to SOAR
- Intro to Phishing

## Tools used

- SIEM alert queue
- EDR console
- SOAR playbooks
- Ticketing

## What I did

- Worked alerts in priority order: unassigned first, then critical, then oldest.
- Ran the triage flow: assign, move to In Progress, check who and what is affected, look around the event, check threat intel, then verdict and comment.
- Wrote alert comments using the 5 Ws so L2 doesn't have to redo my work.
- Used identity and asset inventories plus the network diagram to enrich alerts.
- Learned what MTTD, MTTA and MTTR measure, and that MTTA is the one L1 owns.

## Main commands

| Command / filter | What it does |
|---|---|
| `Triage order` | New/unassigned, then severity, then age. An older alert means the attacker has had more time. |
| `EDR response actions` | Isolate host, kill process, quarantine file, remote shell, pull artifacts. Isolation is heavy on a business-critical box. |
| `SOAR playbook` | Branching workflow, e.g. VPN brute force: login history, IP rep, any success, disable user, open ticket. |

## Takeaway

The alert comment is the handoff. Raw logs age out in months but the alert stays, so the context has to live there.

## Screenshots

![SOC Team Internals completion screenshot 1](images/03-completion-1.jpg)

---

No flags, answers or passwords from the rooms are included here.
