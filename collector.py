# Note: weather.py contains the original (buggy) code
# Replace the contents of weather.py with your debugged code
# before attempting this task

import json
from datetime import datetime, timezone, timedelta

from weather import get_weather

def fetch_all_cities(cities):
    """
    Collect weather information about each city in the cities list and return the whole batch as a list.
    List of dicts:
    { 
      "city": "Sydney", 
      "fetched_at": "2026-05-24T05:05:52.172700+00:00", 
      "weather": { 
        "temperature": 18.4, 
        "windspeed": 12.3, 
        "winddirection": 180, 
        "weathercode": 3, 
        "time": "2026-05-24T14:00" 
      } 
    } 
    """
    results = []

    for city in cities:
        try:
            weather_data = get_weather(city["lat"], city["lon"])
            if weather_data is None:
                print(f'No weather data for {city["name"]}')
                continue
            results. append({
                "city": city["name"],
                "fetched_at": datetime.now(timezone(timedelta(hours=11))).isoformat(), # Aus current time 
                "weather": weather_data,
            })
        except Exception as err:
            print(f'Error from the API: {err}')
    return results

def update_log(log_path, new_results):

# Example test

if __name__ == "__main__":
    cities = [
        {"name": "Sydney",    "lat": -33.87, "lon": 151.21},
        {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
    ]
 
    results = fetch_all_cities(cities)
    print(f"Fetched {len(results)} of {len(cities)} cities.")

    update_log("weather_log.json", results)
    print("Log updated: weather_log.json")

    print(json.dumps(summarise_log("weather_log.json"), indent=2)) 




# # Note: weather.py contains the original (buggy) code
# # Replace the contents of weather.py with your debugged code
# # before attempting this task

# import json
# from datetime import datetime, timezone

# from weather import get_weather

# # Your code here

# # Example test

# if __name__ == "__main__":
#     cities = [
#         {"name": "Sydney",    "lat": -33.87, "lon": 151.21},
#         {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
#     ]
 
#     results = fetch_all_cities(cities)
#     print(f"Fetched {len(results)} of {len(cities)} cities.")
 
#     update_log("weather_log.json", results)
#     print("Log updated: weather_log.json")
 
#     print(json.dumps(summarise_log("weather_log.json"), indent=2))
