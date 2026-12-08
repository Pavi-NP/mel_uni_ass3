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


