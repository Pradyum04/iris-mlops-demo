"""
FastAPI service that wraps the trained Iris model in a real, callable API.

Local run (before containerizing):
    uvicorn main:app --reload

Then visit:
    http://127.0.0.1:8000/docs   -> interactive Swagger UI (auto-generated, free)
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import numpy as np

app = FastAPI(
    title="Iris Species Predictor",
    description="A tiny MLOps workshop demo — from notebook to production.",
    version="1.0.0",
)

model = joblib.load("model.pkl")
CLASS_NAMES = ["setosa", "versicolor", "virginica"]


class IrisInput(BaseModel):
    sepal_length: float = Field(..., examples=[5.1])
    sepal_width: float = Field(..., examples=[3.5])
    petal_length: float = Field(..., examples=[1.4])
    petal_width: float = Field(..., examples=[0.2])


@app.get("/")
def root():
    return {"message": "Iris Predictor is alive. Visit /docs to try it."}


@app.get("/health")
def health():
    # Used by the GitHub Actions smoke test and by you, live on stage.
    return {"status": "ok"}


@app.post("/predict")
def predict(data: IrisInput):
    features = np.array(
        [[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]]
    )
    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]
    return {
        "predicted_class": CLASS_NAMES[prediction],
        "confidence": round(float(max(probabilities)), 4),
    }
