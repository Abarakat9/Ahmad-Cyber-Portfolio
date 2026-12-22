# RBAC and Single Sign-On Control Standard

**Proposed portfolio revision | December 2026**

Source: ITEC 312 group project; proposed policy derived from the original team design. [Original coursework](Original.md). This is a review draft, not an implemented policy or certification claim.

## Access model

Maintain a role catalogue listing business functions, permitted resources, owner and incompatible permissions. Deny by default; role owners approve changes. Use just-in-time elevated access where possible and log all privilege changes.

## SSO and lifecycle

Integrate approved applications with a central identity provider; validate issuer, audience and expiry of identity assertions. Require MFA for administrative roles. Map employee status and department to provisioned roles. Remove access on termination, and revoke sessions on high-risk changes.

## Verification

Quarterly, sample role assignments against their approvals, test cross-role requests and compare privileged group membership. Record exceptions with owners and expiry dates. Test emergency access and revoke temporary access after use. Review after an identity architecture change.

## Approval and exceptions

The control owner documents each requested exception, business reason, impact, compensating controls, reviewer and expiry. Management accepts residual risk explicitly. Re-evaluate when the control or system changes.
