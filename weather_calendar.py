import json
import urllib.parse
import urllib.request
from datetime import datetime, date, timedelta, timezone
from pathlib import Path
import hashlib


# ==========================================
# CONFIGURATION: CHANGE THESE SETTINGS
# ==========================================

LATITUDE = 56.8389
LONGITUDE = 60.6057

LOCATION_NAME = "Ekaterinburg"

TIMEZONE = "Asia/Yekaterinburg"

FORECAST_DAYS = 7

OUTPUT_FILE = "weather.ics"


# ==========================================
# WEATHER CONDITIONS
# WMO weather interpretation codes
# ==========================================

WEATHER_CODES = {
    0: "☀️ Clear sky",
    1: "🌤️ Mainly clear",
    2: "⛅ Partly cloudy",
    3: "☁️ Overcast",
    45: "🌫️ Fog",
    48: "🌫️ Depositing rime fog",
    51: "🌦️ Light drizzle",
    53: "🌦️ Moderate drizzle",
    55: "🌧️ Dense drizzle",
    56: "🌧️ Freezing drizzle",
    57: "🌧️ Heavy freezing drizzle",
    61: "🌧️ Slight rain",
    63: "🌧️ Moderate rain",
    65: "🌧️ Heavy rain",
    66: "🌧️ Freezing rain",
    67: "🌧️ Heavy freezing rain",
    71: "🌨️ Slight snowfall",
    73: "🌨️ Moderate snowfall",
    75: "❄️ Heavy snowfall",
    77: "🌨️ Snow grains",
    80: "🌦️ Rain showers",
    81: "🌧️ Moderate rain showers",
    82: "🌧️ Heavy rain showers",
    85: "🌨️ Snow showers",
    86: "❄️ Heavy snow showers",
    95: "⛈️ Thunderstorm",
    96: "⛈️ Thunderstorm with hail",
    99: "⛈️ Severe thunderstorm with hail",
}


# ==========================================
# DOWNLOAD WEATHER FORECAST
# ==========================================

def get_weather():

    parameters = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "daily": (
            "weather_code,"
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_sum,"
            "precipitation_probability_max,"
            "wind_speed_10m_max,"
            "relative_humidity_2m_min,"
            "relative_humidity_2m_max"
        ),
        
        "forecast_days": FORECAST_DAYS,
        "timezone": TIMEZONE,
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
        "precipitation_unit": "mm"
    }

    url = (
        "https://api.open-meteo.com/v1/forecast?"
        + urllib.parse.urlencode(parameters)
    )

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "WeatherCalendar/1.0"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


# ==========================================
# ICALENDAR FORMATTING
# ==========================================

def escape_ical(value):

    return (
        str(value)
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def create_event(day, description, uid, timestamp):

    next_day = day + timedelta(days=1)

    event = [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{timestamp}",
        f"LAST-MODIFIED:{timestamp}",
        f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}",
        f"DTEND;VALUE=DATE:{next_day.strftime('%Y%m%d')}",
        f"SUMMARY:{escape_ical('Weather - ' + LOCATION_NAME)}",
        f"DESCRIPTION:{escape_ical(description)}",
        "TRANSP:TRANSPARENT",
        "END:VEVENT"
    ]

    return event


# ==========================================
# GENERATE WEATHER CALENDAR
# ==========================================

def generate_calendar(weather):

    daily = weather["daily"]

    today = datetime.now().date()

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%SZ"
    )

    calendar = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Weather Calendar//Open Meteo//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:Weather - {LOCATION_NAME}",
        f"X-WR-TIMEZONE:{TIMEZONE}"
    ]

    for i, date_string in enumerate(daily["time"]):

        day = date.fromisoformat(date_string)

        code = daily["weather_code"][i]

        condition = WEATHER_CODES.get(
            code, "Weather conditions unavailable"
        )

        minimum = daily["temperature_2m_min"][i]
        maximum = daily["temperature_2m_max"][i]

        precipitation = daily["precipitation_sum"][i]

        probability = daily["precipitation_probability_max"][i]

        wind = daily["wind_speed_10m_max"][i]
        humidity_min = daily["relative_humidity_2m_min"][i]
        humidity_max = daily["relative_humidity_2m_max"][i]

        description = (
            f"Location: {LOCATION_NAME}\n"
            f"Date: {date_string}\n"
            f"Conditions: {condition}\n"
            f"Minimum temperature: {minimum} °C\n"
            f"Maximum temperature: {maximum} °C\n"
            f"Minimum humidity: {humidity_min}%\n"
            f"Maximum humidity: {humidity_max}%\n"
            f"Precipitation: {precipitation} mm\n"
            f"Rain probability: {probability}%\n"
            f"Maximum wind speed: {wind} km/h\n"
            f"Source: Open-Meteo"
        )
        # Stable UID: Thunderbird can recognize
        # an updated event instead of creating duplicates.

        unique_string = (
            f"{LOCATION_NAME}-{LATITUDE}-{LONGITUDE}-{date_string}"
        )

        uid = hashlib.sha256(
            unique_string.encode("utf-8")
        ).hexdigest() + "@weather-calendar"

        calendar.extend(
            create_event(day, description, uid, timestamp)
        )

    calendar.append("END:VCALENDAR")

    # iCalendar requires CRLF line endings.

    output = "\r\n".join(calendar) + "\r\n"

    Path(OUTPUT_FILE).write_text(
        output,
        encoding="utf-8"
    )

    print(f"Calendar successfully updated: {OUTPUT_FILE}")


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    try:

        print("Downloading weather forecast...")

        weather = get_weather()

        generate_calendar(weather)

        print("Done!")

    except Exception as error:

        print("Weather calendar update failed:")
        print(error)

        raise
