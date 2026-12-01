from sensor_simulator import generate_sensor_event, validate_event

def test_sensor_validation():
    event = generate_sensor_event()

    assert validate_event(event) is True
    assert isinstance(event["temperature"], (int, float))
    assert isinstance(event["humidity"], (int, float))
    assert isinstance(event["vibration"], (int, float))
    assert isinstance(event["quantity_kg"], (int, float))

    print("Sensor data validation successful!")

if __name__ == "__main__":
    test_sensor_validation()
