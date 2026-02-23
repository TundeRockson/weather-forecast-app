import streamlit as st
import plotly.express as px
from backend import get_data

st.title("Upcoming Weather Forecast")
place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
options = st.selectbox("Select data view", 
                        ("Temperature", "Sky"))
st.subheader(f"{options} for the next {days} days in {place}")

dates = ["2022-25-10", "2022-26-10", "2022-27-10"]
temperatures = [6, 7, 8]

get_data(place, days, options)

figure = px.line(x=dates , y=temperatures , labels={"x": "Date", 
                                                    "y": "Temperature (C)"})
st.plotly_chart(figure)