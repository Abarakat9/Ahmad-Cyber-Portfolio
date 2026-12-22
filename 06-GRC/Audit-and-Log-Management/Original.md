# Original coursework: Audit & Log Management Policy

IT 286, June 2026; individual coursework

Ahmad Barakat
IT 286 - Network Security
Carol Tilden
06/23/2026

Audit & Log Management Policy
BKAT Solutions recognizes the large-scale threats through cyber attacks and data breaches. We will be implementing a logging policy in order to ensure all networks and systems are secured in a way where we’re able to detect any potential attack through those vectors. Using multiple device types to collect logs and data from multiple sources into one centralized system, transmitting the logs safely, storing them securely, disposing as necessary and with caution, and analyzing logs for persistent attacks. We are determined to create a safe environment and invest in the necessary skills for our security operations team to handle these attacks through these device types:
* Firewalls - Acts as a filter to allow or restrict data traffic, they’re flexible and allow you to modify blocking rules, and filtering with IP address, protocols, and ports. 
* Wireless acces points - Managing secure authentication for blocking unauthorized devices, and isolating the network to prevent hackers from accessing private data (Wickramasinghe, 2024).
* Intrusion Detection and Prevention Systems - Record information on suspicious behavior and detect attacks, with the IPS stopping malicious activity in its tracks (NIST 800-92).

Log Generation:
All critical systems will generate logs on authentication events, privilege changes, security alerts, and system errors. To keep consistency across devices, time stamps will be synchronized and recorded in Universal Time (UTC). Centralized logs through the Security Information and Event Management (SIEM) platform will be implemented in order to collect logs from numerous device types into a centralized place where security teams will be able to see everything. Including: 
* Timestamps - Ensuring proper timing of the incident as it occurs, using one unified time zone
* Username - the name of the account being accessed
* Source IP address - IP of the account being accessed and the IP accessing it
* Event type - What exactly happened, was it a brute force attack, phishing, suspicious execution, etc.
* Device Host - Device that generated the log entry
* Severity Level - Low, Medium, High, Critical. These ensure the team can triage properly and prioritize high severity first.
This type of log content is in accordance with NIST 800-92 (2006), and in order to have consistent times, these logs will be displayed in UTC as a universal time zone. 
Log Transmission
All logs must be transmitted to the organization’s SIEM solution. Using secure protocols like Syslog over TLS encrypted connections (NIST 800-92). TCP should be used instead of UDP when supported to ensure reliable delivery. This ensures the safety of the organization and allows for credible log sourcing without the hassle of thinking about every log source. In addition, if there happens to be issues with log transmission, an alert will be generated to security personnel. Furthermore, only authorized devices will be permitted to transmit logs to the SIEM. Access control lists will be implemented to disallow unauthorized systems from submitting logs data. 
Log Storage
* Critical security logs will be stored both locally and within the centralized SIEM platform.
* The SIEM will serve as the organization’s main log repository.
* Logs will be encrypted at rest.
* Log integrity must be protected through access controls and monitoring.
* Log rotation will take place automatically based on file size and retention schedules to prevent storage issues (NIST 800-92).
Log Disposal
* Logs need to be deleted once retention requirements have been met.
* Disposal has to work with the organization’s media sanitization policies.
* Any disposal activity must be documented and auditable for future reference.
Log Analysis
The log analysis will be done using the Security Information and Event Management (SIEM) solution to bring log information from multiple sources into one centralized place and analyze security logs from critical systems. Correlation rules will be implemented and alerting will be used to identify suspicious activity, policy violations, and indicators of compromise across multiple device types. This will allow us to control what creates an alert and what type of behavior is suspicious. Security analysts will review critical events and alerts every day and investigate issues with incident response processes. Log analysis is important in identifying threats before they come up, that’s why security analysts will perform proactive monitoring rather than just reactive investigations following an incident. Automated correlation rules will identify patterns that may indicate malicious activity, and these rules will be implemented to ensure timely responses to potential threats. All security employees will be trained on the process before effectively using the SIEM and threat analysis.

Resources
1. Special publication 800-92 guide to computer security log management. (2006). https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-92.pdf 
2. Wickramasinghe, S. (2024, September 12). Access points: A complete introduction | splunk. https://www.splunk.com/en_us/blog/learn/access-points.html
