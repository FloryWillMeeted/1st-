import requests
from abc import ABC, abstractmethod

print('1. Show 5-days forecast')
print('2. Show daily forecast')
print('3. Exit')

question = input('Do you want 1/2/3?: ')
city = input("Enter city name: ")
api_key = "a343f2cd6a3c716e0f75218f33f9e849"


# ===================== ABSTRACT SERVICE =====================
class WeatherService(ABC):
    def __init__(self, city, api_key):
        self.city = city
        self.api_key = api_key

    @abstractmethod
    def fetch_weather_data(self):
        pass


# ===================== CURRENT WEATHER =====================
class CurrentWeather(WeatherService):
    def fetch_weather_data(self):
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": self.city,
            "appid": self.api_key,
            "units": "metric"
        }

        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        return {
            "temp": data["main"]["temp"],
            "description": data["weather"][0]["description"]
        }


# ===================== 5-DAY FORECAST =====================
class ForecastWeatherService(WeatherService):
    def fetch_weather_data(self):
        url = "https://api.openweathermap.org/data/2.5/forecast"
        params = {
            "q": self.city,
            "appid": self.api_key,
            "units": "metric"
        }

        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()


# ===================== FORMATTER =====================
class WeatherFormatter(ABC):
    @abstractmethod
    def format_weather(self, data, city):
        pass


class SimpleFormatter(WeatherFormatter):
    def format_weather(self, data, city):
        print(f"{city} | {data['temp']}°C | {data['description']}")


# ===================== MAIN LOOP =====================
formatter = SimpleFormatter()

while True:
    if question == '1':
        service = ForecastWeatherService(city, api_key)
        data = service.fetch_weather_data()

        print(f"\n5-Day Weather Forecast for {city}:\n")
        printed_days = set()

        for forecast in data["list"]:
            date = forecast["dt_txt"].split(" ")[0]
            if date not in printed_days:
                temp = forecast["main"]["temp"]
                desc = forecast["weather"][0]["description"]
                print(f"{date} | {temp}°C | {desc}")
                printed_days.add(date)

    elif question == '2':
        service = CurrentWeather(city, api_key)
        data = service.fetch_weather_data()
        formatter.format_weather(data, city)

    elif question == '3':
        print("Bye mate")
        break

    else:
        print("Wrong input")
        break

