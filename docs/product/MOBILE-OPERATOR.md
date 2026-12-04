# Product 01: Mobile operator (proposed first slice)
Founder request: implement the product represented by MUMS Mobile 8.0 before expanding to general ISP/network management.
Reference observations from privately supplied Android layout and activity names, inspected 2026-12-04 (no reference source or assets included):
- Connection: IP, port, username, password, saved connections and discovery (activity_login).
- Dashboard: router resource, uptime and memory (all_home).
- Hotspot: all/used/unused filters, bulk delete/print, individual enable/disable/reset (activity_mang_hotspot; HotspotManagerActivity).
- User Manager: profile activation, user search, sessions, separate v6/v7 operations (userman_activity, AddUserActivity, SessionActivity).
- Generation: single/batch, username-only or password, numeric/alphabetic/mixed, prefix/middle/suffix, profile, length, print settings (add_user, add_user_hotspot).
- Profiles: time/validity/transfer/upload and price (activity_userman_profile).
- Sales: point of sale types, date range, totals, usage details (sales_point_activity, salse_layout).
- Printing: template, background, rows/columns, font controls (activity_print_cards).
- Expired cards: usage limits and expired/disabled filters (activity_hotspot_expier).
These are observed UI/function indications, not proof of real-device behavior or exact business rules.

## Implementation decisions
Mobile-first Arabic responsive browser prototype first to validate workflows without a mobile build account or router access; native Android packaging and secure direct LAN or connector architecture require separate ADR. Demo state is explicitly marked simulated and only contains synthetic data. No raw RouterOS commands, passwords, network access or real writes. YER integer price only, not a ledger. Real sales require immutable transaction history, concurrency and idempotency guarantees.

## Acceptance for preview
Create valid profiles and point-of-sale names; generate 1–100 unique cards in chosen namespace with explicit profile, format, prefix/suffix and optional independent/same password; reject invalid inputs and duplicate IDs; filter/search, select and enable/disable or delete only unsold demo cards; sell available demo vouchers exactly once; preserve sale snapshots; show print view only for selection; show clear empty/error states and support RTL; persist demo state and reset it. Print CSS should exclude application chrome. Verify pure domain tests and perform manual mobile/print accessibility review before calling UI complete.

## Remaining parity
Secure real router connection and saved credentials, device discovery, RouterOS v6/v7 capability adapters, real quota/expiry/session management, profile activation, printing template design and PDF layout, real sales/financial reconciliation, offline/native packaging, end-to-end device lab and user testing. No claim of parity or production readiness.
