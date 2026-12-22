# AWS Application Load Balancer + WAF: Edge Defense Deployment

Platform: AWS (Application Load Balancer, AWS WAF)

A hands-on deployment of an **Application Load Balancer (ALB) protected by AWS WAF**, built as the internet-facing edge layer for the K.E.V.I.N. smart-home web application. The [K.E.V.I.N. Security Architecture](../KEVIN-Smart-Home-Security/) policy defined the controls, and this deployment put them in place at the edge.

## Architecture

```text
Internet
   |
   v
Application Load Balancer   (Layer 7 routing)
   |
   +-- AWS WAF Web ACL      (managed rule groups, action: BLOCK)
   |
   v
Target group  ->  smart-home web application
```

The Web ACL is associated directly with the ALB, so every request to the application is inspected at Layer 7 before it reaches the backend targets.

## What I built and configured

- **Application Load Balancer** as the single internet-facing entry point for the web app, handling Layer 7 routing.
- **AWS WAF Web ACL** attached to the ALB, using **AWS Managed Rule Groups** for broad coverage that AWS keeps updated:
  - **SQL injection (SQLi)** protection, covering places like the query string, body and cookies
  - **Common exploits (core rule set)**, including cross-site scripting (XSS)
  - **Known bad inputs**
  - **IP reputation**, which filters known malicious IP addresses
- Rules set to **block**, so matching requests are stopped and not just counted.

## Proof it works

I sent two classic attack strings at the live load balancer. WAF answered both with **403 Forbidden**, so neither one reached the app.

A script tag in the query string (cross-site scripting):

![WAF blocking a cross-site scripting attempt](images/waf-blocks-xss.jpg)
*`<script>alert(1)</script>` in the URL, blocked with a 403*

An always-true condition in a parameter (SQL injection):

![WAF blocking a SQL injection attempt](images/waf-blocks-sql-injection.jpg)
*`1' OR '1'='1` in the URL, blocked with a 403*

The demo ran over plain HTTP. The next step for a real deployment is an HTTPS listener with a certificate on the load balancer.

## Decisions and why

- **Why ALB + WAF instead of just a security group:** security groups filter by IP, protocol and port at Layers 3 and 4, and they can't see an HTTP payload. The web app's real risks (injection, XSS, malicious request patterns) live at Layer 7, which is exactly where WAF inspects. Attaching the Web ACL to the ALB puts that inspection in line with every request.
- **Why AWS Managed Rule Groups over all-custom rules:** AWS maintains the managed groups as threats change, and they cover the common OWASP-style attacks (SQLi, XSS, bad inputs) out of the box. For a dashboard that handles authentication and device commands, that's a stronger baseline with less upkeep than writing every rule by hand.
- **Why prioritize SQL injection and XSS:** the application is a web dashboard backed by a data store. Injection, which includes cross-site scripting, is in the OWASP Top 10, and these are the flaws scanners and bots are most likely to probe for automatically.
- **Why this fits defense in depth:** the ALB and WAF are the outermost layer. Behind them, the K.E.V.I.N. architecture calls for MFA and RBAC, TLS 1.3, encrypted device communication and audit logging, so a request has to survive edge filtering *and* application-level controls. No single layer is trusted to catch everything.

## Result

The smart-home application gets a hardened internet edge: requests that match the rules for SQL injection, XSS, bad inputs or flagged IPs are blocked before they reach the application behind the load balancer. This directly implements the web application firewall control in the [security compliance policy](../KEVIN-Smart-Home-Security/): filter bad requests and known malicious IPs, and protect against SQL injection and cross-site scripting.

## Related

- [K.E.V.I.N. Smart Home Security Architecture](../KEVIN-Smart-Home-Security/): the application this edge defense protects, including the full compliance policy and Zero Trust research.

## Architecture review

The firewall is one control in the HTTP path, not a substitute for server-side authorization, input validation or parameterized database queries. Restrict direct backend access to the load balancer security group; use encrypted listener connections and monitor both application and WAF logs.

## Validation and maintenance

Compare known benign requests with blocked test patterns; inspect matched rule IDs, HTTP response and origin access logs. Tune narrowly scoped exceptions, monitor false positives and retest after managed rule updates. The observed HTTP 403 establishes blocking for those tests, not comprehensive protection.
