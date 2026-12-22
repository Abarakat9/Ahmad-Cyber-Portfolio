# Virtual Machine Brute Force Detection: Sentinel + Defender for Endpoint

Detecting and investigating brute-force logons against lab virtual machines in Microsoft Sentinel: rule creation, incident triage, host containment, and closing the ticket as a **True Positive**.

**MITRE ATT&CK:** T1110 (Brute Force)

## Step 1: Build the analytics rule

I created a scheduled analytics rule in Sentinel over Defender for Endpoint logon data.

![Analytics rule general settings](images/general-rules.jpg)

The logic counts failed logons per device and source IP, and alerts when any one IP hits 50 or more:

```kql
DeviceLogonEvents
| where TimeGenerated >= ago(5h)
| where ActionType == "LogonFailed"
| summarize NumberOfFailures = count() by DeviceName, RemoteIP
| where NumberOfFailures >= 50
```

It runs every 4 hours over a 5-hour lookback, so nothing falls between runs.

![KQL rule logic](images/kql-query-specifications.jpg)

## Step 2: Triage the alert

The rule fired and Sentinel created an incident.

![Alert triggered and incident created](images/alert-trigger-and-incident-creation.jpg)

The attacking IPs and the targeted machines came through as mapped entities, so I could see the scope right away.

![Entities involved in the investigation](images/entities-involved-in-investigation.jpg)

## Step 3: Did anyone get in?

This is the question that matters. I checked whether any of the attacking IPs ever had a successful logon (`ActionType == "LogonSuccess"`) on the targets. None did, so the attack failed, but the volume confirmed it was a real attack and not someone mistyping a password.

![Checking whether any attacking IP logged in successfully](images/check-ips-for-successful-logins.jpg)

## Step 4: Contain and scan

Even with no successful logon, I isolated `Linux-Target-1` in Defender for Endpoint as cheap insurance.

![Isolating Linux-Target-1 in Defender for Endpoint](images/linux-target-1-device-isolation.jpg)

Then I ran an antivirus scan on the isolated host, which came back clean.

![Antivirus scan on the isolated host](images/linux-target-1-antivirus-scan.jpg)

## Step 5: Document and close

I wrote my findings into the incident activity log so the next analyst could follow the reasoning.

![Incident activity log with analyst notes](images/incident-activity-log-with-notes.jpg)

Closed as True Positive.

![Closed as True Positive](images/closed-ticket-true-positive.jpg)

## Decisions and why

- **50 failures in the window**: high enough to ignore normal typos and retries, low enough to catch scripted guessing early.
- **Group by `DeviceName` and `RemoteIP`**: ties the attack to a source, which makes "did this IP ever get in?" a one-line follow-up.
- **Check for a successful logon before closing**: skipping that step is how real intrusions get closed as noise.

## Investigation workflow

Group failed logons by remote IP, account and host, then compare any successful logons using the same time window. A failure burst alone indicates attempted access, not compromise. If a success exists, inspect logon type, endpoint timeline, subsequent process activity and any privilege changes. Record all relevant timestamps in UTC.

## Rule validation

Test synthetic failures below and above the configured threshold; check entity mapping, duplicated incidents, known scanners and expected administrative activity. Record the rule version, query time range, incident ID and responder decision. Isolation is appropriate only with authorized scope and a recovery plan.
