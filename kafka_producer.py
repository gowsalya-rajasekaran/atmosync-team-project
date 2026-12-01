from kafka import KafkaProducer
from kafka.errors import KafkaError
import json
import time

from sensor_simulator import generate_sensor_event, validate_event

# Kafka topic
topic = "atmosync-sensor-data"

# Connect to Kafka
producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda x: json.dumps(x).encode("utf-8"),
    acks="all",
    retries=5
)

print("AtmoSync Kafka Producer Started!")
print("Continuous sensor streaming started.")
print("Press Ctrl + C to stop.\n")

try:
    while True:

        # Generate sensor event
        sensor_data = generate_sensor_event()

        # Validate event structure
        validate_event(sensor_data)

        # Measure delivery time
        start_time = time.perf_counter()

        # Publish event to Kafka
        future = producer.send(topic, value=sensor_data)

        # Wait for Kafka acknowledgement
        metadata = future.get(timeout=10)

        latency = (time.perf_counter() - start_time) * 1000

        print("Message delivered successfully!")
        print("Event ID:", sensor_data["event_id"])
        print("Topic:", metadata.topic)
        print("Partition:", metadata.partition)
        print("Offset:", metadata.offset)
        print("Delivery latency:", round(latency, 2), "ms")
        print("-" * 40)

        time.sleep(2)

except KeyboardInterrupt:
    print("\nSensor streaming stopped by user.")

except Exception as error:
    print("Kafka error:", error)

finally:
    producer.flush()
    producer.close()
    print("Kafka producer closed.")
