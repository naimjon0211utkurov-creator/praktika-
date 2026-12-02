
import requests
import json

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 41.2995,
    "longitude": 69.2401,
    "current": "temperature_2m,wind_speed_10m",
    "wind_speed_unit": "ms"
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()

    temperature = data["current"]["temperature_2m"]
    wind_speed = data["current"]["wind_speed_10m"]

    print(f"Сейчас в Ташкенте: {temperature}°C, ветер {wind_speed} м/с")

    with open("weather.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

else:
    print("Ошибка! Код ответа:", response.status_code)
