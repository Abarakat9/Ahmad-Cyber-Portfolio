# Boogeyman 1: Phishing to DNS Exfiltration

Full incident investigation from three artefacts: a phishing email, PowerShell script block logs (`powershell.json`) and a packet capture (`capture.pcapng`). Completed as the capstone investigation for ITEC 426 (Cyber Defense and Countermeasures) on TryHackMe.

**Tools:** lnkparse · jq · Wireshark · tshark · CyberChef · xxd · KeePass
**MITRE ATT&CK:** T1566.001 · T1204.002 · T1059.001 · T1027 · T1036 · T1564.003 · T1071.001 · T1105 · T1132.001 · T1082 · T1083 · T1552.001 · T1555.005 · T1005 · T1041 · T1048.003

## What happened

A finance employee at Quick Logistics LLC opened a fake overdue-invoice email from a typosquatted domain (`bpakcaging.xyz`). The attached zip was password-protected so mail filters couldn't scan it, and inside was a shortcut dressed up with an Excel icon. Opening it ran hidden, Base64-encoded PowerShell that connected the workstation to the attacker's C2 server.

From there the attacker ran recon with Seatbelt, read the victim's Sticky Notes database (which held her KeePass master password), and stole her KeePass database by hex-encoding it and sending it out chunk by chunk as DNS lookups.

## Attack chain

| Stage | What the attacker did | Why it worked |
|---|---|---|
| Lure | Fake invoice email from a typosquatted domain, sent through a third-party mail relay | One swapped letter is easy to miss |
| Delivery | Password-protected `Invoice.zip`, password in the email body | Mail filters can't scan inside an encrypted zip |
| Execution | `.lnk` with an Excel icon runs `powershell -nop -windowstyle hidden -enc` | Looks like a spreadsheet, nothing appears on screen |
| C2 | Beacons to `cdn.bpakcaging.xyz:8080` every 0.8s, runs commands with `iex`, posts output back as decimal | Plain HTTP blends into normal traffic |
| Tooling | Pulled `sb.exe` (Seatbelt) and `sq3.exe` (SQLite3) from a Python SimpleHTTP server | Small legitimate tools instead of custom malware |
| Credential theft | Read `plum.sqlite` (Sticky Notes) for the KeePass master password | One password in a sticky note unlocked everything |
| Exfiltration | Hex-encoded `protected_data.kdbx` and sent it as subdomains with `nslookup` | DNS is rarely blocked and often not watched |

## How I investigated

1. **Email analysis.** Checked the headers and attachment, spotted the typosquat and the mail relay, and extracted the shortcut from the zip.

   ![Phishing email](images/phishing-email.jpg)
   *The phishing email and the password-protected zip*
2. **Shortcut analysis.** Parsed the `.lnk` with `lnkparse` to recover the hidden PowerShell command and the `excel.ico` disguise.

   ![lnkparse](images/lnkparse.jpg)
   *lnkparse output for the malicious shortcut*

   ![Hidden PowerShell](images/hidden-powershell.jpg)
   *The hidden PowerShell command and the excel.ico disguise*
3. **PowerShell logs.** Sorted the script block logs (event 4104) with `jq` to rebuild the attacker's commands, tools, targets and both attacker domains.

   ![jq domains](images/jq-domains.jpg)
   *jq output showing the file hosting and C2 domains*

   ![Sticky Notes access](images/sq3-sticky-notes.jpg)
   *sq3.exe reading the Sticky Notes database*

   ![KeePass target](images/kdbx-target.jpg)
   *The script block targeting the KeePass database*
4. **Network traffic.** Matched that activity in Wireshark: three HTTP requests to the file host, a Python SimpleHTTP server header, and the C2 traffic on port 8080.

   ![HTTP requests](images/http-requests.jpg)
   *Only three HTTP requests to the file hosting domain*

   ![Server header](images/server-header.jpg)
   *Server header revealing Python SimpleHTTP*
5. **Decoding the C2.** Found the POST that carried the Sticky Notes contents and decoded it from decimal in CyberChef.

   ![C2 POST](images/c2-post.jpg)
   *The C2 POST carrying the Sticky Notes data*
6. **Rebuilding the stolen file.** Pulled the hex chunks out of the DNS queries with `tshark`, rebuilt the `.kdbx` with `xxd`, and opened it to confirm what was taken.

   ![tshark DNS](images/tshark-dns.jpg)
   *Extracting the DNS exfiltration queries with tshark*

   ![KeePass open](images/keepass-open.jpg)
   *Opening the rebuilt KeePass database*

```bash
# Sort PowerShell logs and pull every script block mentioning the attacker domain
jq -s -c 'sort_by(.Timestamp) | .[] | select(.ScriptBlockText | strings | test("bpakcaging"; "i"))' powershell.json

# Rebuild the exfiltrated KeePass file from DNS queries to the attacker's IP
tshark -r capture.pcapng -n -Y 'dns.qry.type == 1 and ip.dst == 167.71.211.113' \
  -T fields -e dns.qry.name | cut -f1 -d '.' | tr -d '\n' > output.txt
xxd -r -p output.txt > protected.kdbx
```

## Containment and response

- **Contain:** isolate the workstation with EDR so the C2 loop stops.
- **Block IOCs:** block the domain and both attacker IPs at DNS, proxy and firewall, and pull the phishing email from every mailbox.
- **Reset what was stolen:** reissue the company card, change the KeePass master password and every credential in it, and reset the user's account password.
- **Clean up and hunt:** remove the dropped tools, check for persistence, and search other hosts and DNS logs for the same indicators.
- **Prevent it next time:** block `.lnk` files inside zip attachments, alert on encoded PowerShell, flag long or high-volume DNS queries, and train staff not to keep passwords in Sticky Notes.

## IOCs

| Type | Value |
|---|---|
| Phishing domain | `bpakcaging.xyz` |
| File hosting | `files.bpakcaging.xyz` (167.71.211.113) |
| C2 | `cdn.bpakcaging.xyz:8080` (159.89.205.40) |
| Payload | `Invoice.zip` > `Invoice_20230103.lnk` |
| Tools dropped | `sb.exe` (Seatbelt), `sq3.exe` (SQLite3) |
| Exfil method | `nslookup` over DNS, hex-encoded subdomains |

## Completed

![Completed](images/thm-path-completed.jpg)

## Takeaways

- One shortcut file was enough. No macro and no exploit, just a `.lnk` launching hidden PowerShell.
- PowerShell script block logging made this investigation possible. Without event 4104, most of it would have been guesswork.
- DNS deserves real monitoring. An entire password database left the network through `nslookup`.

> Room answers, the recovered master password and the stolen card details are left out on purpose.
