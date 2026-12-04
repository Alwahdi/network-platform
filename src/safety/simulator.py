"""Synthetic, read-only adapter. It never opens a socket or accepts commands."""
from .policy import Actor, Device, Operation, authorize

class SimulatedRouter:
    def __init__(self, device: Device):
        self._device = device
        self.read_count = 0

    def read_health(self, actor: Actor) -> dict:
        decision = authorize(actor, self._device, Operation.READ_HEALTH)
        if not decision.allowed:
            raise PermissionError(decision.reason)
        self.read_count += 1
        return {"source": "simulator", "device": self._device.identifier,
                "status": "synthetic", "cpu_percent": 17}
