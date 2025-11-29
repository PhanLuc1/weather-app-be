from flask import Blueprint, request, jsonify
from app.services.location_service import LocationService
from app.services.weather_service import WeatherService

hourly_bp = Blueprint("weather_hourly", __name__)
loc = LocationService()
weather = WeatherService()


@hourly_bp.get("/weather/hourly")
def weather_hourly():
    city = request.args.get("city")
    hours = int(request.args.get("hours", 48))

    if not city:
        return jsonify({"success": False, "error": "Missing 'city'"}), 400

    try:
        coords = loc.forward(city)

        # FIXED: forecast_days must be >= 1
        w = weather.fetch(coords["lat"], coords["lon"], 1, hours, coords["timezone"])

        return jsonify({
            "success": True,
            "city": coords["city"],
            "coord": {"lat": coords["lat"], "lon": coords["lon"]},
            "hourly": w["hourly"]
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400
