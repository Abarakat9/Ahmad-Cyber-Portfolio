# Audit Trails and Accountability on Windows Server

**Hands-on lab** (Access Control & Identity Management, Lab 09) | **Tools:** Group Policy, Event Viewer, PowerShell `Get-EventLog`

Accountability is the last A in IAAA: if you can't show who did what and when, access control is just a guess. In this lab I turned on auditing in an Active Directory domain, generated real logon and file access events, and then found them again with Event Viewer and PowerShell.

## Step 1: Turn on auditing

In the Group Policy Management Editor I set **Audit account logon events** and **Audit object access** to log both Success and Failure. Out of the box most of these are "Not Defined," which means the events you'd need in an investigation are never written.

![Audit policy in Group Policy](images/01-audit-policy.jpg)
*Logon and object access auditing set to Success and Failure*

I also added an auditing entry on a sensitive `EmployeeRecords` folder so every access attempt on it gets logged.

## Step 2: Generate some events

I logged in with a wrong password on purpose to create a failed logon.

![Failed logon attempt](images/02-failed-logon-attempt.jpg)
*Deliberate failed logon*

Then I logged in correctly and opened the audited folder, and made a remote (RDP) connection to a second server.

## Step 3: Find them in Event Viewer

Filtering the Security log turned up the failed credential validation (event 4776, Audit Failure) for the bad password.

![Failed credential validation in Event Viewer](images/03-failed-credential-validation-event.jpg)
*Event 4776 Audit Failure for the wrong password*

And the folder access showed up as an object access event (4656, Audit Success), with the account, the time and the object that was touched.

![Object access event in Event Viewer](images/04-object-access-event.jpg)
*Event 4656 for access to the audited folder*

## Step 4: Pull the same evidence with PowerShell

Clicking through Event Viewer doesn't scale, so I queried the log from PowerShell instead:

```powershell
# Five most recent Security events
Get-EventLog -LogName Security -Newest 5

# Only failed credential validations
Get-EventLog -LogName Security -EntryType FailureAudit | Where-Object {$_.EventID -eq 4776}

# Failed audits on a remote server
Get-EventLog -LogName Security -ComputerName <server> -EntryType FailureAudit
```

![Failed logons filtered in PowerShell](images/05-powershell-failed-logons.jpg)
*Failure audits filtered down to event 4776*

Running it against the second server pulled its failed logons (4625), failed validations (4776) and object access attempts (4656) without logging in to it.

![Failed audits pulled from a remote server](images/06-remote-failed-logons.jpg)
*Remote query of TargetWindows02's Security log*

## Step 5: Challenge

I deployed an auditing GPO for a Faculty OU that logs password changes, then created student records, set auditing on them, and confirmed the object access entries from PowerShell.

![Object access audit entries from PowerShell](images/08-object-access-audit-command.jpg)
*Audit entries for the student records folder*

## Takeaway

Logging has to be turned on before the incident, not after. The event IDs I used here (4625, 4776, 4656) are the same ones a SOC analyst searches for in a SIEM when hunting brute force and data access.
