# Task 2: Build the weather collector
# collector.py:
"""
Using the corrected weather.py from Task 1 as an import, create a new Python file called collector.py 
with three functions that collect weather for a list of cities, merge results into a historical log, 
and report basic statistics.
"""

>>>>>>> a762f38 (Update weather project files)
import json
import os
from datetime import datetime, timezone
#from zoneinfo import ZoneInfo # (Fixing multiple time zones and daylight saving)

from weather import get_weather

# This function fetches weather data for a list of cities and returns the results as a list of dictionaries.
def fetch_all_cities(cities):
    results = []
    for city in cities:
        name = city.get("name", "<unknown>")
        try:
            weather_data = get_weather(city["lat"], city["lon"])
            if weather_data is None:
                print(f"No weather data for {name}")
                continue
            results.append({
                "city": name,
                "fetched_at": datetime.now(timezone.utc).isoformat(),
                #"fetched_at": datetime.now(ZoneInfo("Australia/Melbourne")).isoformat(), # Aus current time 
                "weather": {
                    "temperature": weather_data["temperature"],
                    "windspeed": weather_data["windspeed"],
                    "winddirection": weather_data["winddirection"],
                    "weathercode": weather_data["weathercode"],
                    "time": weather_data["time"],
                },
            })
        except Exception as err:
            print(f"Failed to fetch {name}: {type(err).__name__}: {err}")
    return results

# helper function to open the file
def _load_log(log_path):
    try:
        with open(log_path, encoding="utf-8") as f:
            log = json.load(f)
    except FileNotFoundError:
        return []
    if not isinstance(log, list):
        raise ValueError(f"{log_path} must contain a JSON list")
    return log

# This function updates the log file with new weather data. It reads the existing log from the specified file,
# appends the new results, and writes the updated log back to the file. If the log file does not exist or cannot be read, it initializes an empty log.
def update_log(log_path, new_results):
    log = _load_log(log_path)
    log.extend(new_results)

    # create temporary filename to avoid leaving 
    # a partially written log file if something goes wrong (import os)
    tmp_path = log_path + ".tmp" 
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2, ensure_ascii=False)
    os.replace(tmp_path, log_path)

# This function summarizes the weather log by calculating total records, tracked cities, latest fetch timestamp, and average temperature.
def summarise_log(log_path):
    log = _load_log(log_path)
    if not log:
        return {"total_records": 0, "cities_tracked": [],
                "latest_fetch": None, "avg_temperature": None}

    temps = [e["weather"]["temperature"] for e in log
             if isinstance(e.get("weather", {}).get("temperature"), (int, float))]
    
    latest = max(e["fetched_at"] for e in log)  # same UTC format, so string max is safe

    # latest_dt = max(datetime.fromisoformat(e["fetched_at"]) for e in log)
    # latest = latest_dt.astimezone(ZoneInfo("Australia/Melbourne")).isoformat()
    
    return {
        "total_records": len(log),
        "cities_tracked": sorted({e["city"] for e in log}),
        "latest_fetch": latest,
        "avg_temperature": round(sum(temps) / len(temps), 2) if temps else None,
    }

if __name__ == "__main__":
    cities = [
        {"name": "Sydney",    "lat": -33.87, "lon": 151.21},
        {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
    ]
 
    results = fetch_all_cities(cities)
    print(f"Fetched {len(results)} of {len(cities)} cities.")

    # with open("weather_log.json", "w") as file:
    #     json.dump(results, file, indent=2)

    update_log("weather_log.json", results)
    print("Log updated: weather_log.json")

    print(json.dumps(summarise_log("weather_log.json"), indent=2)) 

