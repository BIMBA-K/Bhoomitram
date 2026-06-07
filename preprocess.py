import pandas as pd
import os

print("Files in folder:", os.listdir())

crop = pd.read_csv(r"C:\Users\Sanj\Desktop\Bhoomitra\data\Crop_recommendation.csv")

crop.rename(columns={"label":"crop"}, inplace=True)

training_data = crop[[
    "N","P","K","temperature","humidity","ph","rainfall","crop"
]]

training_data.to_csv("training_dataset.csv", index=False)

print("Training dataset created!")