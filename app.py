import requests
from flask import Flask, jsonify, request
import os
import json
import redis
from dotenv import load_dotenv
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_limiter.errors import RateLimitExceeded

load_dotenv()

RATE_LIMIT =os.getenv("RATE_LIMIT", "2 per minute")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

app = Flask(__name__)

limiter = Limiter(
    get_remote_address,
    storage_uri=REDIS_URL,
    app=app
)

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

CACHE_EXPIRATION = 60 * 60 * 12

@app.route("/weather")
@limiter.limit(RATE_LIMIT)
def weather():
    city = request.args.get("city")

    if not city:
        return jsonify({"error": "Please provide a city"}), 400
    
    cache_key = f"weather:{city.lower()}"

    cached_data = redis_client.get(cache_key)
    if cached_data:
        return jsonify({
            **json.loads(cached_data),
            "source": "cache"
        })
    
    url = (
        "https://weather.visualcrossing.com/"
        "VisualCrossingWebServices/rest/services/timeline/"
        f"{city}?unitGroup=metric&key={WEATHER_API_KEY}&contentType=json"
    )

    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        return jsonify({"error": "Weather service unavailable"}), 503
    
    data = response.json()

    weather_data = {
        "city": city,
        "temperature": data["currentConditions"]["temp"],
        "description": data["currentConditions"]["conditions"]
    }

    redis_client.setex(
        cache_key,
        CACHE_EXPIRATION,
        json.dumps(weather_data)
    )
    
    return jsonify({
        **weather_data,
        "source": "api"
    })

@app.errorhandler(RateLimitExceeded)
def handle_rate_limit(e):
    return jsonify({
        "error": "Too many requests",
        "message": "You have exceeded the rate limit. Please try again later."
    }), 429

if __name__ == "__main__":
    app.run(debug=False)  