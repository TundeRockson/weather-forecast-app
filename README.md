# Weather Forecast App

A simple interactive weather dashboard built with Streamlit, Plotly, and
the OpenWeather API.\
This app allows users to search for a location and view the upcoming
weather forecast either as a temperature chart or sky condition icons.

------------------------------------------------------------------------

## Features

-   Search weather by location\
-   Select forecast range (1--5 days)\
-   Toggle between:
    -   Temperature trend (interactive Plotly chart)\
    -   Sky conditions (weather icons)\
-   Clean Streamlit interface\
-   Environment-based API key management

------------------------------------------------------------------------

## Project Structure

    weather-forecast-app/
    │
    ├── main.py              # Streamlit frontend
    ├── backend.py           # API data retrieval logic
    ├── weather_images/      # Weather condition icons
    ├── .env                 # Environment variables (not committed)
    └── README.md

------------------------------------------------------------------------

## Requirements

Install dependencies:

``` bash
pip install streamlit plotly requests python-dotenv
```

------------------------------------------------------------------------

## Environment Setup

Create a `.env` file in the project root:

``` env
WEATHER_API_KEY=your_api_key_here
```

Get a free API key from:\
https://openweathermap.org/api

------------------------------------------------------------------------

## How to Run

From the project directory:

``` bash
streamlit run main.py
```

The app will open automatically in your browser.

------------------------------------------------------------------------

## How It Works

**Frontend (Streamlit)**\
- Collects user input (place, days, view type)\
- Displays either a temperature chart or sky images

**Backend**\
- Calls the OpenWeather 5-day forecast API\
- Filters results based on selected number of days\
- Returns structured data to the frontend

### Data Notes

-   OpenWeather provides forecasts in 3-hour intervals\
-   Each day contains 8 records\
-   Temperature is scaled in the app for Celsius display

------------------------------------------------------------------------

## Weather Icons

The app expects images inside:

    weather_images/

File naming must match the lowercase sky condition, for example:

    clear.png
    clouds.png
    rain.png
    snow.png

------------------------------------------------------------------------

## Known Limitations

-   Location validation depends on API response\
-   Temperature conversion is simplified\
-   No caching implemented yet\
-   Limited to 5-day forecast window

------------------------------------------------------------------------

## Possible Improvements

-   Add caching with `st.cache_data`\
-   Improve temperature unit handling\
-   Add loading spinner\
-   Add error handling for network failures\
-   Deploy to Streamlit Cloud\
-   Add map visualization\
-   Add hourly view toggle

------------------------------------------------------------------------

## Author

Built as part of a hands-on Python and Streamlit learning project
focused on:

-   API integration\
-   Interactive dashboards\
-   Clean separation of frontend and backend logic
