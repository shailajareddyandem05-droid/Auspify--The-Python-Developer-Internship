
import requests


# Get the latitude and longitude of the entered city
def find_city(city_name):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    city_data = response.json()

    if not city_data.get("results"):
        return None

    return city_data["results"][0]


# Fetch the latest available weather information
def fetch_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "auto"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    return response.json()


# Convert weather codes into readable descriptions
def get_weather_condition(code):
    conditions = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Foggy",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Heavy Drizzle",
        61: "Light Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Light Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Moderate Rain Showers",
        82: "Heavy Rain Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Hail",
        99: "Thunderstorm with Heavy Hail"
    }

    return conditions.get(code, "Weather condition unavailable")


# Display the weather details in the terminal
def show_weather(city, weather_data):
    current = weather_data["current"]

    print("\n====================================")
    print("        WEATHER INFORMATION")
    print("====================================")

    print(f"City: {city['name']}")
    print(f"Country: {city.get('country', 'Unknown')}")
    print(f"Temperature: {current['temperature_2m']} °C")
    print(f"Feels Like: {current['apparent_temperature']} °C")

    condition = get_weather_condition(current["weather_code"])
    print(f"Weather Condition: {condition}")

    print(f"Humidity: {current['relative_humidity_2m']}%")
    print(f"Wind Speed: {current['wind_speed_10m']} km/h")
    print(f"Last Updated: {current['time']}")

    print("====================================")


# Main function of the application
def main():
    print("====================================")
    print("       WEATHER INFORMATION APP")
    print("====================================")

    while True:
        city_name = input("\nEnter city name (or type exit): ").strip()

        if city_name.lower() == "exit":
            print("\nThank you for using Weather App!")
            break

        if not city_name:
            print("Please enter a city name.")
            continue

        try:
            city = find_city(city_name)

            if city is None:
                print("City not found. Please try another city.")
                continue

            weather_data = fetch_weather(
                city["latitude"],
                city["longitude"]
            )

            show_weather(city, weather_data)

        except requests.exceptions.Timeout:
            print("The request took too long. Please try again.")

        except requests.exceptions.ConnectionError:
            print("Unable to connect. Please check your internet.")

        except requests.exceptions.HTTPError:
            print("The weather service returned an error.")

        except requests.exceptions.RequestException as error:
            print(f"Unable to fetch weather information: {error}")

        except (KeyError, ValueError):
            print("Received unexpected weather data. Please try again.")


if __name__ == "__main__":
    main()
