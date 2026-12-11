from sensor_simulator import generate_sensor_event

def test_abnormal_humidity():
    abnormal_count = 0

    for i in range(200):
        event = generate_sensor_event()
        humidity = event["humidity"]

        if humidity < 90 or humidity > 95:
            abnormal_count += 1

    assert abnormal_count > 0, "No abnormal humidity readings found!"

    print("Abnormal humidity test successful!")
    print("Abnormal readings detected:", abnormal_count)


if __name__ == "__main__":
    test_abnormal_humidity()
