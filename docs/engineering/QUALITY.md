# Quality gates and definition of done
No software can be guaranteed defect-free. Require verifiable evidence rather than confidence claims.

Current executable gate: repository manifest/forbidden artifact check plus standard-library safety tests. CI config runs both on push/PR; branch enforcement and actual CI execution require GitHub setup. This gate is not a comprehensive secret scanner, security review or architecture linter.

Required before product release: format/lint/typecheck, unit, integration, contract, architecture dependency checks, end-to-end UI, two-tenant negative tests, security scans and dependency review, accessibility (target WCAG 2.2 AA), performance/load, offline and retry scenarios, RouterOS version-specific lab, backup/restore drill, audit review, observed SLOs, independent review and authorized release. Establish risk-based coverage and performance budgets per ADR; do not use line coverage alone as quality evidence. No known unresolved critical/high defects at release; medium risk documented and accepted by authorized owner.

A task is complete only if acceptance criteria are met with evidence, related docs updated, known limitations disclosed, changes reviewable and rollback understood. Mark unrun tests as not run. Never suppress or delete failing tests merely to merge.
