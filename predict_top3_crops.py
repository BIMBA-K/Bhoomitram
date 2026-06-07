import pandas as pd
import joblib
from farmer_input import farmer_input

# load trained model
model = joblib.load("crop_model.pkl")

# load monthly weather data
weather = pd.read_csv("monthly_weather.csv")

results = []

for _, row in weather.iterrows():

    month = int(row["month"])

    # create model input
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

    # get probabilities
    probs = model.predict_proba(input_data)[0]
    classes = model.classes_

    # get top 3 crops
    top3 = sorted(zip(classes, probs), key=lambda x: x[1], reverse=True)[:3]

    # clean output (remove np.float64)
    clean = [(crop, round(float(prob), 3)) for crop, prob in top3]

    print("Month", month, "→", clean)