import requests
import os
import time
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Cache weather results for 5 minutes
weather_cache = {}


def get_weather(city):

    city = city.strip()

    if not city:
        print("Please enter a city name.")
        return

    # Check cache
    if city.lower() in weather_cache:
        saved_time, saved_data = weather_cache[city.lower()]

        if time.time() - saved_time < 300:
            display_weather(saved_data)
            return

    parameters = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=parameters,
            timeout=10
        )

        if response.status_code == 404:
            print("City not found. Please check the spelling.")
            return

        response.raise_for_status()

        data = response.json()

        weather_cache[city.lower()] = (time.time(), data)

        display_weather(data)

    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")

    except requests.exceptions.HTTPError:
        print("Weather API error:", response.status_code)
        if response.status_code == 401:
            print("Check your API key or wait for activation.")

    except requests.exceptions.RequestException:
        print("Network error. Check your internet connection.")

    except ValueError:
        print("Unable to read the weather data.")


def display_weather(data):

    city = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]

    print("\n========== WEATHER REPORT ==========")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
    print("Forecast:", description.capitalize())
    print("====================================")


def main():

    if not API_KEY:
        print("API key missing! Add API_KEY to your .env file.")
        return

    while True:

        print("\n========== WEATHER APP ==========")
        print("1. Check Weather")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            city = input("Enter city name: ")
            get_weather(city)

        elif choice == "2":
            print("Thank you for using Weather App!")
            break

        else:
            print("Invalid choice! Select 1 or 2.")


if __name__ == "__main__":
    main()