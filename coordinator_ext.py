"""Fork extension (wuschel1337): read-only dehumidifier and alarm id.

Kept apart from coordinator.py so the original file stays byte-identical
to upstream. The controller's getDevSta reply carries
"dehumidifier": {"modeType": 4, "level": 1} (aus) bzw. {"on": 1, "level": 0} (an) and
"alarmLast": {"id": 328, ...}; upstream parses neither.

Runtime vs. setting (2.1.1): upstream's _get_level() also accepts "mLevel",
the MANUAL level from a getConfigField block. So after each config poll the
humidifier showed level 1 / on although getDevSta said level 0 (not running).
humidifier_run_level / humidifier_running are taken only from runtime blocks
(exact "level"/"on" keys, never a config block). The dehumidifier uses the
same rule.

The dehumidifier is read only: getConfigField has only ever returned
{"modeType", "level"} for it, not a full config block, so nothing is
written back (see _is_config_block in coordinator.py for why that matters).
"""
from __future__ import annotations

import json
import logging

from .coordinator import SpiderFarmerGGSCoordinator, _is_config_block


class _DemotePacketLog(logging.Filter):
    """Stuft die Paket-Meldung von coordinator.py auf DEBUG herunter (2026.12.3).

    coordinator.py schreibt bei jedem BLE-Schreibvorgang
    "Spider Farmer GGS: writing N packet(s) ..." als WARNING – mehrere tausend
    Mal am Tag. Die Datei bleibt aber byte-identisch mit dem Original, daher
    wird die Meldung hier per Filter umgestuft. Sichtbar ist sie weiterhin,
    wenn für die Integration Debug-Logging aktiv ist. Andere Warnungen
    (Verbindungsabbrüche, Fehler) bleiben unverändert.
    """

    _PREFIX = "Spider Farmer GGS: writing "

    def filter(self, record: logging.LogRecord) -> bool:
        if (
            record.levelno == logging.WARNING
            and isinstance(record.msg, str)
            and record.msg.startswith(self._PREFIX)
        ):
            record.levelno = logging.DEBUG
            record.levelname = "DEBUG"
            return logging.getLogger(record.name).isEnabledFor(logging.DEBUG)
        return True


_COORD_LOGGER = logging.getLogger(__name__.rsplit(".", 1)[0] + ".coordinator")
if not any(isinstance(f, _DemotePacketLog) for f in _COORD_LOGGER.filters):
    _COORD_LOGGER.addFilter(_DemotePacketLog())

_EXT_FIELDS = (
    "dehumidifier_on", "dehumidifier_level", "dehumidifier_mode", "alarm_id",
    "humidifier_run_level", "humidifier_running",
)


def _runtime(block, devsta: bool = False) -> tuple:
    """(on, level) from a runtime block; (None, None) for config blocks.

    2026.12.5: Der Controller lässt Felder mit dem Wert 0 weg. Im getDevSta
    ist "on" daher der eindeutige Laufzustand: fehlt es, ist das Gerät aus.
    "level" taugt dafür nicht (Entfeuchter: aus = level 1, an = level 0).
    Bei anderen Antworten (z. B. getConfigField) bleibt der Zustand unberührt.
    """
    if not isinstance(block, dict) or not block or _is_config_block(block):
        return None, None
    if "mLevel" in block or "mOnOff" in block:
        return None, None
    level = block.get("level")
    level = int(level) if isinstance(level, (int, float)) else None
    if devsta:
        return bool(block.get("on", 0)), level
    on = block.get("on")
    return (bool(on) if on is not None else None), level


class SpiderFarmerGGSCoordinatorExt(SpiderFarmerGGSCoordinator):
    """Coordinator with dehumidifier and alarm-id parsing added."""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._init_ext_fields()

    def _init_ext_fields(self) -> None:
        for name in _EXT_FIELDS:
            if not hasattr(self.data, name):
                setattr(self.data, name, None)

    def _parse_payload(self, json_str: str) -> None:
        # Methode merken, damit _parse_devices getDevSta erkennt (2026.12.5).
        try:
            msg = json.loads(json_str)
            self._ext_devsta = isinstance(msg, dict) and msg.get("method") == "getDevSta"
        except (json.JSONDecodeError, TypeError):
            self._ext_devsta = False
        try:
            super()._parse_payload(json_str)
        finally:
            self._ext_devsta = False

    def _parse_devices(self, data: dict) -> None:
        super()._parse_devices(data)
        self._init_ext_fields()
        d = self.data
        devsta = getattr(self, "_ext_devsta", False)

        on, level = _runtime(data.get("humidifier"), devsta)
        if on is not None:
            d.humidifier_running = on
        if level is not None:
            d.humidifier_run_level = level

        dehumidifier = data.get("dehumidifier")
        on, level = _runtime(dehumidifier, devsta)
        if on is not None:
            d.dehumidifier_on = on
        if level is not None:
            d.dehumidifier_level = level
        if isinstance(dehumidifier, dict) and "modeType" in dehumidifier:
            d.dehumidifier_mode = dehumidifier["modeType"]

    def _parse_alarm(self, data: dict) -> None:
        super()._parse_alarm(data)
        self._init_ext_fields()
        alarm = data.get("alarmLast", {})
        if isinstance(alarm, dict) and "id" in alarm:
            self.data.alarm_id = alarm["id"]
