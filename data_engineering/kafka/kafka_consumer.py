from kafka import KafkaConsumer
import json

topic = "atmosync-sensor-data"

consumer = KafkaConsumer(
    topic,
    bootstrap_servers=["localhost:9092"],
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="atmosync-sensor-consumer",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

required_fields = {
    "event_id", "timestamp", "container_id",
    "temperature", "humidity", "vibration",
    "commodity", "quantity_kg"
}

print("AtmoSync Kafka Consumer Started!")
print("Listening to:", topic)

try:
    for message in consumer:
        event = message.value

        if set(event.keys()) != required_fields:
            print("Invalid event schema:", event)
            continue

        print("Message received successfully!")
        print("Event ID:", event["event_id"])
        print("Container ID:", event["container_id"])
        print("Timestamp:", event["timestamp"])
        print("Sensor data:", event)
        print("-" * 40)

except KeyboardInterrupt:
    print("Consumer stopped.")

finally:
    consumer.close()
    print("Kafka Consumer closed.")