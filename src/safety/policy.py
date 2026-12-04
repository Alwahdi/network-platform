"""Pure, fail-closed reference policy. No network, auth provider, or production approvals.
This prototype assumes identities/capabilities are passed by a trusted caller;
production must authenticate them, persist decisions, and handle concurrent operations.
"""
from dataclasses import dataclass
from enum import Enum

class Operation(str, Enum):
    READ_HEALTH = "read_health"
    CREATE_VOUCHER = "create_voucher"
    CHANGE_FIREWALL = "change_firewall"

@dataclass(frozen=True)
class Actor:
    tenant: str
    sites: frozenset[str]
    permissions: frozenset[Operation]

@dataclass(frozen=True)
class Device:
    tenant: str
    site: str
    identifier: str
    capabilities: frozenset[Operation]

@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


def authorize(actor: Actor, device: Device, operation: object) -> Decision:
    """Foundation allows read-only health; ALL mutations stay disabled."""
    if not isinstance(operation, Operation):
        return Decision(False, "unknown_operation")
    if not actor.tenant or not device.site or not device.identifier or actor.tenant != device.tenant:
        return Decision(False, "scope_denied")
    if device.site not in actor.sites:
        return Decision(False, "scope_denied")
    if operation not in actor.permissions:
        return Decision(False, "permission_denied")
    if operation not in device.capabilities:
        return Decision(False, "unsupported_capability")
    if operation is not Operation.READ_HEALTH:
        return Decision(False, "writes_disabled_in_foundation")
    return Decision(True, "read_only_allowed")
