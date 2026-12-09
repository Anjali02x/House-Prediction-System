import streamlit as st
import joblib
import pandas as pd

model = joblib.load("house_model.pkl")

st.title("House Price Predictor")

med_inc = st.number_input("Median income (in $10,000s)", value=3.5)
house_age = st.number_input("House age (years)", value=25.0)
rooms = st.number_input("Average rooms", value=5.0)
bedrooms = st.number_input("Average bedrooms", value=1.0)
population = st.number_input("Population of the area", value=1400.0)
occupancy = st.number_input("Average occupants per house", value=3.0)
latitude = st.number_input("Latitude", min_value=32.5, max_value=42.0, value=34.0)
longitude = st.number_input("Longitude", min_value=-124.5, max_value=-114.0, value=-118.0)

if st.button("Predict"):
    row = pd.DataFrame(
        [[med_inc, house_age, rooms, bedrooms, population, occupancy, latitude, longitude]],
        columns=["MedInc","HouseAge","AveRooms","AveBedrms","Population","AveOccup","Latitude","Longitude"],
    )
    price = model.predict(row)[0] * 100000
    st.success(f"Estimated price: ${max(price,0):,.0f}")