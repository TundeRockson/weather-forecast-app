import streamlit as st
import plotly.express as px
from backend import get_data

# Build the main UI elements for the app
st.title("Upcoming Weather Forecast")

# Text input where the user types a city/place
place = st.text_input("Place: ")

# Slider to control how many forecast days to pull
days = st.slider(
    "Forecast Days",
    min_value=1,
    max_value=5,
    help="Select the number of forecasted days"
)

# Dropdown to let the user choose what kind of data to view
options = st.selectbox(
    "Select data view",
    ("Temperature", "Sky")
)

# Dynamic subheader so the UI reflects the user's selections
st.subheader(f"{options} for the next {days} days in {place}")


# Only run the data logic if the user entered a place
if place:
    
    try:
        # Fetch the filtered forecast data from the backend helper
        filtered_data = get_data(place, days)

        # ----- TEMPERATURE VIEW -----
        if options == "Temperature":
            # Extract temperatures from the API response
            # Divide by 10 to convert to Celsius for display
            temperatures = [i["main"]["temp"] / 10 for i in filtered_data]

            # Extract the forecast timestamps for the x-axis
            dates = [i["dt_txt"] for i in filtered_data]

            # Build a line chart using Plotly Express
            figure = px.line(
                x=dates,
                y=temperatures,
                labels={
                    "x": "Date",
                    "y": "Temperature (C)"
                }
            )
            
            # Render the interactive chart in Streamlit
            st.plotly_chart(figure)
            

        # ----- SKY CONDITION VIEW -----
        if options == "Sky":
            # Pull the main sky condition and dates (e.g., Clouds, Rain, Clear)
            sky_conditions = [
                i["weather"][0]["main"] for i in filtered_data
            ]
            dates = [i["dt_txt"] for i in filtered_data]

            # Map each sky condition to its corresponding image file
            # Images are expected to live in weather_images/
            img_paths = [
                "weather_images/" + i.lower() + ".png"
                for i in sky_conditions
            ]

            # Display the weather icons in the app
            st.image(img_paths, width=115, caption=dates)

    # If the API response structure isn't what is expected
    # (usually because the location is invalid), handle it
    except KeyError:
        st.write("That location doesn't exist")