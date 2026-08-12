from airflow.sdk import dag, task
from pendulum import datetime


@dag(
    dag_id="hello_weather",
    start_date=datetime(2026, 8, 12),
    schedule="@daily",
    catchup=False,
)
def hello_weather():

    @task
    def say_hello():
        print("Airflow is working!")

    say_hello()


hello_weather()