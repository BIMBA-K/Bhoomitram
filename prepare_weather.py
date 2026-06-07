import pandas as pd

weather = pd.read_csv("data/weather_data.csv")

weather["last_updated"] = pd.to_datetime(weather["last_updated"])

weather["month"] = weather["last_updated"].dt.month

monthly_weather = weather.groupby("month").agg({
    "temperature_celsius": "mean",
    "humidity": "mean",
    "precip_mm": "mean"
}).reset_index()

# Fix rainfall scale
monthly_weather["precip_mm"] = monthly_weather["precip_mm"] * 1000

# Reduce decimal points
monthly_weather = monthly_weather.round({
    "temperature_celsius": 1,
    "humidity": 1,
    "precip_mm": 1
})

monthly_weather.to_csv("monthly_weather.csv", index=False)

print(monthly_weather)