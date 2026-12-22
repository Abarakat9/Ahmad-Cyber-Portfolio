# Remote access policy | AGEN AI Agency

**Academic revision · ITEC 301 · Ahmad Barakat**  
[Original assignment](Original.md)

AGEN is a fictional AI services provider. This proposed policy covers staff and contractors who work outside a managed office, including those using personal equipment. IT owns the baseline. Managers approve the business need and the data owner authorizes access to restricted client information.

## Access decisions

| Situation | Allowed access | Required evidence |
|---|---|---|
| Managed laptop | Approved applications through the managed gateway | Inventory ID, encryption, current patches, endpoint protection and MFA |
| Personal device | Approved browser-only services in a managed session | Enrollment, screen lock and blocked local download |
| Privileged maintenance | Temporary admin session from managed equipment | Separate admin identity, ticket, approver, scope and expiry |
| Lost, unsupported or noncompliant device | Recovery and remediation only | Security clearance and a new device health check before return |

## Starting and ending access

The manager records a sponsor, purpose, applications, work location and end date. The user signs the remote work agreement at onboarding and renewal. IT assigns the minimum role, verifies MFA enrollment and tests both an allowed action and a denied one. Review access quarterly and immediately after a job change. Travel to a new jurisdiction requires a client-data and contractual review before access.

At termination or contract expiry, disable access, revoke live sessions, recover hardware and record receipt. Remove the managed work profile from personal devices without deleting personal content. Verify that a previously signed-in device cannot reopen the session.

## Working away from the office

Use approved encrypted channels and company storage. Never forward client files to personal accounts or paste them into unapproved AI tools. Keep screens away from bystanders, lock unattended devices and avoid discussing client information in public spaces. Prohibit shared household accounts. Print restricted material only with approval and return it for secure disposal.

## Incident handling and oversight

Report a missing laptop, unexpected MFA prompt or suspected exposure immediately through a known support channel. IT revokes tokens, checks recent sign-ins and downloads, and records which data may have been accessible. A lost personal phone calls for revoking work access and removing the managed profile. Full-device erasure requires separate authority.

Retain the incident timeline, approvals, device return receipt and disposal record under the approved retention schedule. Security reviews exceptions monthly. Each exception must name the owner, compensating control and expiry date. Repeated violations go to the manager and HR for review. Reassess this policy annually and after a material incident.

[Reference · NIST SP 800-124 Rev. 2](https://doi.org/10.6028/NIST.SP.800-124r2)
