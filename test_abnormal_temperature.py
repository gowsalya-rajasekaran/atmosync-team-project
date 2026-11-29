from sensor_simulator import generate_sensor_event

def test_abnormal_temperature():
    abnormal_count = 0

    for i in range(200):
        event = generate_sensor_event()
        temperature = event["temperature"]

        if temperature < 5 or temperature > 7:
            abnormal_count += 1

    assert abnormal_count > 0, "No abnormal temperature readings found!"

    print("Abnormal temperature test successful!")
    print("Abnormal readings detected:", abnormal_count)

if __name__ == "__main__":
    test_abnormal_temperature()
