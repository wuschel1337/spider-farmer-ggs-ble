"""Fork extension (wuschel1337): extra read-only sensors.

Appended to sensor.SENSOR_DESCRIPTIONS by __init__.py before the sensor
platform is set up, so sensor.py itself stays identical to upstream.
"""
from __future__ import annotations

from .const import HUMIDIFIER_MODES_REV
from .sensor import GGSSensorDescription


def _mode_label(mode):
    if mode is None:
        return None
    return HUMIDIFIER_MODES_REV.get(mode, mode)


EXTRA_SENSORS: tuple[GGSSensorDescription, ...] = (
    GGSSensorDescription(
        key="last_alarm_device",
        name="Last Alarm Device Type",
        icon="mdi:alert-circle-outline",
        value_fn=lambda d: d.alarm_dev_type,
    ),
    GGSSensorDescription(
        key="last_alarm_id",
        name="Last Alarm ID",
        icon="mdi:counter",
        value_fn=lambda d: getattr(d, "alarm_id", None),
    ),
    GGSSensorDescription(
        key="humidifier_running",
        name="Humidifier Running",
        icon="mdi:air-humidifier",
        value_fn=lambda d: None if getattr(d, "humidifier_running", None) is None
        else ("On" if d.humidifier_running else "Off"),
    ),
    GGSSensorDescription(
        key="humidifier_run_level",
        name="Humidifier Running Level",
        icon="mdi:air-humidifier",
        value_fn=lambda d: getattr(d, "humidifier_run_level", None),
    ),
    GGSSensorDescription(
        key="dehumidifier_state",
        name="Dehumidifier",
        icon="mdi:air-humidifier-off",
        value_fn=lambda d: None if getattr(d, "dehumidifier_on", None) is None
        else ("On" if d.dehumidifier_on else "Off"),
    ),
    GGSSensorDescription(
        key="dehumidifier_level",
        name="Dehumidifier Level",
        icon="mdi:air-humidifier-off",
        value_fn=lambda d: getattr(d, "dehumidifier_level", None),
    ),
    GGSSensorDescription(
        key="dehumidifier_mode",
        name="Dehumidifier Mode",
        icon="mdi:cog",
        # Same modeType values as the humidifier (4 = humidity), seen 2026-12-04.
        value_fn=lambda d: _mode_label(getattr(d, "dehumidifier_mode", None)),
    ),
)


def install() -> None:
    """Add EXTRA_SENSORS to the sensor platform once."""
    from . import sensor
    keys = {desc.key for desc in sensor.SENSOR_DESCRIPTIONS}
    new = tuple(desc for desc in EXTRA_SENSORS if desc.key not in keys)
    if new:
        sensor.SENSOR_DESCRIPTIONS = (*sensor.SENSOR_DESCRIPTIONS, *new)
