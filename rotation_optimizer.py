import pandas as pd
import joblib

from farmer_input import farmer_input
from soil_features import get_soil_features


# Load trained model
model = joblib.load("crop_model.pkl")

# Load datasets
weather = pd.read_csv("monthly_weather.csv")
durations = pd.read_csv("crop_duration_clean.csv")
production = pd.read_csv("data/crop_production.csv")


# Clean columns
durations["Crop"] = durations["Crop"].str.lower().str.strip()
production["Crop"] = production["Crop"].str.lower().str.strip()
production["State"] = production["State"].str.lower().str.strip()


# Location filtering
state = farmer_input["location"].lower()
state_crops = production[production["State"] == state]["Crop"].unique()


# Soil features
soil = get_soil_features(farmer_input["soil_type"])

N = soil["N"]
P = soil["P"]
K = soil["K"]
ph = soil["ph"]


# Plantation crops
perennial = [
    "mango","coffee","coconut",
    "banana","arecanut","cashewnut"
]


# Intercrop options
intercrop = {
    "mango":["groundnut","mungbean","maize","chickpea"],
    "coconut":["banana","pineapple","vegetables"],
    "coffee":["pepper","cardamom"]
}


rotation=[]
month_pointer=0


while month_pointer < 12:

    row = weather.iloc[month_pointer]

    input_data = pd.DataFrame(
        [[
            N,
            P,
            K,
            row["temperature_celsius"],
            row["humidity"],
            ph,
            row["precip_mm"]
        ]],
        columns=["N","P","K","temperature","humidity","ph","rainfall"]
    )


    probs = model.predict_proba(input_data)[0]
    classes = model.classes_


    candidates = sorted(
        zip(classes,probs),
        key=lambda x:x[1],
        reverse=True
    )[:10]


    crop=None
    duration=3
    prob_score=0


    for c,p in candidates:

        c=c.lower()

        if c not in state_crops:
            continue

        if rotation and c==rotation[-1][2]:
            continue

        crop=c
        prob_score=p

        match = durations[durations["Crop"]==c]

        if not match.empty:
            duration=int(match["duration"].values[0])

        break


    # Plantation crop handling
    if crop in perennial:

        print("\n🌳 Plantation Recommendation\n")

        print("Main Crop:",crop.title())

        print("\nIntercrop Plan\n")

        month=1

        for ic in intercrop.get(crop,[])[:4]:

            print(f"Month {month}-{month+2} → {ic.title()}")

            month+=3

        exit()


    if crop is None:
        crop=candidates[0][0].lower()
        prob_score=candidates[0][1]
        duration=3


    # Success & Risk calculation (added safely)
    success = round(prob_score * 100,1)
    risk = round(100 - success,1)


    rotation.append((month_pointer+1,month_pointer+duration,crop,success,risk))

    month_pointer+=duration



print("\n🌱 Recommended Crop Rotation\n")

for start,end,crop,success,risk in rotation:

    print(f"Month {start}-{end} → {crop.title()} | Success {success}% | Risk {risk}%")