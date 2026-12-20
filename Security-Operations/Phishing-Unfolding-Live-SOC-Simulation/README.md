# Phishing Unfolding: Live SOC Simulation

A live phishing attack playing out inside a corporate network, worked in real time in the TryHackMe SOC Simulator. Alerts arrive as the attacker moves, and the job is to triage each one, connect them into a single attack chain, and document the breach as it happens.

**Platform:** TryHackMe SOC Simulator (SIEM-driven alert queue, live case reporting)
**Focus:** alert triage · phishing · PowerShell · reverse shells · DNS · case reporting · MITRE ATT&CK

## Scenario

A phishing email lands, and the compromise unfolds from there. Each phase of the breach shows up as new alerts in the queue, mixed in with benign noise, under time pressure.

## What I did

- **Monitored and triaged live alerts** as the attack progressed, deciding true positive or false positive on each one.
- **Identified the critical events in the chain:** malicious PowerShell executions, reverse shell connections back to the attacker, and suspicious DNS requests.
- **Pieced together the attack chain in real time**, linking each alert to the stage of the breach it belonged to.
- **Wrote case reports** for the malicious activity so the team could understand the full scope of the breach and what to do next.

## Results

SOC Simulator record across the scenarios I've completed:

| Metric | Result |
|---|---|
| Alerts closed | 39 |
| True positive identification rate | 100% |
| False positive identification rate | 100% |
| Mean resolution time | 4 minutes (improved 31% this month) |

![SOC Simulator stats](images/soc-sim-stats.jpg)
*Progress and stats from the SOC Simulator*

![Identification accuracy](images/soc-sim-accuracy.jpg)
*True positive and false positive identification accuracy*


> Scenario-specific answers and flags are left out on purpose.
