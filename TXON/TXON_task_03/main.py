from pathlib import Path
import requests
from datetime import datetime


# Public APIs used:
# Open-Meteo: https://open-meteo.com/
# Frankfurter: https://frankfurter.dev/

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
CURRENCY_URL = "https://api.frankfurter.dev/v2/rate"

TIMEOUT = 10
LOG_FILE = Path(__file__).parent / "logs" / "lookup_history.txt"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Freezing light drizzle",
    57: "Freezing dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Freezing light rain",
    67: "Freezing heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def save_log(message):
    """Append a lookup result to the local history file."""
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as file:
            timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
            file.write(f"[{timestamp}] {message}\n")
    except OSError as error:
        print(f"Warning: Could not save lookup history: {error}")


def get_weather(city):
    """Find a city and retrieve its current weather from Open-Meteo."""
    try:
        geo_response = requests.get(
            GEOCODING_URL,
            params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=TIMEOUT,
        )
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        results = geo_data.get("results", [])
        if not results:
            print(f"\nCity '{city}' was not found. Check the spelling and try again.")
            save_log(f"WEATHER FAILED | city={city} | reason=city not found")
            return

        place = results[0]
        latitude = place["latitude"]
        longitude = place["longitude"]
        city_name = place["name"]
        country = place.get("country", "Unknown country")

        weather_response = requests.get(
            WEATHER_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,relative_humidity_2m,apparent_temperature,"
                    "is_day,precipitation,weather_code,wind_speed_10m"
                ),
                "timezone": "auto",
                "forecast_days": 1,
            },
            timeout=TIMEOUT,
        )
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data.get("current")
        if not current:
            print("Weather information is currently unavailable for this location.")
            save_log(f"WEATHER FAILED | city={city_name} | reason=no current data")
            return

        code = current.get("weather_code")
        condition = WEATHER_CODES.get(code, f"Unknown weather code ({code})")

        print("\n" + "=" * 45)
        print(f"WEATHER REPORT: {city_name}, {country}")
        print("=" * 45)
        print(f"Time              : {current.get('time', 'N/A')}")
        print(f"Condition         : {condition}")
        print(f"Temperature       : {current.get('temperature_2m', 'N/A')} °C")
        print(f"Feels like        : {current.get('apparent_temperature', 'N/A')} °C")
        print(f"Humidity          : {current.get('relative_humidity_2m', 'N/A')} %")
        print(f"Wind speed        : {current.get('wind_speed_10m', 'N/A')} km/h")
        print(f"Precipitation     : {current.get('precipitation', 'N/A')} mm")
        print("=" * 45)

        save_log(
            f"WEATHER SUCCESS | city={city_name}, country={country} | "
            f"temperature={current.get('temperature_2m')} C | "
            f"humidity={current.get('relative_humidity_2m')}%"
        )

    except requests.exceptions.Timeout:
        print("\nThe weather service took too long to respond. Please try again.")
        save_log(f"WEATHER FAILED | city={city} | reason=timeout")
    except requests.exceptions.HTTPError as error:
        print(f"\nWeather API returned an HTTP error: {error}")
        save_log(f"WEATHER FAILED | city={city} | reason=HTTP error: {error}")
    except requests.exceptions.ConnectionError:
        print("\nCould not connect to the weather service. Check your internet connection.")
        save_log(f"WEATHER FAILED | city={city} | reason=connection error")
    except requests.exceptions.RequestException as error:
        print(f"\nWeather request failed: {error}")
        save_log(f"WEATHER FAILED | city={city} | reason=request error: {error}")
    except (ValueError, KeyError) as error:
        print(f"\nCould not read the weather API response: {error}")
        save_log(f"WEATHER FAILED | city={city} | reason=invalid response: {error}")


