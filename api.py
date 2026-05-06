from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests
import pandas as pd
from typing import Dict, Any

app = FastAPI(title="Weather API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_URL = "https://api.open-meteo.com/v1/forecast"

def fetch_weather(lat: float, lon: float) -> Dict[str, Any]:
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation_probability,wind_speed_10m",
        "current_weather": "true",
        "timezone": "auto"
    }
    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

@app.get("/api/weather")
def get_weather(lat: float = 28.6139, lon: float = 77.2090):
    try:
        raw_data = fetch_weather(lat, lon)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
    current = raw_data.get('current_weather', {})
    hourly = raw_data.get('hourly', {})
    
    # Process for charting
    times = hourly.get('time', [])[:48] # Next 48 hours
    temps = hourly.get('temperature_2m', [])[:48]
    rain = hourly.get('precipitation_probability', [])[:48]
    wind = hourly.get('wind_speed_10m', [])[:48]
    
    chart_data = []
    alerts = []
    
    max_temp = max(temps[:24]) if temps else 0
    max_rain = max(rain[:24]) if rain else 0
    max_wind = max(wind[:24]) if wind else 0
    
    if max_temp >= 35.0:
        alerts.append({"severity": "CRITICAL", "code": "HEATWAVE", "message": f"High temp expected: {max_temp}°C"})
    if max_rain >= 50.0:
        alerts.append({"severity": "WARNING", "code": "STORM", "message": f"High chance of rain: {max_rain}%"})
    if max_wind >= 20.0:
        alerts.append({"severity": "WARNING", "code": "HIGH_WIND", "message": f"Strong winds expected: {max_wind} km/h"})
        
    for i in range(len(times)):
        chart_data.append({
            "time": times[i][11:16], # Extract HH:MM
            "temperature_2m": temps[i],
            "precipitation_probability": rain[i],
            "wind_speed_10m": wind[i]
        })
        
    return {
        "current": current,
        "chart_data": chart_data,
        "alerts": alerts
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
