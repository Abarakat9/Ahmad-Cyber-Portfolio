# Identity and Access Management

Who gets access, how it's checked, and how it's recorded. This is the work I do every day at my job (provisioning, permissions, password resets, access reviews), so these labs are the formal side of it.

| Project | What it shows |
|---|---|
| [Audit Trails and Accountability](Audit-Trails-and-Accountability/) | Turned on Windows audit policy through Group Policy, then tracked failed logons and file access in Event Viewer and PowerShell |
| [Access Control Risk Assessment](Access-Control-Risk-Assessment/) | Assessed an access control environment against PCI DSS and HIPAA and ranked the gaps |
| [Password Policy Evaluation](Password-Policy-Evaluation/) | Reviewed a password policy against NIST guidance and wrote the revisions |

Related: [Active Directory Testing](../TryHackMe-Writeups/Pentesting-and-Vulnerability-Analysis/Module-13-Active-Directory-Testing/) and [Credentials and Lateral Movement](../TryHackMe-Writeups/Pentesting-and-Vulnerability-Analysis/Module-14-Credentials-Lateral-Movement-AI-Mobile/) show the attacker side of the same identity controls.
