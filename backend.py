from dotenv import load_dotenv
import requests
import os


# Load environment variables from the .env file
# This allows the API key to be stored securely instead of hardcoding it
load_dotenv()

# Read the weather API key from environment variables
api_key = os.getenv("WEATHER_API_KEY")


def get_data(place, forecasted_days=None):
    # Build the OpenWeather forecast URL using the provided place
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={api_key}"

    # Send a GET request to the weather API
    response = requests.get(url)

    # Convert the API response to a Python dictionary
    data = response.json()

    # The forecast data lives inside the "list" field
    filtered_data = data["list"]

    # Each day contains 8 forecast entries (3-hour intervals)
    # Multiply days by 8 to get the number of records to keep
    num_values = 8 * forecasted_days

    # Slice the list to only include the requested number of days
    filtered_data = filtered_data[:num_values]

    return filtered_data


# Simple test block so the function can be run directly
# This will not execute when the file is imported elsewhere
if __name__ == "__main__":
    print(get_data(place="Tokyo", forecasted_days=3))