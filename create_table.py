import sqlite3

conn = sqlite3.connect('traffic_data.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS traffic (
    sensor_id TEXT,
    vehicle_count INTEGER,
    timestamp INTEGER
)
''')

conn.commit()
conn.close()
print("Table created successfully!")
