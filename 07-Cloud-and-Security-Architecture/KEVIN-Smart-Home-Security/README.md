# K.E.V.I.N.: Smart Home Security Architecture

[Security architecture policy and original capstone PDF](../../06-GRC/Smart-Home-Security/)

Team capstone project | My role: Security Architect | Frameworks: NIST SP 800-207, NIST IR 8259, OWASP IoT Top 10

K.E.V.I.N. (Key Environmental Virtual Intelligence Network) is a smart home dashboard that brings IoT devices, cameras, sensors, and climate controls into one interface. I was the Security Architect on a three-person team, responsible for the security design and compliance documentation. This page has the full security compliance policy and my full research paper on AI and Zero Trust.

**On this page:** [The App](#the-app) | [Security Compliance Policy](#security-compliance-policy) | [AI and Zero Trust Paper](#ai-and-zero-trust-security-architecture) | [Decisions](#thought-process-and-decisions) | [Related](#related)

## The App

The home page shows every device in the house at a glance: weather, thermostat, smart plugs, blinds, cameras, and door and window sensors.

![K.E.V.I.N. home dashboard with weather, thermostat, camera and door sensor widgets](images/kevin-home.jpg)
*Home dashboard*

The network page lists every connected device with its status, address, and type.

![Network page listing eight connected smart home devices](images/network.jpg)
*Network view. The addresses are demo data, and the external IP is from a range reserved for documentation*

The power usage page tracks energy by day and by device.

![Power usage page with weekly totals and a per-device breakdown](images/power-usage.jpg)
*Power usage*

The settings page handles the account, preferences, and which alerts the homeowner gets.

![Settings page with account, preference and notification options](images/settings.jpg)
*Settings*

The about page lists what the app was built with: HTML5, CSS3, and JavaScript in front, a FastAPI backend on Uvicorn, SQLite for device state, and AWS EC2 for hosting.

![About page describing K.E.V.I.N. and the technology behind it](images/about.jpg)
*About*

## Security Compliance Policy

### Introduction

The Smart Home Management Application integrates multiple Internet of Things (IoT) devices, including cameras, HVAC systems, lighting, and smart appliances, into a unified dashboard. Because these devices operate in a residential setting and can handle sensitive data such as video streams and device usage patterns, cybersecurity protections are required to maintain confidentiality, integrity, and availability.

This policy outlines the security controls, compliance considerations, and policies for the system.

### Security Objectives

- **Confidentiality:** device data and sensitive video and audio must be inaccessible to unauthorized entities.
- **Integrity:** cryptographic hashing and digital signatures must be used to protect commands sent to a device, like opening a door. Actions must originate from a verified user.
- **Availability:** critical systems such as cameras and security alerts must stay continuously accessible for 24/7 protection, and remain functional during network outages.

### Security Architecture

The application follows the **Defense-in-Depth** and **Zero Trust** models. Key components:

- **User Authentication Layer:** identity verification using hashed credentials and multi-factor authentication (MFA).
- **Secure API Gateway:** all front-end requests must pass through a hardened gateway to help protect against Denial of Service (DoS) attacks.
- **Encrypted Device Communication:** data packets move over secure protocols to prevent eavesdropping.
- **Access Control System:** a centralized engine that evaluates user permissions before executing device commands.

### Identity and Access Management (IAM)

**Multi-Factor Authentication (MFA):** required for all administrative actions and first-time logins.

**Role-Based Access Control (RBAC):**

| Role | Permissions |
|---|---|
| Owner | Full access to all devices |
| Family member | Limited control of devices |
| Guest | Temporary device access with limited control |

**Session hardening:** application sessions must expire after 30 minutes of inactivity, so someone with physical access to an unattended device can't use an open session.

### Data Protection and Encryption

- **Encryption at rest:** stored sensitive data (credentials, logs) must be encrypted using AES-256. Passwords are hashed first, as described in the User Authentication Layer.
- **Encryption in transit:** all network traffic must use TLS 1.3, except live video, which has its own protocol.
- **Media security:** live video feeds use SRTP (Secure Real-time Transport Protocol) to protect the privacy of camera data in transit.

Protected data includes:

- Camera footage
- User credentials
- Device configuration
- Automation schedules

### IoT Device Security

- **Zero Trust onboarding:** devices must be authenticated with a unique device secret. Default passwords must be changed during the initial setup.
- **Firmware verification:** the system will reject any package without a valid cryptographic signature.
- **Network segmentation:** users are encouraged to put devices on a separate VLAN to help prevent lateral movement to personal computers.

### Logging, Auditing, and Monitoring

- **Immutable audit logs:** the system will record every state change, like an opened door or an enabled camera, with a timestamp.
- **Real-time alerting:** users must receive push notifications for high-risk events, such as 3 consecutive failed login attempts or a new device registration.

![Notifications page with security, climate and device alerts](images/notifications.jpg)
*The notifications page, where security events like an open back door or detected motion show up first*

### Regulatory and Industry Compliance

The application aligns with the following frameworks:

- **NIST IR 8259:** Foundational Cybersecurity Activities for IoT Device Manufacturers.
- **OWASP IoT Top 10:** addresses common vulnerabilities like insufficient privacy protection or insecure web interfaces.

### Incident Response and Recovery

- **Automated containment:** if a device shows suspicious behavior, like unauthorized data going out, the API gateway will automatically revoke its tokens.
- **Disaster recovery:** configuration backups must be maintained to allow immediate system restoration after a hardware failure or a security breach.

### Risk Assessment and Future Growth

- **Vulnerability management:** the app will regularly check connected device IDs against CVE (Common Vulnerabilities and Exposures) databases to warn users of unpatched hardware.
- **AI integration:** future versions will implement behavioral baselining to detect uncommon behavior in device usage.

### Policy Citations

1. Findley, S. (2025, December 29). *Security & compliance in home care software: Ensuring client confidentiality & data integrity*. AxisCare. https://axiscare.com/blog/security-and-compliance-in-home-care-software/
2. Koch, E. M. (2025, March 10). *What are guidelines for home security?* Oatridge Security Group, Inc. https://oatridgesecurity.com/what-are-guidelines-for-home-security/
3. *NISTIR 8259 series*. NIST. (2021, November 16). https://www.nist.gov/itl/applied-cybersecurity/nist-cybersecurity-iot-program/nistir-8259-series

## AI and Zero Trust Security Architecture

This is my companion research paper. It makes the case for pairing Zero Trust with AI in a modern enterprise.

### Why perimeter security isn't enough

It is hard to find a large enterprise today without strict security rules or traditional perimeter security. But perimeter security on its own is extremely outdated and fails heavily against ransomware, hybrid cloud, and remote work. Around 65 to 70% of organizations are expected to adopt Zero Trust by 2026 (ZeroThreat, 2025). Between digitalization, AI, and the excessive number of exploits hackers are finding, Zero Trust is the answer to the issues in these landscapes. "Never trust, always verify" challenges the old idea that if you're just inside the network, you're safe. The future isn't either Zero Trust or AI, it's both of them combined.

### What Zero Trust is built on

Zero Trust isn't really one thing. It's built on a handful of core ideas that all work together:

- Never trust, always verify
- Least privilege access
- Continuous authentication
- Assume breach
- Microsegmentation

The NIST Zero Trust Architecture (SP 800-207) is the go-to framework that lays this out officially (Rose et al., 2020).

The reason traditional security keeps failing is simple. Once a hacker slips through the firewall, they can basically move sideways across a flat network and take whatever high-value stuff they want. Zero Trust makes that much harder, because every single interaction has to prove itself.

AI is what makes this realistic at scale. It supports identity verification by learning how users actually behave, spots anomalies in real time, helps predict threats before they hit, and automatically enforces policy. In practice, that means continuous authentication, dynamic access control, and least privilege being enforced at machine speed.

### Two AI approaches

Two AI approaches are running the show in modern Zero Trust systems: machine learning-based behavioral analytics and predictive threat modeling.

- **Behavioral analytics** constantly watches what users and devices are doing. If someone who has never touched payroll data suddenly starts pulling files from it, the system can catch it right away (Waghela, 2023).
- **Predictive modeling** takes historical attack data and uses it to estimate what's likely coming next.

Both help solve one of the biggest headaches in enterprise security: sifting signal from noise in absolutely massive log files. Generative AI can now do that in near real time (Zscaler, 2024). According to Zscaler, 62% of organizations plan to integrate AI into their defenses within the next two years.

### Benefits and downsides

The benefits are obvious: it's fast, it scales, it works 24/7, and it cuts down on admin work. But there are real downsides too:

- False positives
- Training data bias
- Black-box decisions nobody can explain
- Adversarial attacks aimed at the AI itself

That's why governance frameworks like the NIST AI Risk Management Framework and the EU AI Act matter. They help keep these systems accountable.

### Real-world example: IBM QRadar Advisor with Watson

IBM Security's QRadar Advisor with Watson is a solid example of AI supporting Zero Trust. It plugs Watson's AI into IBM's SIEM, which lets it crunch huge amounts of security data and give analysts useful context and recommended next steps. By pulling together threat intel with internal logs, QRadar supports the continuous monitoring and faster triage that Zero Trust needs. The payoff it aims for is better detection accuracy and faster incident response.

It's not without its challenges, though:

- Integration with existing tools can get messy.
- The models need constant tuning to keep false positives down.
- Analysts need training to actually use the AI output well.
- There are real privacy concerns about what the AI is consuming.

The point is that AI isn't replacing security teams, it's making them stronger.

### Two upgrades worth pushing for

1. **Adaptive authentication with deep learning.** This uses behavioral biometrics, like typing patterns and mouse movement, to keep verifying identity the whole time someone is logged in.
2. **Explainable AI for access decisions.** Analysts and auditors can actually see why the system granted or denied access, which also lines up with the EU AI Act's transparency rules.

Zero Trust gives you the structure, AI makes it adaptive, and together they turn cybersecurity from something reactive into something genuinely proactive.

### Paper References

1. Rose, S., Borchert, O., Mitchell, S., & Connelly, S. (2020). *Zero trust architecture* (NIST Special Publication 800-207). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-207
2. Waghela, V. (2023, September 12). *AI enhanced zero trust cybersecurity!* Medium. https://medium.com/@datasciencemeetscybersecurity/ai-enhanced-zero-trust-cybersecurity-a4bb3954d0b4
3. ZeroThreat. (2025). *Zero trust statistics*. https://zerothreat.ai/blog/zero-trust-statistics
4. Zscaler. (2024, April 15). *The future of cybersecurity is zero trust + AI*. Forbes. https://www.forbes.com/sites/zscaler/2024/04/15/the-future-of-cybersecurity-is-zero-trust--ai/

## Thought Process and Decisions

- **Why Defense-in-Depth and Zero Trust for a home app:** IoT devices are often the weakest link, with hardcoded credentials, unsigned firmware, and flat networks. Treating every device and request as untrusted, rather than trusting anything "inside the house," is what contains a single compromised gadget.
- **Why NIST IR 8259 and the OWASP IoT Top 10:** these are IoT-focused, not generic enterprise standards. They speak directly to the device, update, privacy, and interface weaknesses that sink smart home products.
- **Why SRTP for video and AES-256/TLS 1.3 for everything else:** camera feeds are the most privacy-sensitive data in the system and need transport security built for real-time media. The rest follows current encryption baselines.
- **Why RBAC with three tiers:** a household isn't one user. Owners, family, and guests need different privilege levels, and spelling that out is what makes least privilege real.

## Related

[AWS ALB and WAF Deployment](../AWS-ALB-WAF-Edge-Defense/): the hands-on AWS side of this design. An Application Load Balancer sits behind AWS WAF, with managed rule groups for SQL injection, XSS, bad inputs, and malicious IP filtering.
