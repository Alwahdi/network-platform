import unittest
from dataclasses import replace
from src.safety.policy import Actor, Device, Operation, authorize
from src.safety.simulator import SimulatedRouter

class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.actor = Actor("t1", frozenset({"s1"}), frozenset(Operation))
        self.device = Device("t1", "s1", "lab-1", frozenset(Operation))

    def test_scoped_read(self):
        self.assertTrue(authorize(self.actor, self.device, Operation.READ_HEALTH).allowed)

    def test_cross_tenant(self):
        self.assertFalse(authorize(self.actor, replace(self.device, tenant="t2"), Operation.READ_HEALTH).allowed)

    def test_cross_site(self):
        self.assertFalse(authorize(self.actor, replace(self.device, site="s2"), Operation.READ_HEALTH).allowed)

    def test_empty_identity_scope(self):
        self.assertFalse(authorize(replace(self.actor, tenant=""), replace(self.device, tenant=""), Operation.READ_HEALTH).allowed)

    def test_missing_device_identity(self):
        self.assertFalse(authorize(self.actor, replace(self.device, identifier=""), Operation.READ_HEALTH).allowed)

    def test_missing_permission(self):
        self.assertFalse(authorize(replace(self.actor, permissions=frozenset()), self.device, Operation.READ_HEALTH).allowed)

    def test_missing_capability(self):
        self.assertFalse(authorize(self.actor, replace(self.device, capabilities=frozenset()), Operation.READ_HEALTH).allowed)

    def test_unknown_operation(self):
        for value in [None, "read_health", "/system/reboot", 1]:
            self.assertFalse(authorize(self.actor, self.device, value).allowed)

    def test_all_writes_disabled_even_with_permissions(self):
        for operation in Operation:
            if operation is not Operation.READ_HEALTH:
                self.assertEqual(authorize(self.actor, self.device, operation).reason, "writes_disabled_in_foundation")

    def test_simulator_marks_synthetic(self):
        router = SimulatedRouter(self.device)
        self.assertEqual(router.read_health(self.actor)["source"], "simulator")
        self.assertEqual(router.read_count, 1)

    def test_denied_read_does_not_touch_simulator(self):
        router = SimulatedRouter(self.device)
        with self.assertRaises(PermissionError):
            router.read_health(replace(self.actor, tenant="t2"))
        self.assertEqual(router.read_count, 0)
