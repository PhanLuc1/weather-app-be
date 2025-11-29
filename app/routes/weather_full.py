from flask import Blueprint, request, jsonify
from app.services.location_service import LocationService
from app.services.weather_service import WeatherService
from app.services.air_service import AirService

weather_full_bp = Blueprint("weather_full", __name__)

loc = LocationService()
weather = WeatherService()
air = AirService()


@weather_full_bp.get("/weather/full")
def weather_full():
    city = request.args.get("city")
    days = int(request.args.get("days", 7))
    hours = int(request.args.get("hours", 48))

    if not city:
        return jsonify({"success": False, "error": "Missing 'city'"}), 400

    try:
        coords = loc.forward(city)

        w = weather.fetch(coords["lat"], coords["lon"], days, hours, coords["timezone"])
        aqi = air.fetch(coords["lat"], coords["lon"], hours)

        return jsonify({
            "success": True,
            "city": coords["city"],
            "coord": {"lat": coords["lat"], "lon": coords["lon"]},
            "daily": w["daily"],
            "hourly": w["hourly"],
            "air_quality": aqi
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400
