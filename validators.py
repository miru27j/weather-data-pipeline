def validate_weather(data):
    if data["temperature"] < -50 or data["temperature"] > 60:
        return False
    if not (0 <= data["humidity"] <= 100):
        return False
    return True
