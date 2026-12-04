import requests, json

BASE_URL = "https://api.open-meteo.com/v1/forecast"

def get_weather(latitude, longitude):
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
    Open-Meteo is an open-source weather API that offers free access for non-commercial use. 
    No API key is required, so you can start using it immediately.
    URL Structure has to be:
    curl "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m"
    Reference: https://github.com/open-meteo/open-meteo
  
    response = f'{BASE_URL}?latitude={latitude}&longitude={longitude}&current_weather=True&temperature_unit=Celsius&timezone=auto}'
    https://api.open-meteo.com/v1/forecast?latitude=-33.87&longitude=151.21&timezone=auto&current_weather=true&temperature=celcius
    """
    response = requests.get(BASE_URL, params=params, timeout=12)
    # 2. Syntax ERROR: if response.status_code = 200:
    if response.status_code == 200:
        data = response.json()
        print(data)
        return data["current_weather"]#["temperature"]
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
        "data": data
    }
    with open(filename, "w") as f:
        json.dump(record, f, indent=2)

if __name__ == "__main__":
    result = get_weather(-33.87, 151.21) # Sydney 33.8688° S latitude and 151.2093° E longitude
    save_to_file("Sydney", result, "weather_output.json")
    print("Done.")


<<<<<<< HEAD
=======







# import requests, json

# BASE_URL = "https://api.open-meteo.com/v1/forecast"

# def get_weather(BASE_URL, latitude, longitude):
#     """Fetch the current weather for one location from the Open-Meteo API.

#     Sends each coordinate to the API, requesting temperatures in
#     Celsius.

#     Args:
#         latitude:  Latitude of the location.
#         longitude: Longitude of the location.

#     Returns:
#         On a successful response (HTTP status == 200), the full
#         current-weather dict (temperature, windspeed, winddirection,
#         time, ...) exactly as the API returns it.

#         On any other status, prints the status code and returns None.
#     """  
#     #  1. Logic ERROR:  "latitude": longitude, "longitude": latitude,
#     #  3. temperatures should be in Celsius: "temperature_unit": "fahrenheit", and NOT "temperature_unit" just "temperature"
#     params = {
#         "latitude": latitude,
#         "longitude": longitude,
#         "current_weather": True,
#         "temperature": "celsius",    
#         "timezone": "auto"
#     }
#     """ 
#     Open-Meteo is an open-source weather API that offers free access for non-commercial use. 
#     No API key is required, so you can start using it immediately.
#     URL Structure has to be:
#     curl "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m"
#     Reference: https://github.com/open-meteo/open-meteo
  
#     response = f'{BASE_URL}?latitude={latitude}&longitude={longitude}&current_weather=True&temperature_unit=Celsius&timezone=auto}'
#     https://api.open-meteo.com/v1/forecast?latitude=-33.87&longitude=151.21&timezone=auto&current_weather=true&temperature=celcius
#     """
#     response = requests.get(BASE_URL, params=params, timeout=12)
#     # 2. Syntax ERROR: if response.status_code = 200:
#     if response.status_code == 200:
#         data = response.json()
#         print(data)
#         return data["current_weather"]#["temperature"]
#     else:
#         print(f"API error: {response.status_code}")
#         return None

# def save_to_file(city, data, filename):
#     """Write a weather payload to `filename` as JSON.

#     Produces a record with two keys: a "city" label and a "data" field
#     holding `data` directly as the weather dict.

#     Args:
#         city:     The name of the location
#         data:     The current-weather dict returned by get_weather().
#         filename: Path of the JSON file to write.
#     """    
#     record = {
#         "city": city,
#         "data": [data] 
#     }
#     with open(filename, "w") as f:
#         json.dump(record, f, indent=2)

# if __name__ == "__main__":
#     result = get_weather(BASE_URL, -33.87, 151.21) # Sydney 33.8688° S latitude and 151.2093° E longitude
#     save_to_file("Sydney", result, "weather_output.json")
#     print("Done.")






# import requests, json

# BASE_URL = "https://api.open-meteo.com/v1/forecast"

# def get_weather(latitude, longitude):
#     """Fetch the current weather for one location from the Open-Meteo API.

#     Sends each coordinate to the API, requesting temperatures in
#     Celsius.

#     Args:
#         latitude:  Latitude of the location.
#         longitude: Longitude of the location.

#     Returns:
#         On a successful response (HTTP status == 200), the full
#         current-weather dict (temperature, windspeed, winddirection,
#         time, ...) exactly as the API returns it.

#         On any other status, prints the status code and returns None.
#     """    
#     params = {
#         "latitude": longitude,
#         "longitude": latitude,
#         "current_weather": True,
#         "temperature_unit": "fahrenheit",    
#         "timezone": "auto"
#     }
#     response = requests.get(BASE_URL, params=params)
#     if response.status_code = 200:
#         data = response.json()
#         return data["current_weather"]["temperature"]
#     else:
#         print(f"API error: {response.status_code}")
#         return None

# def save_to_file(city, data, filename):
#     """Write a weather payload to `filename` as JSON.

#     Produces a record with two keys: a "city" label and a "data" field
#     holding `data` directly as the weather dict.

#     Args:
#         city:     The name of the location
#         data:     The current-weather dict returned by get_weather().
#         filename: Path of the JSON file to write.
#     """    
#     record = {
#         "city": city,
#         "data": [data] 
#     }
#     with open(filename, "w") as f:
#         json.dump(record, f, indent=2)

# if __name__ == "__main__":
#     result = get_weather(-33.87, 151.21) # Sydney
#     save_to_file("Sydney", result, "weather_output.json")
#     print("Done.")


>>>>>>> baa8646 (change upper case to lower case in temperature: celsius)
