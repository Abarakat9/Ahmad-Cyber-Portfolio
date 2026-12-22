# Business Impact Analysis (BIA): Initech Technologies

[Original coursework text](Original.md)

Framework: NIST SP 800-34 (contingency planning)

A Business Impact Analysis for Initech Technologies, a fictional software firm. I identified its essential business functions, set recovery objectives for each one, and ranked them so the company knows what to restore first after a disruption.

## Organizational Mission Statement

Initech Technologies provides innovative software solutions and IT consulting services to help clients optimize business processes, improve customer engagement, and advance their digital transformation. It is also essential to maintain the safety and security of all employees and customers alike.

## Essential Business Functions

| Business function | Description | How it supports the organization |
|---|---|---|
| Software Development | Design, build, and deploy specific software for clients | Primary source of revenue, fulfills the core mission of software solutions |
| Client Support Services | Provide technical support through a ticketing system, phone, and live chat | Client satisfaction and customer retention |
| Cloud Infrastructure | Manage cloud hosting, deployments, and backups | Keeps client systems secure online |
| Internal IT/Network Admin | Maintain systems, employee devices, and network access | Supports employee productivity and a secure work environment |
| Human Resources | Hiring, employee records, and compensation | Ensures compliance and staff retention |

## Recovery Time and Recovery Point Objectives

- **Recovery Time Objective (RTO):** how fast Initech needs to get the system back up (Wilson, 2022).
- **Recovery Point Objective (RPO):** how much data Initech can afford to lose, measured in time.
- **Priority:** level of importance to the operations of the company, plus data sensitivity.

| Business function | RTO | RPO | Priority (high = 1, low = 5) |
|---|---|---|---|
| Software Development | 8 hours | 2 hours | 1 |
| Cloud Infrastructure | 8 hours | 1 hour | 2 |
| Client Support Services | 16 hours | 4 hours | 3 |
| Internal IT/Network Admin | 24 hours | 8 hours | 4 |
| Human Resources | 48 hours | 24 hours | 5 |

Software Development and Cloud Infrastructure carry the tightest targets because they are the revenue-critical, data-sensitive functions. Human Resources sits at the bottom with a 48-hour RTO.

## Risk Illustration

I also mapped three of the functions against revenue, operational, and legal risk.

![Decision tree sorting Initech business functions into low, medium and high revenue, operational and legal risk](images/risk-illustration.png)
*Risk type on the left, risk level in the middle, affected business function on the right*

The same diagram as a table:

| Risk type | Low | Medium | High |
|---|---|---|---|
| Revenue risk | Human Resources | None | Software Development, Cloud Infrastructure |
| Operational risk | None | Cloud Infrastructure | Software Development, Human Resources |
| Legal risk | Software Development | Cloud Infrastructure | Human Resources |

## Resources

- *NIST SP 800-34*. NIST. (2021, April 23). https://www.nist.gov/privacy-framework/nist-sp-800-34
- Wilson, M. (2022). *Establishing RPO and RTO targets for cloud applications*. https://aws.amazon.com/blogs/mt/establishing-rpo-and-rto-targets-for-cloud-applications

## Operational follow-up and evidence

For each critical service, identify dependencies, business owner, outage tolerance, recovery time and recovery point objectives. Test recovery against the documented targets, not simply whether a backup exists. Record actual results and unresolved gaps.
