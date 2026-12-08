#Task:1: Debug the weather fetcher
# weather.py contains the original (buggy) code corrected in this file.  
# The code has been modified to fix the bugs and errors.

import requests, json
 
BASE_URL = "https://api.open-meteo.com/v1/forecast"

# weathercodes (for Task 3) from:
# https://open-meteo.com/en/docs#api_documentation
def get_weather(latitude, longitude): # No need of BASE_URL as a parameter, it is already defined as a global variable
    """Fetch the current weather for one location from the Open-Meteo API.

    Sends each coordinate to the API, requesting temperatures in
    Celsius.

    Args:
        latitude:  Latitude of the location.
        longitude: Longitude of the location.

    Returns:
        On a successful response (HTTP status == 200), the full
        current-weather dict (temperature, windspeed, winddirection,
        time, ...) exactly as the API returns it.

        On any other status, prints the status code and returns None.
    """  
    #  1. Logic ERROR:  "latitude": longitude, "longitude": latitude,
    #  3. temperatures should be in Celsius: "temperature_unit": "fahrenheit", and NOT "temperature_unit" just "temperature"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True,
        "temperature": "celsius",    
        "timezone": "auto"
    }
    """ 
    4. API error: 400
    Open-Meteo is an open-source weather API that offers free access for non-commercial use. 
    No API key is required, so you can start using it immediately.
    URL Structure has to be:
    curl "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m"
    Reference: https://github.com/open-meteo/open-meteo
  
    response = f'{BASE_URL}?latitude={latitude}&longitude={longitude}&current_weather=True&temperature_unit=Celsius&timezone=auto}'
    https://api.open-meteo.com/v1/forecast?latitude=-33.87&longitude=151.21&timezone=auto&current_weather=true&temperature=celcius
    """
    response = requests.get(BASE_URL, params=params, timeout=12) # 7. timeout=12 to avoid waiting too long for a response 
    # 2. Syntax ERROR: if response.status_code = 200:
    if response.status_code == 200:
        data = response.json()
        print(data)
        return data["current_weather"]# 6. Return the full dictionary not just temperature ( Need as an input of task 2 - Notice after reading task 2)
    else:
        print(f"API error: {response.status_code}")
        return None

def save_to_file(city, data, filename):
    """Write a weather payload to `filename` as JSON.

    Produces a record with two keys: a "city" label and a "data" field
    holding `data` directly as the weather dict.

    Args:
        city:     The name of the location
        data:     The current-weather dict returned by get_weather().
        filename: Path of the JSON file to write.
    """    
    record = {
        "city": city,
        "data": data  # 5. "data": [data] to "data": data, we are getting dictionary directly, not a list. (this will simplify the data handling logic)
    }
    with open(filename, "w") as f:
        json.dump(record, f, indent=2)

if __name__ == "__main__":
    result = get_weather(-33.87, 151.21) # Sydney 33.8688° S latitude and 151.2093° E longitude
    save_to_file("Sydney", result, "weather_output.json")
    print("Done.")

