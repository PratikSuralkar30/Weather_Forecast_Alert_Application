import requests
import json
import datetime
import os
import pandas as pd
import matplotlib.pyplot as plt

# SETUP DIRECTORIES
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)

# CONFIGURATION
# We use Open-Meteo API as it does not require an API key and is great for students.
BASE_URL = "https://api.open-meteo.com/v1/forecast"

# Default Coordinates for demonstration (New Delhi)
DEFAULT_LAT = 28.6139
DEFAULT_LON = 77.2090

# RULE ENGINE FOR ALERTS
def check_alerts(forecast_df):
    """
    Evaluates the upcoming 24 hours of weather data against threshold rules.
    """
    alerts = []
    
    # Get the next 24 hours of data
    next_24h = forecast_df.head(24)
    
    # Rule 1: High Temperature Alert
    max_temp = next_24h['temperature_2m'].max()
    if max_temp >= 35.0:
        alerts.append({
            "severity": "CRITICAL",
            "code": "HEATWAVE",
            "message": f"High temperature expected: {max_temp}°C in the next 24 hours."
        })
        
    # Rule 2: Rain/Storm Alert
    max_rain_prob = next_24h['precipitation_probability'].max()
    if max_rain_prob >= 50.0:
        alerts.append({
            "severity": "WARNING",
            "code": "RAIN_STORM",
            "message": f"High chance of rain/storm: {max_rain_prob}% probability."
        })
        
    # Rule 3: High Wind Alert
    max_wind = next_24h['wind_speed_10m'].max()
    if max_wind >= 20.0: # km/h
        alerts.append({
            "severity": "WARNING",
            "code": "HIGH_WIND",
            "message": f"Strong winds expected: {max_wind} km/h."
        })

    return alerts

# ==========================================
# CORE PIPELINE
# ==========================================
def fetch_weather_data(lat, lon):
    """Fetches real-time data from Open-Meteo API."""
    print(f"\n📡 Fetching live data for coordinates: {lat}, {lon}...")
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation_probability,wind_speed_10m",
        "current_weather": "true",
        "timezone": "auto"
    }
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status() # Raise exception for bad status codes (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ API Request Failed: {e}")
        return None

def process_data(raw_data):
    """Parses JSON into a Pandas DataFrame."""
    print("⚙️ Processing JSON data...")
    
    current = raw_data.get('current_weather', {})
    print(f"\n🌡️  CURRENT WEATHER:")
    print(f"Temperature: {current.get('temperature')}°C")
    print(f"Wind Speed: {current.get('windspeed')} km/h")
    
    # Parse hourly forecast
    hourly = raw_data.get('hourly', {})
    times = hourly.get('time', [])
    temps = hourly.get('temperature_2m', [])
    humidity = hourly.get('relative_humidity_2m', [])
    precip_prob = hourly.get('precipitation_probability', [])
    wind = hourly.get('wind_speed_10m', [])
    
    # Create DataFrame
    df = pd.DataFrame({
        "time": pd.to_datetime(times),
        "temperature_2m": temps,
        "relative_humidity_2m": humidity,
        "precipitation_probability": precip_prob,
        "wind_speed_10m": wind
    })
    
    # Filter for times starting from NOW
    now_local = pd.Timestamp.now().tz_localize(None)
    # The API returns time in local timezone based on "timezone=auto"
    # To keep it simple, we just take the first 48 hours returned
    
    return df

def generate_reports(df):
    """Generates CSV and Matplotlib charts."""
    print("\n📝 Generating reports...")
    
    # 1. Save CSV
    csv_path = "outputs/forecast_report.csv"
    df.head(24).to_csv(csv_path, index=False)
    print(f"✅ Saved 24h forecast to: {csv_path}")
    
    # 2. Generate Matplotlib Chart
    plt.figure(figsize=(10, 5))
    next_24h = df.head(24)
    plt.plot(next_24h['time'], next_24h['temperature_2m'], marker='o', color='red', label='Temp (°C)')
    plt.fill_between(next_24h['time'], next_24h['temperature_2m'], alpha=0.2, color='orange')
    plt.title("24-Hour Temperature Forecast")
    plt.xlabel("Time")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    
    chart_path = "images/temperature_forecast.png"
    plt.savefig(chart_path)
    print(f"✅ Saved temperature chart to: {chart_path}")

# ==========================================
# SIMULATION MODE
# ==========================================
def run_simulation():
    """Generates mock extreme data to test the alerting logic safely."""
    print("\n--- 🧪 VIRTUAL SIMULATION MODE ---")
    print("Generating mock extreme weather data to test Rule Engine...\n")
    
    base_time = pd.Timestamp.now()
    times = [base_time + pd.Timedelta(hours=i) for i in range(24)]
    
    # Create an extreme heat and storm scenario
    temps = [32 + (i if i < 10 else 20 - i) for i in range(24)] # Peaks at 41 C
    precip_prob = [0]*10 + [80, 90, 100, 60] + [0]*10
    wind = [10]*15 + [45, 50, 20] + [10]*6
    
    mock_df = pd.DataFrame({
        "time": times,
        "temperature_2m": temps,
        "relative_humidity_2m": [50]*24,
        "precipitation_probability": precip_prob,
        "wind_speed_10m": wind
    })
    
    print("📊 Simulated Data Sample (Next 5 hours):")
    print(mock_df[['time', 'temperature_2m', 'precipitation_probability']].head())
    
    print("\n🔍 Evaluating Alerts...")
    alerts = check_alerts(mock_df)
    display_alerts(alerts)
    
    generate_reports(mock_df)

def display_alerts(alerts):
    if alerts:
        print(f"\n🚨 TRIGGERED ALERTS ({len(alerts)}):")
        for alert in alerts:
            print(f"[{alert['severity']}] {alert['code']}: {alert['message']}")
    else:
        print("\n🟢 Clear skies! No alerts triggered.")

# ==========================================
# MAIN EXECUTION
# ==========================================
def main():
    print("========================================")
    print("⛅ WEATHER FORECAST & ALERT SYSTEM ⛅")
    print("========================================")
    print("1. Live API Mode (Fetch real data)")
    print("2. Virtual Simulation (Test extreme weather logic)")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice == '2':
        run_simulation()
    elif choice == '1':
        print("\nUsing default coordinates (New Delhi: Lat 28.61, Lon 77.20)")
        # For a full version, use python's input() to ask user for lat/lon or city mapping
        raw_data = fetch_weather_data(DEFAULT_LAT, DEFAULT_LON)
        if raw_data:
            df = process_data(raw_data)
            alerts = check_alerts(df)
            display_alerts(alerts)
            generate_reports(df)
    else:
        print("❌ Invalid choice. Exiting.")

if __name__ == "__main__":
    main()
