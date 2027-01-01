An automated weather calendar that retrieves daily weather forecasts from Open-Meteo, converts them into iCalendar (.ics) events using Python, and publishes the calendar through GitHub.

The calendar can be subscribed to in Mozilla Thunderbird and automatically refreshed to display updated weather forecasts.

Features:

1) Retrieves weather forecasts using the free Open-Meteo API.

2) Generates an iCalendar (.ics) file compatible with Thunderbird.

3) Provides a daily weather forecast for the next 7 days.

4) Displays daily weather conditions, minimum and maximum temperatures, precipitation, probability of precipitation, and maximum wind speed.

5) Uses stable event identifiers to update existing calendar events instead of creating duplicates.

6) Automatically updates the calendar every 6 hours using GitHub Actions.

7) Supports manual updates through GitHub Actions.

8) Does not require an API key or additional Python packages.

Project Structure:
weather-calendar/
│
├── .github/
│   └── workflows/
│       └── update-weather.yml
│
├── weather_calendar.py
├── weather.ics
└── README.md

Files:

- weather_calendar.py : Python script that retrieves weather data and generates the calendar.

- weather.ics : Generated iCalendar file containing daily weather events.

- update-weather.yml : GitHub Actions workflow responsible for automatic updates.

- README.md : Project documentation.

Weather Data Source:

Weather information is retrieved from the Open-Meteo Weather Forecast API.

The script requests the following daily parameters:

- Weather condition (WMO weather code).

- Minimum temperature (°C).

- Maximum temperature (°C).

- Minimum relative humidity (%).

- Maximum relative humidity (%).

- Total precipitation (mm).

- Maximum precipitation probability (%).

- Maximum wind speed (km/h).

Configuration:

The location and forecast settings can be modified directly in weather_calendar.py.

LATITUDE = 56.8389
LONGITUDE = 60.6057

LOCATION_NAME = "Ekaterinburg"

TIMEZONE = "Asia/Yekaterinburg"

FORECAST_DAYS = 7

OUTPUT_FILE = "weather.ics"

Change the latitude, longitude, location name, and timezone to retrieve weather information for another location.

Running Locally:

Requirements

- Python 3.10 or later.

- Internet connection.

- No additional Python packages are required.

Instructions:

1) Clone or download this repository.

2) Open a terminal in the project directory.

3) Execute
The script retrieves the latest forecast and generates or updates weather.ics.

Automatic Updates with GitHub Actions:

The repository includes a GitHub Actions workflow: .github/workflows/update-weather.yml

The workflow:

1) Runs automatically every 6 hours.

2) Checks out the repository.

3) Sets up Python.

4) Executes weather_calendar.py.

5) Commits and pushes the updated weather.ics file when changes are detected.

Manual Updates:

To manually update the calendar:

1) Open the repository on GitHub.

2) Navigate to the Actions tab.

3) Select Update Weather Calendar.

4) Click Run workflow.

Integrating with Mozilla Thunderbird:

The generated weather.ics file can be added to Thunderbird as a subscribed network calendar.

Instructions:

1) Open Mozilla Thunderbird.

2) Navigate to the Calendar section.

3) Create a new calendar.

4) Select On the Network.

5) Enter the public URL of the weather.ics file.

The URL follows this format:
https://raw.githubusercontent.com/Sadek96RUS/Weather_Calendar/refs/heads/main/weather.ics

Thunderbird can periodically retrieve the updated calendar from GitHub.

Updating the Forecast:

There are two independent update processes:

GitHub Actions: Retrieves new weather information and regenerates the .ics file every 6 hours.

Thunderbird: Refreshes the subscribed calendar to retrieve the latest published version.

The calendar uses stable event UIDs, allowing Thunderbird to recognize updated events rather than treating every forecast update as a new event.

Limitations

1) Forecast availability depends on the Open-Meteo API.

2) GitHub Actions scheduled executions may occasionally be delayed.

3) Thunderbird refresh timing depends on its calendar subscription settings and caching.

4) The calendar provides daily forecasts rather than hourly weather information.

License:

This project is available for personal and educational use. Weather data is provided by Open-Meteo and is subject to its applicable terms of use.

Weather Calendar for Thunderbird
Powered by Python, Open-Meteo, GitHub Actions, and Mozilla Thunderbird.
