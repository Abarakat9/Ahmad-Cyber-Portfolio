# K.E.V.I.N. | Smart Home Security Architecture Policy

**Version 2.0 · Proposed portfolio revision · December 2026**  
**Policy owner** — Application security lead · **Approval** — Product owner and security lead · **Review** — Every six months and after a material change or incident

[Original eight-page capstone PDF](Original.pdf) · [Project architecture](../../05-Cloud-and-Security-Architecture/KEVIN-Smart-Home-Security/)

I worked on security architecture for our University of Kansas capstone. The original group policy set out the roles, encryption, device enrollment and monitoring requirements. This revision specifies how to test them and how to handle failures. The requirements below are proposed design decisions. They do not attest to production deployment, legal compliance or certification.

## 1. Purpose and boundaries

A guest who can switch on a light must never inherit the ability to unlock a door. A camera outage must be visible to the household. An expired invitation must stay expired even if a hub reconnects after a week offline.

This policy covers the mobile and web dashboards, identity service, API gateway, cloud services, message broker, local hub, devices, firmware distribution, support tools, backups and service providers. It applies to employees, contractors and automated service identities with access to any of those components. A device that cannot meet a mandatory control stays isolated until the security lead documents and approves a compensating control.

The product owner maintains a register of deployment regions, applicable product and privacy obligations, contracts, support dates and data flows. Before launch, the privacy lead records which obligations apply to each feature and what evidence demonstrates compliance. NIST publications guide the control design. They do not decide which laws apply to a household.

## 2. Responsibilities and inventory

- **Product owner** approves supported use cases, minimum support periods and end-of-life notices. Publish the support period before enrollment.
- **Engineering** maintains an inventory of device model, firmware, unique identity, household binding, component versions and last contact. Reconcile it daily against enrolled devices. Investigate duplicates and unknown devices.
- **Security** reviews trust boundaries and abuse cases at design time and each time a new integration can read media or change device state. Maintain a tested method to revoke an integration independently.
- **Privacy lead** approves the minimum data needed for each purpose and reviews deletion tests and vendor access.
- **Operations** responds to alerts, maintains recovery procedures and records the outcome of exercises. Support staff receive no standing permission to view camera feeds.

## 3. Authorization at every boundary

The client sends an authenticated request to the gateway. The authorization service resolves the active household membership and grants for that device and action. The broker restricts delivery to the bound device. The hub verifies the command's origin, expiration, authorization version and unique request ID before execution. It returns an acknowledgement or a failure. The dashboard must distinguish a submitted request from a confirmed device state.

| Principal | Default authority | Explicit restrictions |
|---|---|---|
| Owner | Enroll and remove devices, administer membership and configure alerts | Require fresh MFA for ownership transfer, recovery changes, new administrators and remote unlocking |
| Household member | Use assigned devices and approved routines | No member administration, exports or camera access without a separate grant |
| Guest | Named actions on named devices within a fixed interval | No delegation, history, recordings, unlocking or routine creation |
| Integration | Named API operations under a distinct identity | No wildcard household access, interactive sign-in or permission changes |
| Support | Diagnostics with a case ID, resident consent and time limit | No actuation, raw footage or reusable resident credentials |

Deny unrecognized actions. Require MFA on first sign-in and for administrative changes. Prefer passkeys. Expire interactive sessions after 30 minutes of inactivity. On role change, logout, lost phone or removal, revoke refresh tokens, invalidate active grants and cancel queued commands. If authorization freshness cannot be established, deny sensitive remote operations. Preserve independent local safety controls.

**Acceptance test.** Grant a visitor lighting access between 14:00 and 15:00. Disconnect the hub, revoke the grant and reconnect it. Verify that the queued command fails, no device changes state and the audit record identifies the expired or revoked grant. Repeat across two test households with identical device names.

## 4. Device lifecycle and software updates

1. **Claim.** Verify physical possession and a unique, expiring enrollment credential. Reject reused claims and shared factory secrets. Bind a device to one household and issue a revocable device identity.
2. **Operate.** Separate device traffic from personal computers where supported. Restrict service destinations and broker topics. Disable unnecessary management interfaces and unsolicited inbound access. Enforce authorization even on local networks.
3. **Update.** Validate the signed manifest, model compatibility, version and package integrity before installation. Reject unsigned, altered or unsupported images. Stage rollouts and monitor failures. Recover to an approved image after interrupted installation. Block downgrades to known vulnerable versions.
4. **Transfer.** Remove prior bindings, invalidate keys and clear recordings, schedules, cached tokens and network configuration. Test that the previous owner cannot retrieve status after re-enrollment.
5. **Retire.** Give residents advance notice of support expiry, document replacement options and disable unsupported remote access. Preserve a safe local shutdown path.

## 5. Data handling

Use TLS 1.3 for service traffic, mutual authentication for device channels and authenticated SRTP for live media. Protect sensitive stored data with AES-256 authenticated encryption using managed keys. Store passwords with a salted adaptive password hash. Keep signing keys separate from application data and rotate compromised credentials immediately.

