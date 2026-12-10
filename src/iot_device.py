"""A tiny simulated IoT sensor."""

import json
from datetime import datetime, timezone


def read_sensor(device_id: str = "sensor-01") -> dict:
    """Return a sample sensor reading (simulated values)."""
    return {
        "device_id": device_id,
        "temperature_c": 24.6,
        "humidity_percent": 48.2,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }


def serialize_reading(reading: dict) -> bytes:
    """Convert a sensor reading to UTF-8 JSON bytes."""
    return json.dumps(reading, separators=(",", ":")).encode("utf-8")
