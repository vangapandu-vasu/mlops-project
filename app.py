from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()
model = joblib.load("model.joblib")

class Flower(BaseModel):
    features: list[float]

@app.post("/predict")
def predict(f: Flower):
    return {"class": int(model.predict([f.features])[0])}
