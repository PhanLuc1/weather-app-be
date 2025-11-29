from flask import Blueprint, request, jsonify
from app.services.location_service import LocationService
from app.services.air_service import AirService

aq_bp = Blueprint("air_quality", __name__)

loc = LocationService()
air = AirService()


@aq_bp.get("/air-quality")
def air_quality():
    city = request.args.get("city")
    hours = int(request.args.get("hours", 48))

    if not city:
        return jsonify({"success": False, "error": "Missing 'city'"}), 400

    try:
        coords = loc.forward(city)
        aqi = air.fetch(coords["lat"], coords["lon"], hours)

        return jsonify({
            "success": True,
            "city": coords["city"],
            "coord": {"lat": coords["lat"], "lon": coords["lon"]},
            "air_quality": aqi
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400
