# SOC Team Internals

TryHackMe | Cyber Defense and Security Operations path | Tools: SIEM alert queue, EDR console, SOAR playbooks, ticketing

How an L1 actually works an alert queue: triage, reporting, escalation, enrichment, metrics, EDR and SOAR. I worked alerts in priority order and wrote alert comments using the 5 Ws so L2 wouldn't have to redo my work.

**Rooms covered:** SOC L1 Alert Triage, SOC L1 Alert Reporting, SOC Workbooks and Lookups, SOC Metrics and Objectives, Intro to EDR, Intro to SOAR, Intro to Phishing

**On this page:** [Alerts](#alerts) | [Reporting and escalation](#reporting-and-escalation) | [Enrichment](#enrichment) | [Metrics](#metrics) | [EDR](#edr) | [SOAR](#soar) | [Completed](#completed) | [Takeaway](#takeaway)

---

## Alerts

Event → logged → shipped to SIEM/EDR → rule fires → alert. The whole point is that you triage dozens of alerts instead of reading millions of logs.

Alerts usually live in the SIEM (Splunk ES, Elastic). EDR has its own dashboard, but it normally feeds the SIEM. Bigger teams add SOAR on top. Some places just use Jira or TheHive tickets.

**Who does what:**

- **L1** sorts good from bad and escalates.
- **L2** does the deep work and remediation.
- **Engineers** tune the rules.
- **The manager** watches the numbers.

**Fields that matter:**

- Severity
- Status (New → In Progress → Closed)
- Verdict (true positive or false positive)
- Assignee

An alert fires a few minutes after the actual event, so alert time ≠ event time.

**Picking what to work:** new/unassigned only → critical first → oldest first. An older breach means the attacker has had more time.

**Triage flow:**

1. Assign it to yourself, move it to In Progress and read it.
2. Work out who's affected.
3. Work out what happened.
4. Look at what happened around it.
5. Check threat intel.
6. Verdict, comment, close.

---

## Reporting and escalation

The comment is the handoff. L2 shouldn't have to redo your work. Raw logs also get deleted after about 3 to 12 months, while alerts are usually kept much longer.

**The 5 Ws:** who, what, when, where, and **why** you called it what you called it.

**Escalate when:**

- It's a real attack
- Remediation is needed
- Someone outside the SOC needs telling
- You just don't get it. Better to ask than close blind.

**Weird situations worth knowing:**

| Situation | What to do |
|---|---|
| L2 isn't answering on a critical | Go to L3, then the manager |
| Slack or Teams account is compromised | Call the user. Don't message them in the thing that's compromised. |
| Buried in alerts | Work the order, but tell L2 |
| You realize days later you got one wrong | Say something. Attackers sit quiet for weeks. |
| Logs are broken | Don't skip it, report it |

---

## Enrichment

- **Identity inventory** = who the user is (AD/Entra, Okta, HR system).
- **Asset inventory** = what the box is (AD, EDR agents, Intune/Jamf).
- **Network diagram** = what the subnet or port means.

Workbooks, playbooks, runbooks: pretty much the same thing, instructions for each alert type. The order is enrichment → investigation → escalation.

---

## Metrics

| Metric | What it measures | Example target |
|---|---|---|
| **MTTD** (Mean Time to Detect) | Attack to detection | About 5 min |
| **MTTA** (Mean Time to Acknowledge) | Alert to L1 picking it up | About 10 min |
| **MTTR** (Mean Time to Respond) | How long it takes to actually stop it | About 60 min |

An 8/5 team means a Saturday alert sits until Monday.

**If a number is bad:**

- **MTTD**: it's the rules or log delay.
- **MTTA**: notifications or an uneven queue.
- **MTTR**: slow escalation or no documented procedures.
- **False positive rate** over about 80%: the rules need tuning.

MTTA is the one L1 actually owns.

---

## EDR

EDR works at the host level and follows the endpoint off the network. It's host-only though: it sees the connections its own host makes, but it won't catch threats across the rest of the network. Examples: Falcon, SentinelOne, Defender for Endpoint.

**Three pillars:** visibility, detection, response.

### EDR vs AV

Traditional AV mostly checks if it's seen the file before. EDR watches behavior:

- Word spawning PowerShell
- Obfuscated commands
- Injection into `svchost.exe`
- Weird outbound connections

Signature-based AV can call that whole chain clean.

### How it works

Agents (aka sensors) sit on the endpoint collecting telemetry → the console correlates it. Telemetry = processes, network connections, command line, file changes, registry.

**Detection:** behavioral, anomaly/baseline, IOC matching, ATT&CK mapping, machine learning.

**Response:**

- Isolate the host
- Kill the process
- Quarantine the file
- Open a remote shell (RTR in Falcon)
- Pull artifacts (memory dump, event logs, registry hives)

Isolating is heavy-handed. On a business-critical box, killing the process might be the better call.

---

## SOAR

SOAR ties SIEM, EDR, firewall, IAM and ticketing into one place. It exists because of alert fatigue, disconnected tools, and processes that only live in people's heads.

- **Orchestration** = connecting the tools.
- **Automation** = it runs the steps itself.
- **Response** = acting across all of them from one console.

**Playbook** = a branching workflow for a recurring alert type. For example, a VPN brute force:

pull login history → check IP reputation → check for successful logins → disable user → open ticket

It doesn't replace analysts. Analysts write the playbooks, and the real ones (phishing, CVE patching) still have manual checkpoints where someone has to make a call.

---

## Completed

![All SOC Team Internals rooms checked off](images/03-completion-1.jpg)

*Alert triage, reporting, workbooks, metrics, EDR, SOAR and the phishing scenario, all checked off.*

---

## Takeaway

The alert comment is the handoff. Raw logs age out in months but the alert stays, so the context has to live there.

## Analyst review

Document who made the triage decision and what would change it.

### From my study notes

- Triage: assign to yourself, move to In Progress, read it. Then who's affected, what happened, what happened around it, check threat intel. Then verdict + comment + close.
- Escalate when: real attack, remediation needed, someone outside SOC needs telling, or you just don't get it. Better to ask than close blind.

### Investigation notes

If the first analyst has confirmed delivery of an email but has no endpoint visibility, the handoff should say exactly that. A second analyst can check browser and process activity without repeating the entire message review. A short note about the missing data also keeps the team from closing the case too early.
