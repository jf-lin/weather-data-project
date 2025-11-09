import requests
api_key = "a5fe9d82a9417e2a7388dfe2fde75ac4"
api_url= f"http://api.weatherstack.com/current?access_key={api_key}&query=New York"

def fetch_data():
    print("Fetching weather data from Weatherstack API ...")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully.")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise

# fetch_data()

# def mock_fetch_data():
#     return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-10-05 00:28', 'localtime_epoch': 1759624080, 'utc_offset': '-4.0'}, 'current': {'observation_time': '04:28 AM', 'temperature': 20, 'weather_code': 113, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0008_clear_sky_night.png'], 'weather_descriptions': ['Clear '], 'astro': {'sunrise': '06:57 AM', 'sunset': '06:31 PM', 'moonrise': '05:44 PM', 'moonset': '04:58 AM', 'moon_phase': 'Waxing Gibbous', 'moon_illumination': 94}, 'air_quality': {'co': '292.85', 'no2': '48.45', 'o3': '35', 'so2': '12.55', 'pm2_5': '25.75', 'pm10': '25.75', 'us-epa-index': '2', 'gb-defra-index': '2'}, 'wind_speed': 5, 'wind_degree': 274, 'wind_dir': 'W', 'pressure': 1024, 'precip': 0, 'humidity': 73, 'cloudcover': 0, 'feelslike': 20, 'uv_index': 0, 'visibility': 16, 'is_day': 'no'}}
