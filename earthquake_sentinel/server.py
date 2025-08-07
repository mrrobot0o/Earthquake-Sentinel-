from fastapi import FastAPI, HTTPException
from earthquake_sentinel.store import QuakeStore
from earthquake_sentinel.predictor import AftershockLSTM

app = FastAPI(title="Earthquake Sentinel API")
model = AftershockLSTM()

@app.get("/events")
def events(min_mag: float = 0, limit: int = 100):
    return QuakeStore.fetch(min_mag=min_mag)[:limit]

@app.post("/train")
def train():
    model.train()
    return {"status": "training initiated"}

@app.get("/predict")
def predict():
    prediction = model.predict_next()
    if prediction is None:
        raise HTTPException(status_code=404, detail="Not enough data to make a prediction. Train the model first.")
    return {"next_expected_magnitude": prediction}
