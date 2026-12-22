# Threat Analysis Tools (CTI)

TryHackMe | Cyber Defense and Security Operations path | Tools: VirusTotal, MalwareBazaar, Hybrid Analysis, Joe Sandbox, AbuseIPDB, BGP.Tools, ipinfo.io, Punycoder

Enriching hashes, domains and IPs with threat intel so an L1 can make a call in minutes. I hashed and looked up files, read sandbox reports, checked domains and IPs, and finished with a challenge on a set of flagged artifacts.

**On this page:** [Hands-on work](#hands-on-work) · [Quick reference](#quick-reference) · [Intro to Cyber Threat Intel](#intro-to-cyber-threat-intel) · [File and Hash Threat Intel](#file-and-hash-threat-intel) · [IP and Domain Threat Intel](#ip-and-domain-threat-intel) · [My workflow](#my-workflow) · [Invite Only challenge](#invite-only-challenge) · [Takeaway](#takeaway)

**Rooms covered:** Intro to Cyber Threat Intel, File and Hash Threat Intel, IP and Domain Threat Intel, Invite Only

## Hands-on work

- Hashed files on Windows and Linux and checked them in VirusTotal and MalwareBazaar.
- Read sandbox reports for process trees, dropped files and ATT&CK mappings.
- Checked domain age, DNS records and lookalike IDN domains.
- Checked IP reputation, ASN owner and VPN or proxy use before deciding on an alert.

## Quick reference

### Key terms

- **CTI (Cyber Threat Intelligence):** intel that tells me who is behind an alert, what they've done before, and what I should do about it right now.
- **Data vs information vs intelligence:** data is the raw thing (an IP address). Information adds facts (who owns it). Intelligence adds the "so what" (it's a known C2, so block it).
- **Enrichment:** adding context to an artifact until I can make a call on it. Honestly, this is most of the L1 job.
- **IOC / IOA / TTP:** an IOC is evidence of a breach (a C2 IP in the logs). An IOA is an attack happening right now (PowerShell starting an unknown service). A TTP is how the attacker operates, usually written as MITRE ATT&CK IDs.
- **Feed vs platform:** a feed is a stream of indicators (CSV, JSON, STIX). A platform like MISP or OpenCTI is where they get stored, linked together, and shared with rules.
- **TLP (Traffic Light Protocol):** CLEAR, GREEN, AMBER and RED labels for how far intel can be shared. The label travels with the indicator, and if two sources disagree the stricter one wins.
- **Sandbox:** an isolated machine where I run a file and watch what it does.

### Abbreviations

| Short | Meaning |
|---|---|
| CTI | Cyber Threat Intelligence |
| TLP | Traffic Light Protocol |
| STIX | Structured Threat Information Expression |
| TAXII | Trusted Automated Exchange of Intelligence Information |
| MISP | Malware Information Sharing Platform |
| CVE | Common Vulnerabilities and Exposures |
| CVSS | Common Vulnerability Scoring System |
| NVD | National Vulnerability Database |
| ASN | Autonomous System Number |
| CDN | Content Delivery Network |
| RDAP | Registration Data Access Protocol |
| IDN | Internationalized Domain Name |
| SPF / DKIM | Email authentication records |

### Commands to know

| Command | What it does |
|---|---|
| `certutil -hashfile <file> SHA256` | Windows cmd. `-hashfile` tells certutil to hash the file, and the last word picks the algorithm. |
| `Get-FileHash -Algorithm SHA256 <file>` | Same thing in PowerShell. |
| `sha256sum <file>` | Linux version. Shortest of the three. |
| `sha256:<hash>` | MalwareBazaar search syntax for a hash. |

### Where I look things up

| Artifact | Tools |
|---|---|
| **Files** | VirusTotal, MalwareBazaar, Hybrid Analysis, Joe Sandbox |
| **Domains** | nslookup.io for DNS records, WHOIS/RDAP for how old it is, Punycoder to decode lookalike `xn--` domains |
| **IPs** | AbuseIPDB for reputation, VirusTotal comments, BGP.Tools for who owns the ASN, ipinfo.io or iplocation.net for location, IP2Proxy and Spur for VPN, proxy and Tor |

## Intro to Cyber Threat Intel

### Why it matters

- Picture opening your queue and seeing 200 alerts. CTI is what helps me pick which ones to chase first, and it only helps if I get my answers in minutes.
- **Indicator types:** IPs, domains, URLs, file hashes, email addresses, and local stuff like registry run keys. Each one has its own first lookup, so the real skill is recognizing what I'm holding.
- **Four sources:** internal telemetry (SIEM, EDR, the phishing mailbox), commercial feeds, OSINT like AbuseIPDB and URLhaus, and communities or ISACs. How much I trust the intel depends on where it came from.

**Four classes of intel.** As an L1 I'll mostly deal with technical and write down the tactical.

| Class | What it covers |
|---|---|
| Strategic | Big picture risk |
| Tactical | TTPs |
| Operational | Campaign details and intent |
| Technical | IPs, hashes |

### The CTI lifecycle

Six phases:

1. **Direction:** decide what I'm protecting and write the questions the intel has to answer.
2. **Collection:** gather raw intel from feeds, platforms and reports.
3. **Processing:** clean it up. Normalize formats, remove duplicates, connect sources, and tag everything with source, date and TLP.
4. **Analysis:** decide how much to trust it. Two sources plus a local sighting means block now. One source and no sightings means alert only.
5. **Dissemination:** hand each team what they can actually use. Firewall team gets a CSV, endpoint gets rules, management gets a short summary.
6. **Feedback:** check what worked, like false positives and dwell time, and use it for the next round.

### Standards and frameworks

- **MITRE ATT&CK:** put the technique ID in the ticket so L2 and IR know exactly what I saw.
- **MITRE D3FEND:** the defender's side. Find the ATT&CK technique, then look up a matching control to list under next actions.
- **Cyber Kill Chain:** Reconnaissance, Weaponization, Delivery, Exploitation, Installation, Command and Control, Actions on Objectives.
- **CVE, CVSS, NVD:** the ID, the 0 to 10 severity score, and the database that ties them together.
- **STIX and TAXII:** STIX is the JSON format for describing intel, and TAXII is the secure API that moves it. Not everything should be shared, since privacy laws and NDAs can get in the way.

## File and Hash Threat Intel

### Start with the path and the name

- **Suspicious paths:** `C:\Users\Public`, `C:\Windows\Temp` and `C:\ProgramData`. Regular users can usually write to them and nobody watches them closely, so attackers love them.
- **Name tricks:** double extensions (`invoice.pdf.exe`), lookalikes of system files (`scvhost.exe`), random-looking names, and boring names meant to blend in (`backup-2300.exe`).

### Hash it, then look it up

- **Good habits:** keep hashes lowercase, hash the ZIP and what's inside it, and write down where and when I found the file. Change one byte and the whole hash changes.
- **What I check in VirusTotal:** detection score and labels, when it was first submitted, signatures, properties, relations and behavior.
- **MalwareBazaar:** shows the malware family, YARA rules, and campaign or actor tags (like #TA551). I can also download the sample to run in a sandbox.

**Red flags:**

- Five or more solid vendors flagging it
- Labels that disagree
- A missing or weird certificate
- A 3 AM compile time
- Entropy above 7.5 in a non-media file
- Bad IPs or random-looking domains in relations
- Registry edits or process injection

**Don't get fooled by:**

- Low detection on brand new malware (check again after 24 hours)
- Stolen but valid certificates
- Packers like UPX that raise entropy on legit files

### Sandbox analysis

- **Why I use one:** to confirm the file really runs, grab runtime IOCs (domains, dropped files, mutexes), and map what it does to ATT&CK.
- **Tools:** Hybrid Analysis is great for the process tree and ATT&CK heatmap. Joe Sandbox goes deeper into system calls and memory.
- **Limits:** malware can spot a sandbox and play dead, runs usually stop after 2 to 5 minutes, encrypted traffic is a blind spot, and fileless or living off the land attacks might not show up at all.
- **How the lab worked:** it used a tool called TryDetectThis with offline case files, so I could practice the full flow (path, hash, VirusTotal, MalwareBazaar, sandbox) without touching live samples.

## IP and Domain Threat Intel

### Domains

- **A / AAAA records:** point the domain to IPv4 and IPv6 addresses. Handy for spotting a CDN.
- **TXT records:** show mail security (SPF, DKIM) and which services the domain uses.
- **WHOIS / RDAP:** who registered it and when. A brand new domain on a critical alert is a big red flag.
- **Tricks to watch for:** CDN abuse (hiding behind Cloudflare, Akamai or Fastly), typosquatting (tryhakme), and IDN homograph attacks that swap in lookalike letters. Those show up as `xn--` in Punycode.

### IPs

- **Reputation:** AbuseIPDB for scans and brute force, VirusTotal for reputation and community comments.
- **ASN type:** residential ASNs can mean a VPN or a hacked home device. Server hosting is usually the riskiest and often distributes malware. Cloud and CDN ranges are used by everyone, so they take a closer look.
- **GeoIP:** a US employee logging in from the Netherlands is worth a look. So is a small European company sending traffic to a random far away country.

### VPN detection

- IP2Proxy and Spur label VPNs, proxies and Tor exit nodes.
- A match can explain a weird location. If it's a VPN that user or company normally uses, I can close the alert as a false positive. An unknown VPN isn't proof it's safe, since attackers use them too.
- If there's no match, the weird location is still unexplained, so I leave the alert open.

### My workflow

1. **Domain first:** does it look legit, what's the reputation, how old is it, then resolve it to an IP.
2. **Then the IP:** is it a CDN range, what's the reputation, where is it, is it a VPN, and what kind of ASN owns it.
3. **Compare** each answer to what the alert says should be normal.

## Invite Only challenge

I used everything from this module on a set of flagged artifacts and turned my findings into usable threat intel.

## Completed

![TryHackMe checklist showing Intro to Cyber Threat Intel, File and Hash Threat Intel, IP and Domain Threat Intel and Invite Only completed](images/14-completion-1.jpg)

*All four rooms finished, including the Invite Only challenge.*

## Takeaway

Always cross-check sources. Any single lookup can mislead you.

**What surprised me:**

- Brand new malware can have almost no detections on day one, so a clean VirusTotal score doesn't mean safe.
- A valid digital certificate proves very little. They get stolen and abused.
- Sandboxes only run for a couple of minutes, so slow malware can walk right past them.
- One swapped letter makes a lookalike domain, and an IDN one can look identical on screen.
- A known VPN can close an alert, but the same odd login with no VPN match stays open.

## Analyst review

Check when an indicator was last seen and whether it is shared infrastructure.

### From my study notes

- Feed vs platform: a feed is a stream of indicators (CSV, JSON, STIX). A platform like MISP or OpenCTI is where they get stored, linked together, and shared with rules.

### Investigation notes

Before recommending an IP block I’d check the observation date and whether the address hosts unrelated services. A recently observed URL tied to the case may give a more precise control. I’d also record when the block should be reviewed.
