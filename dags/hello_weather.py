from airflow.sdk import dag, task
from pendulum import datetime
import requests


@dag(
    dag_id="weather_pipeline",
    start_date=datetime(2026, 8, 14),
    schedule="@daily",
    catchup=False,
)
def weather_pipeline():

    @task
    def extract_weather():

        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": 20.00,
            "longitude": 73.78,
            "current": "temperature_2m,relative_humidity_2m,weather_code",
            "timezone": "Asia/Kolkata",
        }

        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        print("Temperature:", data["current"]["temperature_2m"])
        print("Humidity:", data["current"]["relative_humidity_2m"])
        print("Weather code:", data["current"]["weather_code"])

        return data

    extract_weather()


weather_pipeline()