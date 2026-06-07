import pandas as pd
import joblib

model = joblib.load("crop_model.pkl")

test = pd.DataFrame(
    [[90,42,43,21,82,6.5,202]],
    columns=["N","P","K","temperature","humidity","ph","rainfall"]
)

print(model.predict(test))