import time
import json
from kafka import KafkaProducer
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

sensor_ids = ['S1', 'S2', 'S3', 'S4', 'S5']

print("Starting sensor producer (press CTRL+C to stop)...")

try:
    while True:
        sensor_id = random.choice(sensor_ids)
        vehicle_count = random.randint(1, 20)
        timestamp = int(time.time())

        message = {
            'sensor_id': sensor_id,
            'vehicle_count': vehicle_count,
            'timestamp': timestamp
        }

        producer.send('testTopic', value=message)
        print(f"Sent: {message}")

        time.sleep(2)  # send every 2 seconds
except KeyboardInterrupt:
    print("Stopping producer...")
    producer.close()
