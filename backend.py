from dotenv import load_dotenv
import requests
import os


load_dotenv()

api_key = os.getenv("WEATHER_API_KEY")

def get_data(place, forecasted_days=None, kind=None):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={api_key}"
    response = requests.get(url)
    data = response.json()
    filtered_data = data["list"]
    num_values = 8 * forecasted_days
    filtered_data = filtered_data[:num_values]

    if kind == "Temperature":
        filtered_data = [i["main"]["temp"] for i in filtered_data]
    elif kind == "Sky":
        filtered_data = [i["weather"][0]["main"] for i in filtered_data]
    return filtered_data

if __name__ == "__main__":
    print(get_data(place="Tokyo", forecasted_days=3, kind="Temperature"))