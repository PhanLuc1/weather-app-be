from flask import Blueprint, request, jsonify
from app.services.location_service import LocationService
from app.services.weather_service import WeatherService

daily_bp = Blueprint("weather_daily", __name__)
loc = LocationService()
weather = WeatherService()


@daily_bp.get("/weather/daily")
def weather_daily():
    city = request.args.get("city")
    days = int(request.args.get("days", 7))

    if not city:
        return jsonify({"success": False, "error": "Missing 'city'"}), 400

    try:
        coords = loc.forward(city)
        w = weather.fetch(coords["lat"], coords["lon"], days, 0, coords["timezone"])

        return jsonify({
            "success": True,
            "city": coords["city"],
            "coord": {"lat": coords["lat"], "lon": coords["lon"]},
            "daily": w["daily"]
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400
