# 🚗 Car Price Prediction System

A Machine Learning web application that predicts the resale price of used cars based on various features like vehicle age, kilometers driven, fuel type, transmission, brand, and model.

---

## 📌 Project Overview

This project uses Machine Learning algorithms to estimate the **selling price of second-hand cars**. It helps users understand the fair market value of a car before buying or selling.

---

## 🚀 Features

- Predicts price of used cars
- Dynamic selection of **Brand and Model**
- User-friendly web interface using Streamlit
- Real-time prediction
- Data visualization (graphs)
- Supports multiple features:
  - Vehicle Age
  - Kilometers Driven
  - Fuel Type
  - Transmission Type
  - Engine & Mileage
  - Number of Seats

---

## 🧠 Machine Learning

- Algorithms used:
  - Linear Regression
  - Random Forest (Final Model)

- Achieved:
  - Good accuracy using real-world dataset
  - Feature engineering & encoding

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit


---

## 📊 Dataset

- Dataset used: CarDekho Dataset
- Contains information about used cars such as price, mileage, fuel type, etc.

---

## 💻 How to Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Train model
python train_model.py

# Run app
streamlit run app.py
