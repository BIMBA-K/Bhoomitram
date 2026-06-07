import joblib

model = joblib.load("crop_model.pkl")

prediction = model.predict([[90,42,43,21,82,6.5,202]])

print("Predicted crop:", prediction)