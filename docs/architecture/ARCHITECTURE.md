# Proposed architecture
Start with modular monolith and separate site connector where necessary. Avoid premature microservices. Final stack is pending a documented ADR after product discovery and deployment experiments.

```mermaid
flowchart TD
  UI[Web / mobile clients] --> API[Control plane API]
  API --> IAM[Identity / tenant authorization]
  API --> APP[Application use cases]
  APP --> DOM[Domain rules]
  APP --> DB[(Tenant-scoped storage)]
  APP --> Q[Durable operation queue / audit]
  Q <--> EDGE[Site connector over authenticated outbound channel]
  EDGE --> AD[Version / capability adapters]
  AD --> R[Authorized RouterOS devices]
```
Browser/mobile never hold device admin secrets or expose management ports. Use an outbound authenticated encrypted connector for sites behind NAT/CGNAT, with device access restricted to local management networks. Pair using expiring one-use token; rotate/revoke connector identity, authenticate both endpoints, and bind commands to tenant/site/device. No unrestricted tunnel or arbitrary LAN proxy. Optional local-only deployment is a hypothesis to validate. No automatic insecure fallback.

Domain modules: identity/tenancy, inventory, operations, hotspot/subscriber, vouchers, billing/ledger, monitoring and audit. Domain imports no transport/database/UI framework. Application depends on domain and ports. Infrastructure implements ports; adapters contain vendor-specific syntax; composition root wires dependencies. Keep financial logic separate from device state; domain events/outbox for side effects; avoid shared mutable state across bounded contexts.

Every write: typed intent → authenticated actor → tenant and site permission → capability → immutable plan/diff → approval where required → preflight → bounded execution → postcondition → audit and reconciliation. Operation IDs and idempotency keys must be scoped; timeout means unknown, not failure. Reconcile desired vs actual before retry. Router actions are not atomic database transactions; compensating actions may fail. Recovery plan must not promise universal rollback.

Contracts: versioned schema, backward-compatible migrations, explicit error types, correlation IDs, structured audit. Secrets live in managed/encrypted storage, not repository or logs. Source-of-truth ownership explicit for router configuration vs application billing records. Data export and retention require policy and privacy review.
