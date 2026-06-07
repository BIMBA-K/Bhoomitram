import pandas as pd
import joblib

model = joblib.load("crop_model.pkl")

weather = pd.read_csv(r"C:\Users\Sanj\Desktop\Bhoomitra\monthly_weather.csv")

N = 90
P = 40
K = 40
ph = 6.5

predictions = []

for _, row in weather.iterrows():

    temp = row["temperature_celsius"]
    humidity = row["humidity"]
    rainfall = row["precip_mm"]

    input_data = pd.DataFrame(
        [[N, P, K, temp, humidity, ph, rainfall]],
        columns=["N","P","K","temperature","humidity","ph","rainfall"]
    )

    crop = model.predict(input_data)[0]

    predictions.append((row["month"], crop))

for month, crop in predictions:
    print("Month", month, "→", crop)