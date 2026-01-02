# Weather API 

A simple and production-ready Weather API built with Flask that fetches real-time weather data from a third-party API, caches responses using Redis, and enforces rate limiting.

---

## Features

- Fetches real weather data from Visual Crossing API
- Redis caching with expiration (12 hours)
- Redis-backed rate limiting
- Environment variable configuration
- Clean JSON error responses

---

## Tech Stack

- Python
- Flask
- Redis
- Flask-Limiter
- Requests
- python-dotenv

---

## Installation

1. Clone the repository
2. Create and activate virtual environment
3. Install dependencies
4. Create a .env file to store the api key, redis connection and ratelimit

---
## Running the App
Make sure Redis is running:
```bash
redis-server
```
Start the Flask server:
```bash
python app.py
```
Server runs at:
```bash
http://127.0.0.1:5000
```
---
### API Endpoint
GET /weather

Query Parameters

- city (required)

Example
```bash
http://127.0.0.1:5000/weather?city=lagos
```
Response
```bash
{
  "city": "lagos",
  "temperature": 28,
  "description": "Partially cloudy",
  "source": "api"
}
```
### Rate Limiting

Requests are limited per IP.
If exceeded, the API returns:
```bash
{
  "error": "Too many requests",
  "message": "You have exceeded the rate limit. Please try again later."
}
```
---
### Notes

- Cached responses are returned instantly

- Cache expires after 12 hours

- Rate limits are configurable via .env

---

## Author

**Oreee**  
Backend Developer  
Email: oredelight@gmail.com
