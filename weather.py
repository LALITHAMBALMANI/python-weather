from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()

def get_current_weather(city="Kansas city"):

    request_url = f'https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_KEY")}&q={city}&units=metrics'

    weather_data = requests.get(request_url).json()

    return weather_data

if __name__ == "__main__":
    print("\n*** get current weather condition ***\n")
    city=input("\n please enter a city: \n")
    if not bool(city.strip()):
        city="Kansas City"
    weather_data= get_current_weather(city)
    print("\n")
    pprint(weather_data)
