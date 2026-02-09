from fastapi import FastAPI
import requests
from typing import Optional

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/ip/{ip}")
async def get_ip_info(ip: str):
    # Query ip-api.com for precise geolocation data (city-level)
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "success":
                return {
                    "ip": ip,
                    "country": data.get("country", "Unknown"),
                    "city": data.get("city", "Unknown"),
                    "latitude": data.get("lat", 0),
                    "longitude": data.get("lon", 0)
                }
            else:
                return {"error": "Failed to geolocate IP"}
        else:
             return {"error": f"Upstream API error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Failed to fetch data: {str(e)}"}
