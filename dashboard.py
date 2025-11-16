import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Smart City Traffic Dashboard")

# Connect to SQLite database
conn = sqlite3.connect('traffic_data.db', check_same_thread=False)

# Load data function
@st.cache_data
def load_data():
    df = pd.read_sql_query("SELECT * FROM traffic", conn)
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s')
    return df

# Load data
df = load_data()

# --- Sidebar filters ---
sensor_list = df['sensor_id'].unique().tolist()
selected_sensor = st.sidebar.multiselect("Select Sensors", sensor_list, default=sensor_list)

# Filter by sensor
df_filtered = df[df['sensor_id'].isin(selected_sensor)]

# Filter by date range
start_date = st.sidebar.date_input("Start Date", df_filtered['timestamp'].min())
end_date = st.sidebar.date_input("End Date", df_filtered['timestamp'].max())
df_filtered = df_filtered[(df_filtered['timestamp'] >= pd.to_datetime(start_date)) &
                          (df_filtered['timestamp'] <= pd.to_datetime(end_date))]

# --- Raw data ---
st.subheader("Raw Traffic Data")
st.dataframe(df_filtered)

# --- Total traffic per sensor ---
st.subheader("Total Vehicles per Sensor")
total_per_sensor = df_filtered.groupby('sensor_id')['vehicle_count'].sum()
st.bar_chart(total_per_sensor)

# --- Traffic over time ---
st.subheader("Traffic Flow Over Time")
traffic_time = df_filtered.groupby('timestamp')['vehicle_count'].sum()
st.line_chart(traffic_time)

# --- High traffic alerts ---
st.subheader("High Traffic Alerts")
threshold = st.sidebar.slider("Set Traffic Threshold", min_value=1, max_value=100, value=50)
high_traffic = df_filtered[df_filtered['vehicle_count'] > threshold]
if not high_traffic.empty:
    st.warning(f"High traffic detected at sensors: {high_traffic['sensor_id'].unique().tolist()}")
else:
    st.success("No high traffic detected.")

# --- Traffic heatmap ---
st.subheader("Traffic Heatmap")
if not df_filtered.empty:
    pivot_table = df_filtered.pivot_table(index='timestamp', columns='sensor_id', values='vehicle_count', fill_value=0)
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.heatmap(pivot_table.T, cmap="YlOrRd", ax=ax)
    st.pyplot(fig)
