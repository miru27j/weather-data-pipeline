import os

def health_check():
    return {
        "database_exists": os.path.exists("database/weather_data.db"),
        "logs_present": os.path.exists("logs/pipeline.log"),
        "status": "RUNNING"
    }
