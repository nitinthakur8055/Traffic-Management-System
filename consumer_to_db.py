from kafka import KafkaConsumer
import sqlite3
import json
import time

# Connect to Kafka
consumer = KafkaConsumer(
    'testTopic',          # your topic name
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

# Connect to SQLite
conn = sqlite3.connect('traffic_data.db')
cursor = conn.cursor()

print("Kafka consumer started... Listening to traffic data")

try:
    for message in consumer:
        data = message.value
        # Example expected message: {"sensor_id": "sensor_1", "vehicle_count": 5}
        sensor_id = data.get('sensor_id')
        vehicle_count = data.get('vehicle_count')
        timestamp = int(time.time())

        cursor.execute(
            'INSERT INTO traffic (sensor_id, vehicle_count, timestamp) VALUES (?, ?, ?)',
            (sensor_id, vehicle_count, timestamp)
        )
        conn.commit()
        print(f"Inserted: {data}")
except KeyboardInterrupt:
    print("Consumer stopped.")
finally:
    conn.close()
