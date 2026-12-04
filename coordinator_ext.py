"""Fork extension (wuschel1337): read-only dehumidifier and alarm id.

Kept apart from coordinator.py so the original file stays byte-identical
to upstream. The controller's getDevSta reply carries
"dehumidifier": {"modeType": 4, "on": 1, "level": 1} and
"alarmLast": {"id": 328, ...}; upstream parses neither.

The dehumidifier is read only: getConfigField has only ever returned
{"modeType", "level"} for it, not a full config block, so nothing is
written back (see _is_config_block in coordinator.py for why that matters).
"""
from __future__ import annotations

from .coordinator import SpiderFarmerGGSCoordinator, _get_level


class SpiderFarmerGGSCoordinatorExt(SpiderFarmerGGSCoordinator):
    """Coordinator with dehumidifier and alarm-id parsing added."""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._init_ext_fields()

    def _init_ext_fields(self) -> None:
        for name in ("dehumidifier_on", "dehumidifier_level",
                     "dehumidifier_mode", "alarm_id"):
            if not hasattr(self.data, name):
                setattr(self.data, name, None)

    def _parse_devices(self, data: dict) -> None:
        super()._parse_devices(data)
        self._init_ext_fields()
        dehumidifier = data.get("dehumidifier", {})
        if not isinstance(dehumidifier, dict) or not dehumidifier:
            return
        d = self.data
        if "on" in dehumidifier:
            d.dehumidifier_on = bool(dehumidifier["on"])
        level = _get_level(dehumidifier)
        if level is not None:
            d.dehumidifier_level = level
            if "on" not in dehumidifier:
                d.dehumidifier_on = level > 0
        if "modeType" in dehumidifier:
            d.dehumidifier_mode = dehumidifier["modeType"]

    def _parse_alarm(self, data: dict) -> None:
        super()._parse_alarm(data)
        self._init_ext_fields()
        alarm = data.get("alarmLast", {})
        if isinstance(alarm, dict) and "id" in alarm:
            self.data.alarm_id = alarm["id"]
