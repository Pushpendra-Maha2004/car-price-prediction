import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

# Load dataset
df = pd.read_csv("cardekho_dataset.csv")

# Clean column names
df.columns = df.columns.str.strip()

print("Columns:", df.columns)

# Drop unnecessary columns
if "Unnamed: 0" in df.columns:
    df.drop("Unnamed: 0", axis=1, inplace=True)

# Target
y = df["selling_price"]

# Features
X = df.drop("selling_price", axis=1)

# One-hot encoding
X = pd.get_dummies(X, drop_first=True)

# Save column names
columns = X.columns

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model (better than linear regression)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
print("R2 Score:", r2_score(y_test, y_pred))

# Save model & columns
pickle.dump(model, open("car_model.pkl", "wb"))
pickle.dump(columns, open("columns.pkl", "wb"))

print("✅ Model trained successfully!")