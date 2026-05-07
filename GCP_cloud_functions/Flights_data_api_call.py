import pysqlite3
import sys
sys.modules["sqlite3"] = pysqlite3

import functions_framework
import pandas as pd
import requests
from datetime import datetime
import pytz
sys.modules["sqlite3"] = pysqlite3
from Cities_keys import api_pw, cloudpass, cloud_ip
from datetime import date, timedelta

@functions_framework.http
def get_flight_airport(request):
    schema_cloud = "Gans_cities"
    host_cloud = cloud_ip
    user_cloud = "root"
    password_cloud = cloudpass
    port_cloud = 3306
    connection_string_cloud = f'mysql+pymysql://{user_cloud}:{password_cloud}@{host_cloud}:{port_cloud}/{schema_cloud}'

    
    airports = pd.read_sql('airports', con=connection_string_cloud)
    codes = airports['icao']

    headers_flight = {
	"x-rapidapi-key": api_pw,
	"x-rapidapi-host": "aerodatabox.p.rapidapi.com",
	"Content-Type": "application/json"
    }

    # DataFrame to store results
    all_flights = []

    #get tomorrow
    tomorrow = date.today() + timedelta(days=1)
    tomorrow_str = tomorrow.strftime('%Y-%m-%d')

    for code in codes:
      for time_slot in [{'start':'00:00','end':'11:59'},{'start':'12:00','end':'23:59'}]:
        # Construct the URL with the latitude and longitude

        url = f"https://aerodatabox.p.rapidapi.com/flights/airports/icao/{code}/{tomorrow_str}T{time_slot['start']}/{tomorrow_str}T{time_slot['end']}"
        querystring_flight = {"withLeg":"false","direction":"Arrival","withCancelled":"false","withCodeshared":"false","withCargo":"false","withPrivate":"false","withLocation":"false"}
        # Make the API request
        response_flight = requests.get(url, headers=headers_flight, params=querystring_flight)

        if response_flight.status_code == 200:
            data_flight = response_flight.json()
            flights = pd.json_normalize(data_flight.get('arrivals', []))
            flights["icao"] = code
            all_flights.append(flights)
        else:
          print('There is error. HTTP status code: ',response_flight.status_code, 'Code:', code)

    flights_df = pd.concat(all_flights, ignore_index=True)
    flights_df = pd.DataFrame(flights_df)
    flights_to_sql = flights_df[['number', 'icao', 'movement.scheduledTime.utc', 'movement.airport.icao']]
    flights_to_sql = flights_to_sql.rename(columns={'movement.scheduledTime.utc':'arrival_time', 'movement.airport.icao': 'departure_airport'})
    flights_to_sql['arrival_time'] = pd.to_datetime(flights_to_sql['arrival_time'])
    flights_to_sql.to_sql("flights", con=connection_string_cloud, if_exists="append", index=False)

    return 'data has been updated!'