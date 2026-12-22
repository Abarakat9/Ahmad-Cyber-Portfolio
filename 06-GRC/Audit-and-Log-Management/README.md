# Audit & Log Management Policy

**Proposed portfolio revision | December 2026**

Source: IT 286, June 2026; individual coursework. [Original coursework](Original.md). This is a review draft, not an implemented policy or certification claim.

## Collection requirements

Inventory systems and log sources, including identity providers, endpoints, network devices, firewalls and critical applications. Record UTC timestamp, event identifier, subject, source, destination, action, outcome and severity as available. Preserve raw timestamps and time zone when converting. Avoid logging credentials, session tokens and unnecessary personal data.

## Transport and ingestion

Use authenticated encrypted transport. Buffer critical logs during outages, alert on backlog, and reconcile expected versus received event counts. Maintain a parser version and test malformed inputs. Restrict collection endpoints to enrolled sources.

## Storage and retention

Proposed default: 90 days searchable and 365 days archived for critical security events, subject to legal and operational requirements. Encrypt stored data; separate read and administrative privileges. Monitor deletion or configuration changes. A hold overrides routine disposal until authorized release. Record disposition and retention exceptions.

## Detection and analysis

Review high-priority alerts during coverage hours and route critical alerts immediately to the incident lead. Test correlation rules for repeated failures, privilege changes, security tool disablement and telemetry gaps using synthetic events. Analysts distinguish true positives from benign activity and document evidence and limitations.

## Control tests and ownership

SOC owns alert logic; platform engineering owns ingestion; privacy and legal own data obligations. Monthly, send a synthetic event, compare raw and indexed timestamps, confirm alert routing, test unauthorized deletion, and report source coverage and missing event periods. Review quarterly and following a major incident.

## Approval and exceptions

The control owner documents each requested exception, business reason, impact, compensating controls, reviewer and expiry. Management accepts residual risk explicitly. Re-evaluate when the control or system changes.
