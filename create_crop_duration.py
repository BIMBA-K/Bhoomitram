import pandas as pd

# load crop production dataset
df = pd.read_csv("data/crop_production.csv")

# clean columns
df["Crop"] = df["Crop"].str.lower().str.strip()
df["Season"] = df["Season"].str.lower().str.strip()

# map season → months
season_duration = {
    "kharif":4,
    "rabi":4,
    "summer":3,
    "winter":4,
    "whole year":12,
    "autumn":3
}

df["duration"] = df["Season"].map(season_duration)

# remove rows without duration
df = df.dropna(subset=["duration"])

# average duration per crop
crop_duration = df.groupby("Crop")["duration"].mean().round().astype(int).reset_index()

# save dataset
crop_duration.to_csv("crop_duration_clean.csv", index=False)

print("Crop duration dataset created successfully\n")
print(crop_duration.head(20))