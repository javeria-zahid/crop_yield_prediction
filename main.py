from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

preprocessor = joblib.load('model/preprocessor.pkl')
model = joblib.load('model/crop_yield_model_light.pkl')

class CropInput(BaseModel):
    Area: str
    Item: str
    Year: int
    average_rain_fall_mm_per_year: float
    pesticides_tonnes: float
    avg_temp: float

@app.post("/predict")
def predict(data: CropInput):
    input_df = pd.DataFrame([data.dict()])
    input_df['rain_temp_ratio'] = input_df['average_rain_fall_mm_per_year'] / (input_df['avg_temp'] + 1)
    input_df['pesticide_per_rain'] = input_df['pesticides_tonnes'] / (input_df['average_rain_fall_mm_per_year'] + 1)
    input_df['decade'] = (input_df['Year'] // 10) * 10

    X_transformed = preprocessor.transform(input_df)
    pred = model.predict(X_transformed)[0]
    return {"predicted_yield_hg_per_ha": round(float(pred), 2)}

@app.get("/")
def root():
    return {"message": "Crop Yield Prediction API is running"}