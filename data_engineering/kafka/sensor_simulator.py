import json
import random
import time
import uuid
import math
from datetime import datetime, timezone

# Container information
CONTAINERS = {
    "CONT001": {"commodity": "Avocados", "quantity_kg": 500},
    "CONT002": {"commodity": "Avocados", "quantity_kg": 700},
    "CONT003": {"commodity": "Avocados", "quantity_kg": 400}
}

# Normal sensor ranges
NORMAL_RANGES = {
    "temperature": (5, 7),
    "humidity": (90, 95),
    "vibration": (0.1, 1.0)
}

# Abnormal sensor ranges
ABNORMAL_RANGES = {
    "low_temperature": (2, 3.9),
    "high_temperature": (8.1, 10),
    "low_humidity": (80, 84.9),
    "high_humidity": (98.1, 100),
    "abnormal_vibration": (1.2, 2.0)
}

ABNORMAL_PROBABILITY = 0.10
GENERATION_INTERVAL = 2

# Vibration measurement unit: m/s²


def generate_sensor_event():
    container_id = random.choice(list(CONTAINERS.keys()))
    container = CONTAINERS[container_id]

    temperature = round(random.uniform(*NORMAL_RANGES["temperature"]), 2)
    humidity = round(random.uniform(*NORMAL_RANGES["humidity"]), 2)
    vibration = round(random.uniform(*NORMAL_RANGES["vibration"]), 2)

    # Generate occasional abnormal readings
    if random.random() < ABNORMAL_PROBABILITY:
        abnormal_type = random.choice(list(ABNORMAL_RANGES.keys()))

        if abnormal_type == "low_temperature":
            temperature = round(random.uniform(*ABNORMAL_RANGES[abnormal_type]), 2)

        elif abnormal_type == "high_temperature":
            temperature = round(random.uniform(*ABNORMAL_RANGES[abnormal_type]), 2)

        elif abnormal_type == "low_humidity":
            humidity = round(random.uniform(*ABNORMAL_RANGES[abnormal_type]), 2)

        elif abnormal_type == "high_humidity":
            humidity = round(random.uniform(*ABNORMAL_RANGES[abnormal_type]), 2)

        elif abnormal_type == "abnormal_vibration":
            vibration = round(random.uniform(*ABNORMAL_RANGES[abnormal_type]), 2)

    event = {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "container_id": container_id,
        "temperature": temperature,
        "humidity": humidity,
        "vibration": vibration,
        "commodity": container["commodity"],
        "quantity_kg": container["quantity_kg"]
    }

    return event


def validate_event(event):
    required_fields = {
        "event_id", "timestamp", "container_id",
        "temperature", "humidity", "vibration",
        "commodity", "quantity_kg"
    }

    if not isinstance(event, dict):
        raise ValueError("Event must be a dictionary")

    if set(event.keys()) != required_fields:
        raise ValueError("Invalid event fields")

    # Validate UUID
    try:
        uuid.UUID(event["event_id"])
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Invalid event ID")

    # Validate UTC timestamp
    try:
        event_time = datetime.fromisoformat(event["timestamp"])
        if event_time.tzinfo is None or event_time.utcoffset() is None:
            raise ValueError("Timestamp must be UTC")
        if event_time.utcoffset().total_seconds() != 0:
            raise ValueError("Timestamp must be UTC")
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Invalid UTC timestamp")

    # Validate container
    if event["container_id"] not in CONTAINERS:
        raise ValueError("Invalid container ID")

    container = CONTAINERS[event["container_id"]]

    if event["commodity"] != container["commodity"]:
        raise ValueError("Invalid commodity")

    if event["quantity_kg"] != container["quantity_kg"]:
        raise ValueError("Invalid container quantity")

    # Validate numeric values
    numeric_fields = [
        "temperature", "humidity", "vibration", "quantity_kg"
    ]

    for field in numeric_fields:
        value = event[field]

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field} must be numeric")

        if not math.isfinite(value):
            raise ValueError(f"{field} must be finite")

    if not (2 <= event["temperature"] <= 10):
        raise ValueError("Temperature outside allowed range")

    if not (80 <= event["humidity"] <= 100):
        raise ValueError("Humidity outside allowed range")

    # Accept normal and abnormal vibration ranges
    normal_vibration = 0.1 <= event["vibration"] <= 1.0
    abnormal_vibration = 1.2 <= event["vibration"] <= 2.0

    if not (normal_vibration or abnormal_vibration):
        raise ValueError("Vibration outside allowed ranges (m/s²)")

    if event["quantity_kg"] <= 0:
        raise ValueError("Quantity must be positive")

    json.dumps(event, allow_nan=False)

    return True


def run_simulator():
    print("Starting AtmoSync Avocado Sensor Simulator...")
    print("Temperature: 5-7°C normally, occasional abnormal readings.")
    print("Humidity: 90-95% normally, occasional abnormal readings.")
    print("Vibration: 0.1-1.0 m/s² normal, 1.2-2.0 m/s² abnormal.")
    print("Generating events every 2 seconds.")
    print("Press Ctrl + C to stop.\n")

    while True:
        try:
            sensor_event = generate_sensor_event()

            if validate_event(sensor_event):
                print(json.dumps(sensor_event), flush=True)

        except (ValueError, TypeError, KeyError) as error:
            print(f"Invalid sensor event: {error}")

        except Exception as error:
            print(f"Simulator error: {error}")

        time.sleep(GENERATION_INTERVAL)

if __name__ == "__main__":
    try:
        run_simulator()
    except KeyboardInterrupt:
        print("\nSensor simulation stopped safely.")