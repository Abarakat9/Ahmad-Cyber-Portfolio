# Access Control Risk Assessment

Standards: PCI DSS, HIPAA Security Rule

I compared how two standards handle access control, used PCI DSS to find five control gaps in a retail point-of-sale (POS) environment, and ranked the fixes. Then I did the same exercise with HIPAA on an optometry electronic health records (EHR) system I used every day.

## Comparing the Standards

Both PCI DSS and the HIPAA Security Rule establish access control requirements, but they differ in their level of detail and flexibility.

| Standard | What it asks for | Level of detail |
|---|---|---|
| PCI DSS | Restrict access, identify and authenticate users, restrict physical access | Prescriptive, with explicit mandates on multi-factor authentication (MFA) and password policies |
| HIPAA Security Rule (§164.312) | An access control standard for systems that hold patient data | More flexible: some controls are required, others are addressable |

## Risk Assessment: Retail POS Environment

I measured this environment against PCI DSS. These are the five gaps I found, the control that fixes each one, and the priority I gave it.

| # | Control gap | Control that mitigates it | Priority |
|---|---|---|---|
| 1 | Generic accounts for cashiers | Unique user accounts, a PCI DSS requirement | High |
| 2 | No multi-factor authentication | MFA for all users | High |
| 3 | Inadequate password complexity | Require complex passwords with upper case, lower case, numbers, and special characters | Medium |
| 4 | No audit trail logging for POS activities | Enable audit logging, a PCI DSS requirement | High |
| 5 | Lack of physical security controls for POS terminals | Monitor and log physical access | Low |

In order, that means unique accounts, MFA, and audit logging first, then password complexity, then physical access monitoring.

## Applying HIPAA to an EHR system

### The system and the standard

The system is one commonly used in the optometry field, and I used it constantly, every day. HIPAA is the right standard for it because the system holds patient data, and HIPAA calls for safeguards on that data and on who can access it.

### Gaps

- **What was good:** strong passwords and a unique account for each user.
- **What was missing:** the logins were all saved, so you could sign in to whichever one you chose.
- **What I recommended:** MFA, because it helps confirm the person logging in to that account is really the one there at that moment. I also recommended real-time monitoring of the audit logs for potential security risks.

### Prioritized mitigation

1. **Implement MFA.** This helps ensure only the authorized user is accessing the account in that moment. It matters most for users with sensitive access, for example doctors.
2. **Monitor audit logs in real time.** This helps detect unauthorized access or suspicious activity, so potential security risks are identified and responded to more quickly.

## Control improvement

Create a central roster of applications, account owners, roles and privileged memberships. Introduce manager and application owner approval, separation of duties and lifecycle triggers for joiners, movers and leavers. Time-limit emergency grants and verify removal.

## Evidence and follow-up

Reconcile active accounts against personnel records, sample granted permissions against approved business roles, and record orphaned identities. Prioritize excessive privileged access and document residual risk. Repeat the sample after remediation.
