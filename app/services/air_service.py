from app.utils.http import http_get
from app.utils.normalizer import safe


class AirService:
    BASE = "https://air-quality-api.open-meteo.com/v1/air-quality"

    def fetch(self, lat, lon, hours):
        params = {
            "latitude": lat,
            "longitude": lon,
            "forecast_hours": hours,
            "hourly": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone,us_aqi"
        }

        raw = http_get(self.BASE, params)
        h = raw.get("hourly", {})

        result = []
        for i, t in enumerate(h.get("time", [])[:hours]):
            result.append({
                "time": t,
                "aqi": safe(h.get("us_aqi"), i),
                "pm10": safe(h.get("pm10"), i),
                "pm25": safe(h.get("pm2_5"), i),
                "co": safe(h.get("carbon_monoxide"), i),
                "no2": safe(h.get("nitrogen_dioxide"), i),
                "so2": safe(h.get("sulphur_dioxide"), i),
                "o3": safe(h.get("ozone"), i)
            })

        return result
