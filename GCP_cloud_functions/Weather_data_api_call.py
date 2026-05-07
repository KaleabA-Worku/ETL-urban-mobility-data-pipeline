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

@functions_framework.http
def get_city_weather(request):
    schema_cloud = "Gans_cities"
    host_cloud = cloud_ip
    user_cloud = "root"
    password_cloud = cloudpass
    port_cloud = 3306
    connection_string_cloud = f'mysql+pymysql://{user_cloud}:{password_cloud}@{host_cloud}:{port_cloud}/{schema_cloud}'

    cities = pd.read_sql('cities', con=connection_string_cloud)
#for city, lat, lon in zip(cities, latitudes, longitudes):
    data_for_df = {'city_id': [], 'City':[], 'Forecast_time':[], 'Temprature':[], 'Humidity':[], 'Rain':[], 'Snow':[], 'Time_retrieved':[]}
    for _, city in cities.iterrows():
        lat = city['Latitude']
        lon = city['Longitude']
        city_id = city['city_id']
        API_key = api_pw

    # for i in range(len(latitudes)):
    #     lat = latitudes[i]
    #     lon = longitudes[i]
    #     city = cities[i]
    #     API_key = api_pw
        
        api_endpoint = f'https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={API_key}&units=metric'

        response = requests.get(api_endpoint)
        weather_data = response.json()

        for time_slot in weather_data['list']:
            data_for_df['city_id'].append(city['city_id'])
            data_for_df['City'].append(city['City'])
            data_for_df['Forecast_time'].append(time_slot['dt_txt'])
            data_for_df['Temprature'].append(time_slot['main']['temp'])
            data_for_df['Humidity'].append(time_slot['main']['humidity'])
            data_for_df['Rain'].append(time_slot['rain']['3h'] if 'rain' in time_slot else 0)
            data_for_df['Snow'].append(time_slot.get('snow', {}).get('3h', 0))
            data_for_df['Time_retrieved'].append(datetime.now(pytz.timezone('Europe/Berlin')).strftime('%Y-%m-%d %H:%M:%S'))
    
    weather_df = pd.DataFrame(data_for_df)
    weather_df['Temprature'] = pd.to_numeric(weather_df['Temprature'])
    weather_df['Time_retrieved'] = pd.to_datetime(weather_df['Time_retrieved'])
    weather_df.to_sql("weather", con=connection_string_cloud, if_exists="append", index=False)

    return 'data has been updated!'
