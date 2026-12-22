# Audit Trails and Accountability on Windows Server

**Blue Team · Identity and access management**

I tested whether Windows recorded enough evidence to trace a failed sign-in or an object access request to a specific identity. Event 4625 records a failed logon. A 4656 request alone does not establish that a file was read.

Tools: Group Policy, Event Viewer, PowerShell `Get-EventLog`

Accountability is the last A in IAAA: if you can't show who did what and when, access control is just a guess. In this lab I turned on auditing in an Active Directory domain, generated real logon and file access events, and then found them again with Event Viewer and PowerShell.

**On this page:** [Turn on auditing](#step-1-turn-on-auditing) | [Generate events](#step-2-generate-some-events) | [Event Viewer](#step-3-find-them-in-event-viewer) | [Failures only](#step-4-narrow-it-to-failures) | [PowerShell](#step-5-pull-the-same-evidence-with-powershell) | [Password changes and student records](#step-6-audit-password-changes-and-student-records) | [Takeaway](#takeaway)

The setup was two lab servers: `TargetWindows01`, where I managed Group Policy, and `TargetWindows02`, where most of the events happened.

## Step 1: Turn on auditing

### The policy

In the Group Policy Management Editor I set **Audit account logon events** and **Audit object access** to log both Success and Failure. Everything else was "Not Defined," which means the policy doesn't set it and you're left with whatever Windows logs by default. That's not something to find out in the middle of an investigation.

![Audit policy in Group Policy](images/01-audit-policy.jpg)
*Account logon and object access auditing set to Success and Failure*

### The folder

Object access auditing also needs to be told which objects to watch. I added an auditing entry on a sensitive `EmployeeRecords` folder:

| Setting | Value |
|---|---|
| Principal | Everyone |
| Type | All (success and failure) |
| Applies to | This folder, subfolders and files |
| Permissions watched | Read & execute, List folder contents, Read |

![Auditing entry on the EmployeeRecords folder](images/09-folder-auditing-entry.jpg)
*Auditing entry for the EmployeeRecords folder*

## Step 2: Generate some events

I logged in with a wrong password on purpose to create a failed logon.

![Failed logon attempt](images/02-failed-logon-attempt.jpg)
*Deliberate failed logon*

Then I logged in correctly and opened the audited folder.

## Step 3: Find them in Event Viewer

I filtered the Security log by event ID.

**The good logon.** Event 4776 is credential validation, where Windows checks a username and password. The correct password shows up as an Audit Success at 7:09:49 PM.

![Successful credential validation in Event Viewer](images/10-successful-credential-validation-event.jpg)
*Event 4776, Audit Success*

**The bad password.** Same event ID, but Audit Failure, 21 seconds earlier at 7:09:28 PM. The keyword is what tells them apart, not the event ID.

![Failed credential validation in Event Viewer](images/03-failed-credential-validation-event.jpg)
*Event 4776, Audit Failure for the wrong password*

**Object access.** Event 4656 means a handle to an object was requested. Filtering on it brought up a mix of successes and failures from the same second.

![Object access event in Event Viewer](images/04-object-access-event.jpg)
*Event 4656, Audit Success*

The Task Category on this one says Registry, so it's a registry key being accessed and not a file. Object access covers more than folders, so you have to check the category and object name before calling it file access.

## Step 4: Narrow it to failures

Next I changed the policy so account logon events and object access only log **Failure**. That cuts down the noise if what you care about is people being denied.

![Audit policy set to Failure only](images/11-failure-only-audit-policy.jpg)
*The same two policies, now set to Failure only*

Then I connected from `TargetWindows01` to `TargetWindows02` over Remote Desktop (RDP). The connection went through at about 7:30 PM.

## Step 5: Pull the same evidence with PowerShell

Clicking through Event Viewer doesn't scale, so I queried the log from PowerShell instead.

**The five most recent Security events:**

```powershell
Get-EventLog -LogName Security -Newest 5
```

![Five newest Security events in PowerShell](images/12-powershell-newest-events.jpg)
*My first two tries failed because I typed only -Newest. It's a parameter, so it needs the cmdlet in front of it*

All five were event 4634, an account being logged off.

**Only failed credential validations:**

```powershell
# Every credential validation, good and bad
Get-EventLog -LogName Security | Where-Object {$_.EventID -eq 4776}

# Only the failures
Get-EventLog -LogName Security -EntryType FailureAudit | Where-Object {$_.EventID -eq 4776}
```

Adding `-EntryType FailureAudit` took it from 11 results down to 3. One was my wrong password at 19:09. The other two were at 19:29, right before my RDP session connected.

![Failed logons filtered in PowerShell](images/05-powershell-failed-logons.jpg)
*Failure audits filtered down to event 4776*

**Failed audits on a remote server:**

```powershell
Get-EventLog -LogName Security -ComputerName <server> -EntryType FailureAudit
```

I ran this from `TargetWindows01` against `TargetWindows02`, so I got its log without opening a session on it. My first attempt used `-List` together with `-EntryType` and errored out, because those two don't work together. `-LogName Security` fixed it.

![Failed audits pulled from a remote server](images/06-remote-failed-logons.jpg)
*Remote query of TargetWindows02's Security log*

| Event ID | What it means |
|---|---|
| 4625 | An account failed to log on |
| 4776 | The computer attempted to validate credentials |
| 4656 | A handle to an object was requested (object access) |
| 5061 | Cryptographic operation |

## Step 6: Audit password changes and student records

### Password changes

I created a new Group Policy Object for faculty accounts. Password changes fall under **Audit account management**, so I set that to Success and Failure.

![Audit account management policy](images/13-password-change-audit-policy.jpg)
*Account management auditing, which covers password changes*

Applying it to the Faculty OU is where I got stuck. I tried adding "Faculty" under Security Filtering and got an error that the object couldn't be found.

![Group Policy error when adding the Faculty OU](images/14-faculty-gpo-security-filtering-error.jpg)
*Security Filtering can't find "Faculty"*

The reason is that Faculty is an organizational unit (OU), and Security Filtering only takes users, groups and computers. The way to apply a GPO to an OU is to link it: right-click the OU and choose "Link an Existing GPO."

### Student records

I created a `Student Records` folder to audit and queried the failure events again from PowerShell.

![Failure audit query with the Student Records folder on the desktop](images/08-object-access-audit-command.jpg)
*The Student Records folder and the failure audits from TargetWindows02*

The 4656 object access entries are there, but they're the earlier ones, from 19:14 and 19:44. The folder was on `TargetWindows01` and my query was still pointed at `TargetWindows02`. Security events are written on the machine where they happen, so to see access to that folder I'd have to query `TargetWindows01`.

## Takeaway

Logging has to be turned on before the incident, not after, and you have to look on the right machine. The event IDs I used here (4625, 4776, 4656) are the same ones a SOC analyst searches for in a SIEM when hunting brute force and data access.
