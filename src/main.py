import random

def get_sensor_data():
    temperature = random.randint(20, 80)   # in Celsius
    smoke_level = random.randint(0, 100)   # percentage
    return temperature, smoke_level

def detect_fire(temp, smoke):
    if temp > 50 and smoke > 60:
        return "🔥 Fire Detected!"
    elif temp > 40:
        return "⚠️ High Temperature Warning"
    else:
        return "✅ Safe"

if __name__ == "__main__":
    temp, smoke = get_sensor_data()
    print(f"Temperature: {temp}°C")
    print(f"Smoke Level: {smoke}%")
    print(detect_fire(temp, smoke))

# No external libraries needed
