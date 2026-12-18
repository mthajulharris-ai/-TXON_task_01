# TXON Week 03 - Live Weather & Currency Fetcher via Public API

A Python console application that retrieves current weather information and converts currencies using free public REST APIs.

## Features

- Search for a city and display current temperature, feels-like temperature, humidity, weather condition, wind speed, and precipitation.
- Convert an amount between supported currencies.
- Send HTTP GET requests with Python's `requests` library.
- Parse JSON API responses.
- Handle invalid city names, invalid currency pairs, timeouts, connection errors, HTTP errors, and invalid responses.
- Save successful and failed lookup attempts to a local log file.

## Technologies

- Python 3
- Requests
- REST APIs
- JSON
- File handling

## Public APIs

- Weather and geocoding: [Open-Meteo](https://open-meteo.com/)
- Currency exchange rates: [Frankfurter](https://frankfurter.dev/)

No API key is required for the endpoints used in this project. Open-Meteo's free API is intended for non-commercial use. Frankfurter provides reference exchange rates; these may not match bank or card-provider rates.

## Project structure

```text
TXON_task_03/
│
├── main.py
├── requirements.txt
├── README.md
└── logs/
    └── lookup_history.txt
```

The `logs/lookup_history.txt` file is created automatically when the first lookup is attempted.

## Installation

1. Install Python 3.
2. Open a terminal in the project folder.
3. Install the dependency:

```bash
python -m pip install -r requirements.txt
```

## Run the application

```bash
python main.py
```

## Usage

Choose an option from the menu:

1. Check weather - enter a city name, for example `Chennai`.
2. Convert currency - enter an amount and 3-letter currency codes, for example `100`, `USD`, `INR`.
3. Exit - close the application.

## Error handling

The application handles:
- Empty city and currency inputs
- City names that cannot be found
- Unsupported or invalid currency pairs
- Network timeouts
- Internet connection failures
- HTTP error status codes
- Unexpected or invalid API responses

## Note

Weather information is returned by Open-Meteo. Currency rates are reference rates supplied by Frankfurter and are updated according to the provider's publication schedule. They are not guaranteed real-time trading or bank rates.
