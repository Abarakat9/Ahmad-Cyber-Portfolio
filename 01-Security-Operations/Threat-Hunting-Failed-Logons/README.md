# Threat Hunting: Failed Logon Analysis

A proactive hunt in **Microsoft Defender Advanced Hunting** across a shared cyber-range workspace (`LAW-Cyber-Range`), looking for password-guessing activity before any alert fired.

## The hunt

```kql
DeviceLogonEvents
| where LogonType has_any ("Network", "Interactive", "RemoteInteractive", "Unlock")
| where ActionType == "LogonFailed"
| where isnotempty(RemoteIP)
| summarize Attempts = count() by ActionType, RemoteIP, DeviceName
| order by Attempts
```

![KQL hunt for failed logon attempts](images/kql-query-to-check-failedattempts.jpg)

The query returned 258 result rows, surfacing external IPs hammering internet-facing lab VMs. The top source (`187.136.164.101`) had 192 failed attempts against a single machine, with several other IPs in the 90 to 170 range across different targets.

## Thought process

- **Start from logon telemetry, not alerts**: hunting means asking the data a question ("who is failing to log on, from where, how often?") instead of waiting for a rule to fire.
- **Filter to remote-capable logon types** and non-empty `RemoteIP` to focus on network-based guessing rather than local lockouts.
- **Aggregate by source and target** so the output reads as an attacker-centric leaderboard. The natural next pivots are "did any of these IPs succeed?" and "should any be blocked or fed into a detection rule?"

This hunt is the exploratory counterpart to the [Virtual Machine Brute Force Detection](../VM-Brute-Force-Detection/) project, where the same telemetry pattern was turned into a scheduled Sentinel analytics rule.

## How I would extend the hunt

Pivot from the reported source address into affected usernames and devices. Compare failed and successful events and distinguish a single-account brute force pattern from a multi-account spray. Review whether a shared NAT, scanner or service misconfiguration could explain the count.

## Hunt closure

Preserve the exact search window and source event fields. Document the strongest evidence for the verdict, affected hosts and uncertainty. Escalate a verified suspicious successful logon rather than treating all failures as compromise.
