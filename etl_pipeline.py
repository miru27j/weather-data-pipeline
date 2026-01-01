from database import get_connection
from api_client import fetch_weather
from validators import validate_weather

CITIES = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata"]

def run_pipeline():
    conn = get_connection()
    cursor = conn.cursor()

    for city in CITIES:
        data = fetch_weather(city)
        if not validate_weather(data):
            continue

        cursor.execute("INSERT OR IGNORE INTO cities(city_name) VALUES(?)", (city,))
        cursor.execute("SELECT city_id FROM cities WHERE city_name=?", (city,))
        city_id = cursor.fetchone()[0]

        cursor.execute("""
        INSERT INTO weather_data
        (city_id, timestamp, temperature, humidity, pressure, wind_speed, condition)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            city_id,
            data["timestamp"],
            data["temperature"],
            data["humidity"],
            data["pressure"],
            data["wind_speed"],
            data["condition"]
        ))

    conn.commit()
    conn.close()
