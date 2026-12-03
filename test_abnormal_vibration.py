from sensor_simulator import generate_sensor_event

print("Starting abnormal vibration test...")

abnormal_count = 0

for i in range(100):
    event = generate_sensor_event()

    vibration = event["vibration"]

    if vibration > 0.8:
        abnormal_count += 1

print("Abnormal vibration test completed!")
print("Abnormal readings detected:", abnormal_count)
