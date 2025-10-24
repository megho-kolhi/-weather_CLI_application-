import requests
import json

API_KEY = "6d2921ab0a009a13a665c415745f9f7b"  # Your OpenWeatherMap API key

city = input("Enter city name: ")

# Make request to weather API
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
response = requests.get(url)
data = response.json()

# Get details from API response
city_name = data["name"]
temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
description = data["weather"][0]["description"]

# Print weather
print("City:", city_name)
print("Temperature:", temperature, "°C")
print("Humidity:", humidity, "%")
print("Condition:", description)

# Save to file
with open("weather_data.json", "w") as file:
    json.dump(data, file)

print("Weather data saved to weather_data.json")
