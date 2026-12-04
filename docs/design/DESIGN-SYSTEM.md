# Design system direction
Arabic-first RTL and English LTR, logical spacing, accessible contrast, consistent semantic tokens, keyboard navigation, visible focus and screen-reader labels. Typography and colors pending independent brand design; Cairo/Tajawal are candidates, not bundled assets. Use restrained neutral surfaces, semantic warning/error/success colors with labels, compact desktop tables and task-oriented mobile views.

Primary personas: network owner (overview and money), technician (devices and incidents), cashier (fast voucher sales), support (subscriber troubleshooting). Each sees role-appropriate actions. Every action handles loading, empty, error, offline, denied, partial success, stale and success states. Show router identity/site, connection state and last sync. Destructive changes require explicit preview and consequences. Never display secrets by default. Print preview is a separate document, not a page screenshot.

Measure time and error rate for frequent tasks in usability sessions. Do not equate decorative dashboards with usability. Component library and token implementation pending stack decision.