| Data | Proposed default | Verification |
|---|---|---|
| Audio and video | Live only. Recording requires explicit opt-in and expires after seven days by default | Check playback denial and storage deletion after expiry |
| Device events | Keep detailed operational history for 30 days | Sample expired records and verify scheduled deletion |
| Security audit events | Retain 90 days in restricted, tamper-evident storage | Test access separation and integrity checks |
| Backups | Encrypted rolling 30-day window | Restore in isolation and reapply deletion and revocation records before use |

The privacy lead must document any different retention period, lawful hold, purpose and end date. Never place raw media, passwords, authentication tokens or full household schedules in application logs. Provide residents with a way to review devices, export permitted records and request deletion. Track deletion through replicas and processors. A restored backup must not recreate a deleted household.

## 6. Monitoring and incident response

Record the UTC time, pseudonymous household and actor IDs, device ID, action, authorization result, reason, request ID and confirmed outcome. Send a resident alert for a new enrollment, ownership change, camera sharing change or three consecutive failed sign-ins. Rate-limit duplicate alerts while retaining individual events. Correlate unusual egress, failed signature checks and bursts of cross-household denials.

| Event | Immediate action | Recovery evidence |
|---|---|---|
| Suspected unauthorized unlock or cross-household video access | Page the on-call responder immediately, suspend the affected remote grant, preserve logs and contact the resident through a verified channel | Test both allowed and denied requests with fresh credentials and confirm the resident can regain control |
| Unexpected device egress | Isolate that identity and restrict its network access. Preserve safe local control | Verify approved firmware, reissue credentials and monitor destinations |
| Faulty update | Stop rollout, identify affected models and invoke the approved recovery image | Successful boot, control and telemetry checks on a representative device |
| Cloud outage | Mark stale readings and suspend commands requiring online authorization | Reconcile membership and actual device state before accepting new remote commands |

Treat physical safety and active privacy exposure as the highest priority. The incident lead records the timeline, affected residents, evidence custody, scope, containment decision and notification assessment. Legal and privacy owners determine applicable deadlines. Within five business days of closure, assign corrective actions, owners and due dates. Retest failed controls.

## 7. Resilience and release requirements

Preserve manual egress and independent safety functions during cloud failure. Do not display a stale camera frame as live. Never replay a queued unlock after reconnection. Test offline behavior, clock errors and partial delivery each quarter. Proposed cloud recovery targets are four hours for service restoration and 24 hours for configuration data loss. Revocations must be reconciled from an authoritative source before remote control resumes.

Maintain a component inventory and vulnerability reporting channel. Triage known exploitation and safety-related defects within 24 hours. Isolate exposed features until a fix is available. Require peer review, dependency checks, secret scanning, tenant-isolation tests, signed builds and a rehearsed rollback before release. A failed safety or isolation test blocks release. Keep the test report, build identity, approvers and deployment decision.

## 8. AI-assisted monitoring

Behavioral baselining was a future feature in the capstone. These controls apply before any pilot.

- **Govern.** Name a model owner and approve one purpose at a time. Participation is optional. Household events cannot be reused for model training without separate approval and informed permission.
- **Map.** Document input fields, data flows, affected residents, vendor retention and foreseeable harms. A night-shift worker returning home at 03:00 is a useful test for nuisance alerts. Missing telemetry must produce an unknown state.
- **Measure.** Compare the model with a simple rule on held-out, consented or synthetic household histories. Record missed incidents, false alerts per household-week, latency and performance under schedule changes, missing sensors and new devices. Define acceptance thresholds before testing. Require security and privacy sign-off on the results.
- **Manage.** Limit the output to an advisory alert with the observed event and reason. No model may unlock a door, disable an alarm, authorize a user or disclose a feed. Give residents a way to correct an alert and disable the feature. Review drift monthly and after firmware or model changes. Roll back on unauthorized disclosure or loss of safety controls.

If a generative assistant is introduced, treat names, voice transcripts and device messages as untrusted input. Keep retrieved context within a single household, redact sensitive fields before model calls and deny direct access to command channels. Test misleading device names, cross-household retrieval and fabricated state reports. Each summary must link to verified events and identify uncertainty. Fall back to the event list if grounding fails.

## 9. Review and evidence

Each exception needs a named owner, justification, scope, replacement safeguard, validation result and expiry no later than 90 days. Reassess before renewal. Review accounts and service grants quarterly. Report overdue remediation, unsupported devices, restore results, deletion failures and model rollbacks to the product owner.

| Reference | Application | Evidence to retain |
|---|---|---|
| [NIST CSF 2.0](https://doi.org/10.6028/NIST.CSWP.29) | Govern, Identify, Protect, Detect, Respond and Recover across the product | Risk register, inventory, response timeline, restore exercise |
| [IR 8425](https://doi.org/10.6028/NIST.IR.8425) and [IR 8259A](https://doi.org/10.6028/NIST.IR.8259A) | Consumer product and device capabilities, including updates and interface access | Enrollment, transfer, support notice and update tests |
| [SP 800-218](https://doi.org/10.6028/NIST.SP.800-218) | Secure software development | Review record, dependency inventory and signed release |
| [AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | Risk management for proposed anomaly detection | Model description, evaluation, human oversight and rollback log |
| [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) | Conditional guidance for future generative features | Input isolation, disclosure tests and grounded output checks |
