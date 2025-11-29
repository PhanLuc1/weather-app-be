from flask import Blueprint, request, jsonify
from app.services.location_service import LocationService

location_bp = Blueprint("location", __name__)
loc = LocationService()


@location_bp.get("/location")
def forward():
    city = request.args.get("city")
    if not city:
        return jsonify({"success": False, "error": "Missing 'city'"}), 400

    try:
        data = loc.forward(city)
        return jsonify({"success": True, **data})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@location_bp.get("/location/reverse")
def reverse():
    try:
        lat = float(request.args["lat"])
        lon = float(request.args["lon"])
    except:
        return jsonify({"success": False, "error": "Invalid or missing lat/lon"}), 400

    try:
        data = loc.reverse(lat, lon)
        return jsonify({"success": True, **data})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400
