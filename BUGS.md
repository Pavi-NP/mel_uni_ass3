## Errors in weather.py
After carefully reviewing the code I found the following errors: 
1. **Logic Error** on Line 23-24: The latitude and longitude values were swapped. <br> 
     &nbsp;&nbsp;&nbsp;&nbsp;"latitude": longitude, <br>
     &nbsp;&nbsp;&nbsp;&nbsp;"longitude": latitude,<br>
They should be:<br>
     &nbsp;&nbsp;&nbsp;&nbsp; "latitude": latitude, <br>
    &nbsp;&nbsp;&nbsp;&nbsp;  "longitude": longitude,

3. **Syntax Error** on line 40: The comparision used = instead of ==.
    if response.status_code = 200:
 It shoud be: 
    if response.status_code == 200:

4. **Incorrect temperature unit** on line 26: The code used fahrenhrit but has to be in Celsius.
    temperature_unit": "fahrenheit",
    temperature_unit": "celcius"

After fixing above issues, I ran the code and received a 400 API error.

4. **API error**: 400 
I checked the given URL for Open Metro API Reference webpage and followed its link to the GitHub repository
(https://github.com/open-meteo/open-meteo). 
It example curl request was there.(curl "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m")
I manually develop the link and check whether it gives the correct dictionary as the response after fetching the URL.
There I realise the parameter name "temperature_unit" has to be "temperature" 


6. "data": [data] to
    "data": data
we are getting <u>dictionary directly, not a list</u>. (this will simplify the data handling logic)

7.  return data["current_weather"] 
Not 
    return data["current_weather"]["temperature"]
Return the full dictionary not just temperature ( Need as an input of task 2 - Notice after reading task 2)

8. Better to have a timeout time as the data gets from a URL. Set **timeout=12**.

9. def get_weather(BASE_URL, latitude, longitude): in this line it takes 3 arguments but passing only result = get_weather(-33.87, 151.21) and <u>no need of passes BASE_URL here</u>.
    def get_weather(latitude, longitude):

## Developing collector.py
### fetch_all_cities(cities) function:
From city's longitude(lon) and latitude(lat) and using  Task 1 get_weather function fetch weather_data.
Append city and fetched time to the above weather_data.

Handle case where get_weather returns None:
 &nbsp;&nbsp;&nbsp;&nbsp; if weather_data is None: 

Handle any exceptions that occur during API call using:
        Try:

        except Exception as err:

### update_log(log_path, new_results) function:
If new_results is a list of records we use extend: 
        log.extend(new_result)


## File transfering error ( ed --> GitHub)
        - Finish the rebase:
            git rebase --continue
        - Remove junk files:
            git rm --cached .gitconfig .lesshst
            git rm -r --cached __pycache__
            printf "__pycache__/\n*.pyc\n.gitconfig\n.lesshst\n" >> .gitignore
            git add .gitignore
            git commit --amend --no-edit

            printf "__pycache__/\n*.pyc\n.gitconfig\n.lesshst\n" >> .gitignore --> create .gitignore file

       - Push command:
            git push origin main

## weathercodes (for Task 3) from:
https://open-meteo.com/en/docs/bom-api?hourly=weather_code#hourly_weather_variables
save as weathercode.json file
This JSON file has the keys as strings ("1": "Mainly clear") keys has to be an integer to match with the code.
To remove the quotes around the keys:
    with open("weathercodes.json") as f:
        WEATHER_CODES = {int(k): v for k, v in json.load(f).items()}


