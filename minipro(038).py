import requests
from plyer import notification

def get_coordinates(city):
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    response = requests.get(geo_url).json()
    if response.get("results"):
        lat = response["results"][0]["latitude"]
        lon = response["results"][0]["longitude"]
        return lat, lon
    else:
        raise ValueError("City not found")

def get_weather(lat, lon):
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(weather_url).json()
    return response["current_weather"]

def show_notification(city, weather):
    temp = weather["temperature"]
    wind = weather["windspeed"]
    notification.notify(
        title=f"Weather Update for {city}",
        message=f"Temperature: {temp}°C\nWind Speed: {wind} km/h",
        timeout=10
    )

if __name__ == "__main__":
    city = input("Enter your city name: ")
    try:
        lat, lon = get_coordinates(city)
        weather = get_weather(lat, lon)
        show_notification(city, weather)
    except Exception as e:
        print(f"Error: {e}")
