# Delivery workflow
1. Identify user problem, issue ID, impacted personas, scope, risk and measurable acceptance criteria. Record assumptions. Read relevant files and inspect existing tests.
2. Plan a small vertical slice, test cases, dependencies, migration and rollback. For a material architecture choice add an ADR. For UX include loading, empty, offline, permission denied, partial success, failure and RTL states.
3. Implement in an isolated branch. Use synthetic fixtures and a simulator; use a dedicated lab for compatibility tests only after authorized provisioning.
4. Verify positive and negative paths, tenant isolation, idempotency and audit redaction. Report actual commands/results; never claim unrun checks.
5. Independent review: product acceptance, architecture, security, UX and regression. Address findings, rerun checks. Open PR with evidence and human approval.
6. Release only after environment approval, staging validation, backup and rollback rehearsal where applicable. Document monitoring, incidents and follow-up. Turn recurring failures into tests or guardrails.
