# RouterOS integration and capability matrix
Official references: [API](https://help.mikrotik.com/docs/spaces/ROS/pages/47579160/API), [REST API](https://help.mikrotik.com/docs/spaces/ROS/pages/47579162/REST%20API), [v7 migration](https://help.mikrotik.com/docs/spaces/ROS/pages/115736772/Upgrading%2Bto%2Bv7).

RouterOS v7 exposes REST in addition to the classic API; do not assume REST exists in v6. User Manager was redesigned in v7. Support depends on installed packages, exact firmware, permissions and hardware. TLS verification required; do not advise public management ports or plaintext credentials. Legacy incompatibility is an explicit error, not an excuse to disable verification.

| Capability | v6 | v7 | Evidence |
|---|---|---|---|
| Classic API read-only inventory | planned | planned | docs only |
| REST | unsupported by design | planned | docs only |
| Hotspot profiles/users/sessions | planned | planned | lab pending |
| User Manager | separate planned adapter | separate planned adapter | lab pending |
| PPPoE/RADIUS | planned | planned | lab pending |
| Firewall/QoS/config changes | not enabled | not enabled | high-risk approval and lab pending |

Test matrix must record exact RouterOS build, package list, platform, transport, permission, test case, expected/observed result, date. Unknown capabilities deny writes. Test malformed responses, disconnect, partial completion, permission denial, duplicate requests, package missing, version mismatch. Never run a production router during CI.
