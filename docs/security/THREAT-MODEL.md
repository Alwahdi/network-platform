# Initial threat model (not a completed security assessment)
Assets: router credentials, customer records, billing data, device configuration, service availability, backups, signing keys, connector identities. Trust boundaries: browser/API, organization/site authorization, control plane/connector, connector/router, agent/tool, CI/artifact.

| Threat | Required controls | Verification |
|---|---|---|
| Cross-tenant access | server-side scoped authorization on every access; tenant-aware storage | two-tenant negative tests |
| Credential theft | least privilege, encrypted secret storage, rotation, no log secrets | redaction and access tests |
| Malicious connector | mTLS or equivalent, device/site-bound identity, revocation, signed/validated messages | forged/revoked identity tests |
| SSRF / lateral movement | allowlisted device addresses, restricted egress, no arbitrary proxy, DNS rebinding protection | negative network tests |
| Outage-causing write | preview, human approval, scoped typed commands, snapshots/preflight, staged execution | lab and recovery drills |
| Replay / duplicates | unique scoped IDs, expiry, durable idempotency, reconciliation | concurrency and replay tests |
| Prompt injection | treat device output and external text as untrusted, least privilege, typed tools | adversarial evals |
| Supply-chain tampering | reviewed lockfiles, pinned CI actions, scans, provenance and least CI permissions | CI review |
| Billing corruption | immutable balanced ledger, fixed precision, reconciliation, separate permissions | property and concurrency tests |

Use OWASP ASVS 5.0 as a web security verification baseline (target level 2, applicability review pending), MASVS for mobile, and secure SDLC practices. No compliance/certification claim. Human approval cannot be supplied by agent-generated or user-input boolean; production authorization must be independently authenticated and verified. Do not log secrets, raw configs or voucher passwords.
