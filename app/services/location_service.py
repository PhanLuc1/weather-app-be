from functools import lru_cache
from app.utils.http import http_get


class LocationService:
    BASE = "https://geocoding-api.open-meteo.com/v1"

    @lru_cache(maxsize=256)
    def forward(self, query: str):
        data = http_get(f"{self.BASE}/search", {
            "name": query, "count": 1, "language": "en"
        })

        if not data.get("results"):
            raise ValueError("City not found")

        c = data["results"][0]
        return {
            "city": c["name"],
            "lat": c["latitude"],
            "lon": c["longitude"],
            "timezone": c.get("timezone", "UTC")
        }

    def reverse(self, lat, lon):
        url = "https://nominatim.openstreetmap.org/reverse"

        data = http_get(url, {
            "lat": lat,
            "lon": lon,
            "format": "json",
            "zoom": 10,
            "addressdetails": 1
        })

        name = data.get("address", {}).get("city") \
            or data.get("address", {}).get("town") \
            or data.get("address", {}).get("village") \
            or data.get("address", {}).get("state") \
            or "Unknown"

        return {
            "city": name,
            "timezone": data.get("timezone", "UTC")
        }
