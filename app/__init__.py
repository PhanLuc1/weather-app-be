from flask import Flask
from flask_cors import CORS
from app.config import config
from app.utils.errors import register_error_handlers


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    CORS(app)
    register_error_handlers(app)

    # ROUTES
    from app.routes.location import location_bp
    from app.routes.weather_daily import daily_bp
    from app.routes.weather_hourly import hourly_bp
    from app.routes.weather_full import weather_full_bp
    from app.routes.air_quality import aq_bp

    app.register_blueprint(location_bp, url_prefix="/api")
    app.register_blueprint(daily_bp, url_prefix="/api")
    app.register_blueprint(hourly_bp, url_prefix="/api")
    app.register_blueprint(weather_full_bp, url_prefix="/api")
    app.register_blueprint(aq_bp, url_prefix="/api")

    @app.get("/")
    def root():
        return {
            "status": "ok",
            "service": "Weather API v2",
            "routes": [
                "/api/location",
                "/api/location/reverse",
                "/api/weather/daily",
                "/api/weather/hourly",
                "/api/weather/full",
                "/api/air-quality",
            ]
        }

    return app
