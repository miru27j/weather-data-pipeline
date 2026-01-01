import sqlite3

DB_NAME = "database/weather_data.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def setup_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cities (
        city_id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_name TEXT UNIQUE,
        country TEXT,
        latitude REAL,
        longitude REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather_data (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_id INTEGER,
        timestamp TEXT,
        temperature REAL,
        humidity INTEGER,
        pressure INTEGER,
        wind_speed REAL,
        condition TEXT,
        FOREIGN KEY(city_id) REFERENCES cities(city_id)
    )
    """)

    conn.commit()
    conn.close()
