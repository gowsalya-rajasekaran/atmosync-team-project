import uuid
from sensor_simulator import generate_sensor_event, validate_event

def test_multiple_uuids():
    event_ids = set()

    for i in range(10):
        event = generate_sensor_event()
        validate_event(event)

        event_id = event["event_id"]
        uuid.UUID(event_id)

        event_ids.add(event_id)

    assert len(event_ids) == 10

    print("10 UUIDs validated successfully!")
    print("All event IDs are unique.")

if __name__ == "__main__":
    test_multiple_uuids()

import uuid
from sensor_simulator import generate_sensor_event, validate_event

def test_multiple_uuids():
    event_ids = set()

    for i in range(10):
        event = generate_sensor_event()
        validate_event(event)

        event_id = event["event_id"]
        uuid.UUID(event_id)

        event_ids.add(event_id)

    assert len(event_ids) == 10

    print("10 UUIDs validated successfully!")
    print("All event IDs are unique.")

if __name__ == "__main__":
    test_multiple_uuids()

