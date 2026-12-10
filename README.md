# House Price Prediction System

An end-to-end machine learning app that predicts house prices in California from property and location features. It has a Streamlit web interface where anyone can enter values and get an estimated price.

**Live app:** https://house-prediction-system-enuv3bz9sj8yn2gccrbafv.streamlit.app/

## What it does

- Loads the California housing dataset from scikit-learn
- Checks for missing values and finds which features relate most to price
- Removes houses with the capped price of $500,000
- Trains a Linear Regression model and evaluates it
- Saves the model and loads it in a Streamlit app for predictions

## Tools used

Python, Pandas, NumPy, Scikit-learn, Matplotlib, Joblib, Streamlit, Google Colab, GitHub

## Features used

Median income, house age, average rooms, average bedrooms, population, average occupancy, latitude and longitude.

## Results

| Metric | Value |
|---|---|
<img width="784" height="598" alt="Capture3" src="https://github.com/user-attachments/assets/e268d541-cd82-42cb-b171-9efb72c90f1b" />
<img width="942" height="651" alt="Capture1" src="https://github.com/user-attachments/assets/a0ecce09-2801-4081-be5f-f13dfb5b31f4" />
<img width="952" height="597" alt="Capture2" src="https://github.com/user-attachments/assets/c2660d3f-155b-4408-a359-6c2ea8a8fc99" />

| R2 score | about 0.57 |
| Mean absolute error | about 0.48 (roughly $48,000) |

Prices in the dataset are in units of $100,000. Removing the capped $500,000 houses lowered the average error from about $53,000 to about $48,000.

## What I learned

- Median income has the strongest link to price.
- The model overestimates cheap houses and underestimates expensive ones, a known limit of a straight-line model.
- Inputs far outside California can give nonsense (even negative) prices, so the app limits latitude and longitude to California's range and never shows a price below zero.

## How to run locally

```
pip install -r requirements.txt
streamlit run app.py
```

## Files

- `app.py` is the Streamlit app
- `house_model.pkl` is the trained model
- `Requirements.txt` lists the libraries
- The notebook has the data exploration, training and charts

## Limitations

The model only works for California-style data, and Linear Regression can't capture complex price patterns. Trying Ridge or Random Forest is a possible next step.
