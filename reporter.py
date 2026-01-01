from database import get_connection

def generate_report():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT c.city_name, AVG(w.temperature)
    FROM weather_data w
    JOIN cities c ON w.city_id = c.city_id
    GROUP BY c.city_name
    """)

    with open("reports/daily_report.txt", "w") as f:
        for row in cursor.fetchall():
            f.write(f"{row[0]} Avg Temp: {round(row[1],2)}°C\n")

    conn.close()
