import streamlit as st
import pickle
import pandas as pd

# Load model and columns
model = pickle.load(open("car_model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# Load dataset (for dropdowns)
df = pd.read_csv("cardekho_dataset.csv")
df.columns = df.columns.str.strip()

st.set_page_config(page_title="Car Price Predictor")
st.title("🚗 Car Price Prediction System")

# ---------- BRAND ----------
brands = sorted(df["brand"].unique())
selected_brand = st.selectbox("Select Brand", brands)

# ---------- MODEL (depends on brand) ----------
models = sorted(df[df["brand"] == selected_brand]["model"].unique())
selected_model = st.selectbox("Select Model", models)

# ---------- NUMERIC INPUTS ----------
vehicle_age = st.slider("Vehicle Age (years)", 0, 20)
km_driven = st.number_input("Kilometers Driven", value=10000)
mileage = st.number_input("Mileage (km/l)", value=20.0)
engine = st.number_input("Engine (CC)", value=1000)
max_power = st.number_input("Max Power (bhp)", value=70.0)
seats = st.number_input("Number of Seats", min_value=2, max_value=10, value=5)

# ---------- CATEGORICAL ----------
fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
seller = st.selectbox("Seller Type", ["Dealer", "Individual"])
trans = st.selectbox("Transmission", ["Manual", "Automatic"])

# ---------- PREPARE INPUT ----------
input_dict = {col: 0 for col in columns}

# Numeric
input_dict["vehicle_age"] = vehicle_age
input_dict["km_driven"] = km_driven
input_dict["mileage"] = mileage
input_dict["engine"] = engine
input_dict["max_power"] = max_power
input_dict["seats"] = seats

# Brand encoding
brand_col = f"brand_{selected_brand}"
if brand_col in input_dict:
    input_dict[brand_col] = 1

# Model encoding
model_col = f"model_{selected_model}"
if model_col in input_dict:
    input_dict[model_col] = 1

# Fuel
fuel_col = f"fuel_type_{fuel}"
if fuel_col in input_dict:
    input_dict[fuel_col] = 1

# Seller
seller_col = f"seller_type_{seller}"
if seller_col in input_dict:
    input_dict[seller_col] = 1

# Transmission
trans_col = f"transmission_type_{trans}"
if trans_col in input_dict:
    input_dict[trans_col] = 1

# Convert to list
input_data = [input_dict[col] for col in columns]

# ---------- PREDICTION ----------
if st.button("Predict Price"):
    prediction = model.predict([input_data])[0]
    st.success(f"💰 Estimated Price: ₹ {int(prediction):,}")