import random
import time
from datetime import datetime

from publisher_mqtt import publish

"""
    Here, we simulate a space of production
"""


def generate_data(state):
    running = state["status"] == "running"
    if running:
        state["beltSpeed"] = max(0.5, min(2.5, state["beltSpeed"] + random.uniform(-0.1, 0.1)))
        state["woodCount"] += random.randint(1, 4)
        state["sawRpm"] = max(2500.0, min(3600.0, state["sawRpm"] + random.uniform(-30, 30)))
    else:
        state["beltSpeed"] = 0.0
        state["sawRpm"] = 0.0

    # Illustrative equilibrium model, not calibrated machine physics.
    target_temperature = 72.0 if running else 25.0
    state["temperature"] += (
        0.03 * (target_temperature - state["temperature"])
        + random.uniform(-0.3, 0.3)
    )
    target_vibration = 2.5 if running else 0.0
    state["vibration"] = max(
        0.0,
        state["vibration"] + 0.1 * (target_vibration - state["vibration"])
        + random.uniform(-0.05, 0.05),
    )
    if running:
        load = 0.15 * state["vibration"] + 0.02 * (state["temperature"] - 60)
        target_current = 12.0 + load
        state["motorCurrent"] = max(
            5.0, min(30.0, state["motorCurrent"]
            + 0.1 * (target_current - state["motorCurrent"])
            + random.uniform(-0.2, 0.2)),
        )
    else:
        state["motorCurrent"] = 0.0
    return {"timestamp": datetime.utcnow().isoformat(), **state}


state = {
    "machineId": "serra_01",
    "status": "running",
    "beltSpeed": 1.8,
    "temperature": 65.0,
    "vibration": 2.5,
    "woodCount": 0,
    "sawRpm": 3200.0,
    "motorCurrent": 12.0,
}

while True:
    data = generate_data(state)
    publish(data)
    time.sleep(1)
