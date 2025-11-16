import sqlite3
import time

conn = sqlite3.connect('traffic_data.db')
cursor = conn.cursor()

# Insert sample data
sample_data = [
    ('sensor_1', 5, int(time.time())),
    ('sensor_2', 10, int(time.time())),
    ('sensor_1', 3, int(time.time())),
]

cursor.executemany('INSERT INTO traffic (sensor_id, vehicle_count, timestamp) VALUES (?, ?, ?)', sample_data)
conn.commit()
conn.close()
print("Sample data inserted!")
