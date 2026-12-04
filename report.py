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
def generate_report(log_path, output_path):

    with open("weathercodes.json") as f:
        WEATHER_CODES = {int(k): v for k, v in json.load(f).items()}
    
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
            f"<td>{wtr.get('description')}</td>"
            "     <tr>" 
        )

    # Assign multiple string HTML as python variable
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <title> WEATHER REPORT</title>
</head>
<body>
    <h1> Weather Report </h1>
    <p class="generated">Generated: {generated}</p>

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
        <tbody>

    </table>

</body>
</<html>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
if __name__ == "__main__":
    generate_report("weather_log.json", "weather_report.html")

    print("Report written to weather_report.html")