def get_currency_conversion(amount, base_currency, target_currency):
    """Convert an amount using the latest available Frankfurter reference rate."""
    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()

    if len(base_currency) != 3 or not base_currency.isalpha():
        print("Invalid source currency code. Use a 3-letter code such as USD or INR.")
        return

    if len(target_currency) != 3 or not target_currency.isalpha():
        print("Invalid target currency code. Use a 3-letter code such as INR or EUR.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    if base_currency == target_currency:
        print(f"\n{amount:.2f} {base_currency} = {amount:.2f} {target_currency}")
        save_log(
            f"CURRENCY SUCCESS | {amount:.2f} {base_currency} to "
            f"{target_currency} | rate=1"
        )
        return

    try:
        url = f"{CURRENCY_URL}/{base_currency}/{target_currency}"
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()

        rate = float(data["rate"])
        converted_amount = amount * rate
        rate_date = data.get("date", "Date not provided")

        print("\n" + "=" * 45)
        print("CURRENCY CONVERSION")
        print("=" * 45)
        print(f"From              : {amount:.2f} {base_currency}")
        print(f"Exchange rate     : 1 {base_currency} = {rate:.6f} {target_currency}")
        print(f"Converted amount  : {converted_amount:.2f} {target_currency}")
        print(f"Rate date         : {rate_date}")
        print("=" * 45)
        print("Note: These are reference exchange rates, not guaranteed bank rates.")

        save_log(
            f"CURRENCY SUCCESS | {amount:.2f} {base_currency} to "
            f"{target_currency} | rate={rate} | result={converted_amount:.2f} "
            f"{target_currency} | date={rate_date}"
        )

    except requests.exceptions.Timeout:
        print("\nThe currency service took too long to respond. Please try again.")
        save_log(
            f"CURRENCY FAILED | {base_currency} to {target_currency} | reason=timeout"
        )
    except requests.exceptions.HTTPError as error:
        print(
            "\nCurrency pair was not accepted by the API. "
            "Check that both 3-letter currency codes are supported."
        )
        print(f"API details: {error}")
        save_log(
            f"CURRENCY FAILED | {base_currency} to {target_currency} | "
            f"reason=HTTP error: {error}"
        )
    except requests.exceptions.ConnectionError:
        print("\nCould not connect to the currency service. Check your internet connection.")
        save_log(
            f"CURRENCY FAILED | {base_currency} to {target_currency} | "
            "reason=connection error"
        )
    except requests.exceptions.RequestException as error:
        print(f"\nCurrency request failed: {error}")
        save_log(
            f"CURRENCY FAILED | {base_currency} to {target_currency} | "
            f"reason=request error: {error}"
        )
    except (ValueError, KeyError, TypeError) as error:
        print(f"\nCould not read the currency API response: {error}")
        save_log(
            f"CURRENCY FAILED | {base_currency} to {target_currency} | "
            f"reason=invalid response: {error}"
        )


def read_amount():
    """Read and validate a positive numeric amount."""
    try:
        amount = float(input("Enter amount: ").strip())
        if amount <= 0:
            print("Amount must be greater than zero.")
            return None
        return amount
    except ValueError:
        print("Please enter a valid number, for example 100 or 25.50.")
        return None


def main():
    print("=" * 45)
    print(" LIVE WEATHER & CURRENCY FETCHER")
    print("=" * 45)

    while True:
        print("\nMAIN MENU")
        print("1. Check weather")
        print("2. Convert currency")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            city = input("Enter city name: ").strip()
            if not city:
                print("City name cannot be empty.")
                continue
            get_weather(city)

        elif choice == "2":
            amount = read_amount()
            if amount is None:
                continue

            base_currency = input("From currency (example USD): ").strip()
            target_currency = input("To currency (example INR): ").strip()

            if not base_currency or not target_currency:
                print("Currency codes cannot be empty.")
                continue

            get_currency_conversion(amount, base_currency, target_currency)

        elif choice == "3":
            print("\nThank you for using the Weather & Currency Fetcher!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
