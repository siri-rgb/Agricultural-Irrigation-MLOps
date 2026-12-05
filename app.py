
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
import pandas as pd
import joblib

app = FastAPI()

model = joblib.load("irrigation_model.pkl")

class IrrigationInput(BaseModel):
    field_area_acres: float = Field(gt=0)
    crop_type: Literal["Rice", "Wheat", "Cotton"]
    soil_moisture: float = Field(ge=0, le=100)
    temperature: float
    humidity: float = Field(ge=0, le=100)
    rainfall: float = Field(ge=0)

def make_features(data):
    df = pd.DataFrame([data])

    df["rainfall_deficit"] = (
        8 - df["rainfall"]
    ).clip(lower=0)

    df["soil_water_deficit"] = (
        100 - df["soil_moisture"]
    )

    return df

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(data: IrrigationInput):

    input_data = data.model_dump()
    features = make_features(input_data)

    prediction = model.predict(features)[0]

    return {
        "estimated_irrigation_litres":
        round(max(0, float(prediction)), 2),
        "unit": "litres"
    }
