import joblib
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor

# 1. Load data & train model
housing = fetch_california_housing(as_frame=True)
X, y = housing.data, housing.target

print("Training model... this might take a few seconds.")
model = RandomForestRegressor(n_estimators=50, random_state=42)
model.fit(X, y)

# 2. Save the model to a file
joblib.dump(model, "housing_model.pkl")
print("Model trained and saved successfully!")