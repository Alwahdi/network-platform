# Product requirements — discovery draft
## Problem and audience
Network owners, hotspot operators, ISP technicians, cashiers and support teams need a reliable, understandable way to administer devices, subscribers, sessions, plans, vouchers, sales and incidents without unsafe configuration changes. These are hypotheses; interviews and field observation are pending.

## Scope map
| Module | Target capability | Phase |
|---|---|---|
| Identity and tenancy | organizations, sites, roles, audit, scoped access | 1 |
| Device inventory | authorized enrollment, discovery, version/capabilities, health | 1 |
| Hotspot | subscribers, profiles, active sessions, quotas, voucher lifecycle | 2 |
| User Manager | separate v6/v7 adapters, profiles, limitations, sessions | 2 |
| Sales/POS | batch vouchers, print preview, receipts, cashier shifts | 3 |
| Billing | invoice/payment ledger, refunds, reconciliation, multi-currency | 3 |
| PPPoE/RADIUS | subscription and session lifecycle, accounting integration | 4 |
| Monitoring/NOC | health, interface metrics, outages, alerting, topology | 4 |
| Configuration | staged changes, backups, diffs, recovery and approvals | 5 |
| Advanced networking | VLAN, DHCP, DNS, routing, firewall, QoS, VPN, wireless | 5+ |
| AI operations | explain anomalies, suggest approved plans, summarize incidents | 5+ |

## MVP vertical slice
Authorized owner creates site, enrolls a lab router through secure local connectivity, confirms detected version and capabilities, views read-only system health, then (separate later slice) creates an approved hotspot voucher and reconciles its creation. Mobile and desktop views; Arabic/English; never require public exposure of router management ports. Access under intermittent connectivity must display last successful sync time and must never claim stale data is live.

Acceptance: another tenant cannot see device; incorrect credentials and unsupported features are explained; disconnect shows stale state; read-only slice causes no router write; version-specific integration tests run against designated lab targets; voucher creation handles timeout/unknown result, never blind retries, and displays reconciliation outcome. Printing and billing belong to later slices. No claim of complete device support until matrix evidence exists.

## Non-goals for MVP
No autonomous network changes, custom router OS, general-purpose command console, replacing accounting software, payment processor, marketplace, production deployment or support for all vendor products.

## Commercial discovery
Pilot with small operators in Yemen and GCC; compare jobs, willingness to pay, on-premise vs hosted preference, connectivity, privacy, support burden and local compliance. Pricing/market size unvalidated. Avoid collecting raw customer identities or router credentials in research notes.
