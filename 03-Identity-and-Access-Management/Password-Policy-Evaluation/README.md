# Password Policy Evaluation Against NIST Guidance

Standards: NIST password guidance, Center for Internet Security (CIS) configuration standard, NIST SP 800 remote access and BYOD guidance

I evaluated a security policy document against NIST password best practices, wrote the revisions it needed, and checked a configuration standard against five best practices. I finished by comparing a Cisco VPN configuration standard to NIST remote access guidance.

## Evaluating the Policy

The policy fails against the newer NIST guidance in three places:

- **Breach checks:** NIST wants new passwords checked against lists of known breached and commonly used passwords.
- **No expiration:** NIST says not to force password changes on a schedule.
- **No complexity rules:** NIST says not to require a set mix of character types.

### How I would revise it

These are the statements I would add or modify to line the policy up with NIST:

- Every new password must be checked against a list of known breached and commonly used passwords, and rejected if it is on the list.
- Passwords do not expire on a schedule. A password must be changed when there is evidence it was compromised.
- Users are not required to include a set mix of upper case, lower case, numbers, and symbols.
- A new password must not be identical to any of the last 10 passwords. This one is a local rule I would keep on top of the NIST guidance.

### Is it really a policy?

The document is best described as a password policy. It must be enforced for maximum security.

## Reviewing a Configuration Standard

### How the Center reaches consensus

The Center for Internet Security makes sure its standards represent the consensus of the cybersecurity community by:

- Updating standards for new threats
- Collaborating with cybersecurity experts
- Reviewing and validating recommendations based on consensus

The section of the recommendations that applied here was Section 1.1.

### Classifying five best practices

Each best practice could be satisfied, violated, or not addressed by the standard. My results:

- **Satisfied:** practices 1, 2, and 5
- **Violated:** practices 3 and 4
- **Not addressed:** none

## Cisco VPN Configuration vs. NIST Remote Access Guidance

- **Standard:** Cisco VPN configuration
- **Best practices:** NIST SP 800 guidance on remote access and Bring Your Own Device (BYOD) security
- **Result:** somewhat satisfies industry best practice for remote work safety and authentication

**Why:** the authentication is reliable, but adding MFA would further enhance the security. The VPN sessions keep remote staff productive, and with minor adjustments the setup can fully meet the NIST guidance.

## Recommendations

Require longer passwords, compromised-password screening, MFA for sensitive systems and throttling of failed authentication. Avoid forced rotation absent evidence of compromise; verify recovery workflows do not defeat MFA. Unique service identities and managed secrets reduce shared credential risks.

## Assurance tests

Check actual policy settings against approved requirements. Test rejection of blocked passwords, recovery authorization, privileged access and rate limiting in a test environment. Record exceptions, business owners and due dates.
