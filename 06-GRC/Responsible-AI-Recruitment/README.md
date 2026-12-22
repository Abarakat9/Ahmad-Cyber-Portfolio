# Responsible AI policy | Recruitment

**Academic revision · ITEC 612 · Ahmad Barakat**  
[Original proposal](Original.md) · [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

This proposal governs résumé parsing, candidate ranking and screening recommendations. HR owns hiring decisions. The recruiting lead, privacy lead and model owner must approve a system before use. The framework informs internal controls. Counsel must separately document applicable employment, accessibility and privacy obligations in each hiring jurisdiction.

## Limits on use

Use only criteria linked to a documented job requirement. Do not infer personality, disability, ethnicity or suitability from a photograph, name, voice or facial movement. No automatic rejection, hidden cutoffs or final hiring decisions by a model. A recruiter must be able to inspect the original application and override a recommendation.

## Before a pilot

1. Document the intended use, vendor, model version, input fields, job family, data retention and likely failure modes. Prohibit vendor reuse of applicant data for training unless separately authorized.
2. Compare a representative set of applications against a recruiter-reviewed baseline. Test scanned documents, alternate date formats, career breaks and equivalent qualifications. Record parsing failures and qualified candidates incorrectly omitted.
3. Where lawful and appropriate, assess error rates and selection rates across groups with sample sizes and uncertainty. Keep audit attributes separate from selection inputs. Predefine release criteria and document limitations. Escalate unexplained disparities before release.
4. Explain the tool’s role to applicants, offer an accessible alternative and provide a contact for corrections and review. Test this process before accepting applications.

## Review and appeal

If a parser loses a qualification on a two-column résumé, the reviewer checks the original, corrects the record and reassesses the candidate. The reviewer records the reason and model version. If the failure affects a template or job family, pause that workflow and identify earlier applicants who need another review.

Acknowledge challenges within two business days. Assign a second reviewer who can change the outcome and provide a plain-language explanation. Track time to resolution, reversals and repeat failure patterns. Protect the candidate from disadvantage for requesting review.

## Monitoring, data and withdrawal

Log the version, relevant criteria, reviewer and disposition without duplicating résumés in audit logs. Restrict access by job role, encrypt records and enforce the approved deletion schedule across vendors and backups. Record legal holds and their release.

Each month, review overrides, complaints, missing fields and performance changes. Repeat the baseline tests after a model or rubric change. Suspend automated ranking for data exposure, unexplained material disparities or loss of meaningful human oversight. Switch to manual screening, preserve evidence, notify the responsible teams and retest affected applications. Require documented approval before restarting. Review the full policy annually.
