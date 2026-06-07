import pandas as pd
import joblib
from farmer_input import farmer_input

model = joblib.load("crop_model.pkl")
weather = pd.read_csv("monthly_weather.csv")

results = []

for _,row in weather.iterrows():

    input_data = pd.DataFrame(
        [[
            farmer_input["N"],
            farmer_input["P"],
            farmer_input["K"],
            row["temperature_celsius"],
            row["humidity"],
            farmer_input["ph"],
            row["precip_mm"]
        ]],
        columns=["N","P","K","temperature","humidity","ph","rainfall"]
    )

    probs = model.predict_proba(input_data)[0]
    classes = model.classes_

    top_crops = sorted(
        zip(classes,probs),
        key=lambda x:x[1],
        reverse=True
    )[:5]

    results.append((row["month"],top_crops))

for r in results:
    print(r)