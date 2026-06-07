import pandas as pd

weather = pd.read_csv(r"C:\Users\Sanj\Desktop\Bhoomitra\data\weather_data.csv")

monthly_weather = {}

for _, row in weather.iterrows():
    month = row["month"]
    monthly_weather[month] = {
        "temperature": row["temperature"],
        "humidity": row["humidity"],
        "rainfall": row["rainfall"]
    }

print(monthly_weather)
print(weather)