import json
from datetime import datetime, timezone, timedelta
from html import escape
"""
The HTML page must include: 
    - A page heading with the report generation timestamp
    - A summary section (total records, cities tracked, date range)
    - A table listing every log entry – city, timestamp, temperature (°C), windspeed (km/h), 
        and weathercode description. 
"""
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}

CSS = """
body { font-family: Arial, sans-serif; margin: 2rem auto; max-width: 900px; padding: 0 1rem; color: #222; }
h1 { font-size: 1.6rem; margin-bottom: 0.25rem; }
.generated { color: #666; margin-top: 0; }
.meltime{ font-size: 0.8rem; margin-bottom: 0.25rem;color: #827c7c; }
.summary { background: #f2f6fa; border-left: 4px solid #3b82c4; padding: 0.75rem 1rem; margin: 1.5rem 0; }
.summary p { margin: 0.3rem 0; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #ccc; padding: 0.5rem 0.75rem; text-align: left; }
th { background: #3b82c4; color: #fff; }
tr:nth-child(even) { background: #f9f9f9; }
td.num { text-align: right; }
"""

def generate_report(log_path, output_path):
    # with open("weathercodes.json") as f:
    # WEATHER_CODES = {int(k): v for k, v in json.load(f).items()}
    # A page heading with the report generation timestamp
    generated = datetime.now(timezone(timedelta(hours=11))).isoformat() # Aus Sydney-Melbourne time during daylight saving
    #print(WEATHER_CODES, generated)
    with open(log_path,"r") as file:
        log = json.load(file)
    '''
    A summary section (total records, cities tracked, date range)
    '''
    records = len(log)
    cities = sorted({e['city'] for e in log})
    stamps = [datetime.fromisoformat(e["fetched_at"]) for e in log]
    date_range = f"{min(stamps).date()} to {max(stamps).date()}"
    '''
    A table listing every log entry – city, timestamp, temperature (°C), 
    windspeed (km/h), and weathercode description. 
    '''
    rows = []
    for en in log:
        wtr = en.get("weather", {})
        code = wtr.get("weathercode")
        description = WEATHER_CODES.get(code)
        rows.append(
            "     <tr>"       
            f"<td>{str(en['city'])}</td>"
            f"<td>{en['fetched_at']}</td>"
            f"<td>{wtr.get('temperature')}</td>"
            f"<td>{wtr.get('windspeed')}</td>"
            f"<td>{escape(WEATHER_CODES.get(code, f'Unknown ({code})'))}</td>"
            "     </tr>" 
        )
    # Assign multiple string HTML as python variable
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <title> WEATHER REPORT</title>
    <style>{CSS}</style>
</head>
<body>
    <h1> Weather Report </h1>
    <p class="generated">Generated: {generated}</p>
    <p class="meltime"> (Australian Eastern Daylight Time - AEDT).</p>
    <div class="summary">
        <h2>Summary</h2>
        <p>Total records: {records}</p>
        <p> Cities defined: {escape(",".join(cities))}</p>
        <p>Date range: {date_range}</p>
    </div>
    <table>
        <thead>
            <tr><th>City</th><th>Timestamp</th><th>Temperature</th><th>Windspeed (km/h)</th><th>Weather</th></tr>
        </thead>
        <tbody>
{chr(10).join(rows)}
        </tbody>
    </table>
</body>
</html>
"""

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    generate_report("weather_log.json", "weather_report.html")
    print("Report written: weather_report.html")



