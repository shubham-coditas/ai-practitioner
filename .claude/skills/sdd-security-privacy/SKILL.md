---
name: sdd-security-privacy
description: Use for security and privacy review of a project or module - threat model, auth, input validation, secrets, dependency scanning, personal data such as user location, consent and retention. Triggers - "security", "privacy", "threat model", "GDPR", "consent", "auth", "vulnerability", "pen test".
---
# Security and privacy
Run at plan time (design) and again at verify time (evidence).
1. **Data inventory**: what personal data is collected (account, email, location, history), why, where stored, who can read, retention, deletion path. Collect the minimum; location only with explicit consent and a clear purpose.
2. **Threat model** (short STRIDE table per module): assets, entry points, abuse cases (scraping, injection, IDOR, enumeration, rate abuse), mitigation, test ID that proves it.
3. **Checklist** (OWASP-based): authn/authz on every endpoint, deny by default, ownership checks; input validation and output encoding; parameterised queries; CSRF/CORS/CSP/secure cookies; rate limiting; file upload limits; no secrets or PII in logs; TLS; dependency audit clean of high/critical; secrets scanning; third-party API keys restricted by origin/IP.
4. **Privacy**: consent UI and copy in the spec; data export/delete flows if applicable; cookie/analytics policy; third-party processors listed.
5. **Negative tests** are required: forbidden, expired token, tampered ID, oversized input, injection strings, no-consent path.
6. Record findings and accepted risks in the risk register; high/critical block release.
