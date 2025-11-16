import json
import sqlite3
from kafka import KafkaConsumer

# Kafka consumer setup
consumer = KafkaConsumer(
    'testTopic',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True
)

# SQLite setup
conn = sqlite3.connect('traffic_data.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS traffic (
    sensor_id TEXT,
    vehicle_count INTEGER,
    timestamp INTEGER
)
''')
conn.commit()

print("Starting consumer...")

for message in consumer:
    try:
        # Decode message safely
        if message.value:
            data = json.loads(message.value.decode('utf-8'))

            # Insert into SQLite
            cursor.execute('''
                INSERT INTO traffic (sensor_id, vehicle_count, timestamp)
                VALUES (?, ?, ?)
            ''', (data['sensor_id'], data['vehicle_count'], data['timestamp']))
            conn.commit()

            print(f"Inserted: {data}")
        else:
            print("Skipped empty message")

    except (json.JSONDecodeError, TypeError, KeyError) as e:
        print(f"Skipping invalid message: {message.value} -- {e}")
