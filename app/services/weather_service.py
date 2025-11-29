from app.utils.http import http_get
from app.utils.normalizer import safe


class WeatherService:
    BASE = "https://api.open-meteo.com/v1/forecast"

    DAILY_FIELDS = ",".join([
        "temperature_2m_max", "temperature_2m_min", "weathercode",
        "precipitation_sum", "rain_sum", "showers_sum", "snowfall_sum",
        "windspeed_10m_max", "uv_index_max", "uv_index_clear_sky_max",
        "sunrise", "sunset"
    ])

    HOURLY_FIELDS = ",".join([
        "temperature_2m", "apparent_temperature", "weathercode",
        "precipitation", "rain", "showers", "snowfall",
        "cloudcover", "cloudcover_low", "cloudcover_mid", "cloudcover_high",
        "relativehumidity_2m", "dewpoint_2m",
        "pressure_msl", "surface_pressure", "visibility",
        "windspeed_10m", "windgusts_10m",
        "uv_index", "uv_index_clear_sky"
    ])

    def fetch(self, lat, lon, days, hours, timezone):
        params = {
            "latitude": lat,
            "longitude": lon,
            "timezone": timezone,
            "daily": self.DAILY_FIELDS,
            "hourly": self.HOURLY_FIELDS,
            "forecast_days": days
        }

        raw = http_get(self.BASE, params)
        return self.normalize(raw, hours)

    def normalize(self, raw, hours):
        daily_raw = raw.get("daily", {})
        hourly_raw = raw.get("hourly", {})

        # DAILY
        daily = []
        for i, date in enumerate(daily_raw.get("time", [])):
            daily.append({
                "date": date,
                "min": safe(daily_raw.get("temperature_2m_min"), i),
                "max": safe(daily_raw.get("temperature_2m_max"), i),
                "weathercode": safe(daily_raw.get("weathercode"), i),
                "precip": safe(daily_raw.get("precipitation_sum"), i),
                "rain": safe(daily_raw.get("rain_sum"), i),
                "showers": safe(daily_raw.get("showers_sum"), i),
                "snowfall": safe(daily_raw.get("snowfall_sum"), i),
                "wind": safe(daily_raw.get("windspeed_10m_max"), i),
                "uv": safe(daily_raw.get("uv_index_max"), i),
                "uv_clear": safe(daily_raw.get("uv_index_clear_sky_max"), i),
                "sunrise": safe(daily_raw.get("sunrise"), i),
                "sunset": safe(daily_raw.get("sunset"), i),
            })

        # HOURLY
        hourly = []
        for i, t in enumerate(hourly_raw.get("time", [])[:hours]):
            hourly.append({
                "time": t,
                "temp": safe(hourly_raw.get("temperature_2m"), i),
                "feels_like": safe(hourly_raw.get("apparent_temperature"), i),
                "weathercode": safe(hourly_raw.get("weathercode"), i),
                "precip": safe(hourly_raw.get("precipitation"), i),
                "cloud": safe(hourly_raw.get("cloudcover"), i),
                "humidity": safe(hourly_raw.get("relativehumidity_2m"), i),
                "dew": safe(hourly_raw.get("dewpoint_2m"), i),
                "pressure": safe(hourly_raw.get("pressure_msl"), i),
                "visibility": safe(hourly_raw.get("visibility"), i),
                "wind": safe(hourly_raw.get("windspeed_10m"), i),
                "gust": safe(hourly_raw.get("windgusts_10m"), i),
                "uv": safe(hourly_raw.get("uv_index"), i),
            })

        return {"daily": daily, "hourly": hourly}
