# Phishing Unfolding | Splunk investigation

**TryHackMe SOC Simulator · Blue Team · Incident triage**

I worked a queue of alerts during a simulated phishing incident. The hard part was deciding which events belonged together. I identified suspicious PowerShell execution, reverse shell connections and DNS requests, classified the alerts and wrote case reports.

## What the evidence supports

| Question | Evidence to compare | Limit |
|---|---|---|
| Did the message reach a user? | Delivery time, recipient, attachment name and link destination | Delivery alone does not show that a user opened a file |
| Did anything run? | Host, user, parent process, command line and child process | A file creation event does not establish execution |
| Did the process contact another system? | DNS name, resolution result, destination and process identity | A lookup alone does not establish a successful connection |
| How far did it spread? | Same file hash, URL or process sequence on other endpoints | Shared filenames and shared infrastructure can point to unrelated activity |

I would start a handoff with the earliest confirmed execution. A message timestamp gives me a search window. The process tree tells me whether I have evidence that something ran. For example, a PowerShell process launched by an approved management agent needs a different explanation from one launched by a user opening a downloaded file.

## Reconstructed searches

These examples illustrate how I would revisit the case in Splunk. I did not retain my original search history. The available report does not identify a specific payload filename, host or domain. These searches assume Windows Sysmon event fields and have not been run against the original simulator. Set the time picker around the alert and replace the example index, host and GUID with values from the environment.

### 1. Check telemetry before searching for a file

```spl
index=lab
| eval event_id=coalesce(EventCode,EventID)
| stats count earliest(_time) AS first_seen latest(_time) AS last_seen by sourcetype event_id
| convert ctime(first_seen) ctime(last_seen)
```

Check the sources before interpreting an empty result. File creation, process creation, DNS and network telemetry can have different coverage.

### 2. Identify candidate downloads and the processes that wrote them

```spl
index=lab sourcetype="*Sysmon*" host="LAB-PC" (EventCode=11 OR EventID=11)
| where match(lower(TargetFilename),"[.](lnk|zip|iso|js|vbs|ps1|exe|dll|docm|xlsm|hta)$")
| table _time host User Image ProcessGuid TargetFilename
| sort 0 _time
```

Keep the complete path and the image that wrote the file. A browser might write an archive while another process extracts the script. Remove the extension filter to check for renamed files and temporary downloads.

### 3. Look for execution and parent-child relationships

```spl
index=lab sourcetype="*Sysmon*" host="LAB-PC" (EventCode=1 OR EventID=1)
(Image="*powershell.exe" OR Image="*pwsh.exe" OR Image="*wscript.exe" OR Image="*cscript.exe" OR Image="*mshta.exe")
| table _time host User ParentImage ParentProcessGuid Image ProcessGuid CommandLine Hashes
| sort 0 _time
```

Compare the command line with the path found above. The file writer and interpreter may have different GUIDs. A process hash belongs to the executable, which may be the interpreter itself. Obtain the script hash separately before using it to scope other hosts.

### 4. Put process, file, DNS and connection events on one timeline

```spl
index=lab sourcetype="*Sysmon*" host="LAB-PC"
(ProcessGuid="REPLACE_WITH_GUID" OR ParentProcessGuid="REPLACE_WITH_GUID")
| eval event_id=coalesce(EventCode,EventID)
| where in(event_id,1,3,11,22)
| table _time host event_id ProcessGuid ParentProcessGuid Image TargetFilename QueryName QueryResults DestinationIp DestinationPort
| sort 0 _time
```

Follow each relevant child GUID in a separate search. Compare resolved addresses with connection records and inspect the process context before classifying a shell. A legitimate updater can also write files, resolve names and connect externally.

## Recommended response

For a confirmed compromise, preserve the message and endpoint evidence, escalate to incident response, isolate the affected machine under the response playbook and look for other recipients. Review active sessions if credential exposure is plausible. Document what was contained, who approved it and which hosts still need investigation. These are response recommendations, separate from the simulator actions I recorded.

## Simulator-wide results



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



The figures above cover multiple scenarios. They cannot establish this single case’s alert count or resolution time.

[Sysmon event definitions](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) · [Splunk stats reference](https://help.splunk.com/en/splunk-enterprise/spl-search-reference/9.1/search-commands/stats)
