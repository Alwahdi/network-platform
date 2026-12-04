# ADR 0001: Safety-first foundation
Status: proposed for founder review, reference harness implemented locally.
Context: broad product scope, heterogeneous devices, CGNAT, intermittent connectivity and high impact of configuration changes. Need fast agent onboarding and verifiable constraints without committing to an unvalidated stack.
Decision: monorepo for company/product/engineering artifacts; modular monolith as initial application direction; isolated edge connector; versioned vendor adapters; no real network transport in foundation; standard-library Python reference tests only.
Alternatives: microservices immediately (operational complexity), direct internet-exposed router management (unacceptable risk), copying existing APK (not permitted), choosing stack before pilot (unvalidated).
Consequences: validate deployment and stack in next ADR; Python is not a final product language choice. Simulated tests are not security certification or hardware evidence.
