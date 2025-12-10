from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI()

# Define input data model
class InputData(BaseModel):
    x: float

# Fake "ML model" function
def simple_model(x):
    # Pretend this is a trained model
    return 2 * x + 3  # Example: y = 2x + 3

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello! Send POST /predict with a number."}

# Prediction endpoint
@app.post("/predict")
def predict(data: InputData):
    result = simple_model(data.x)
    return {"input": data.x, "prediction": result}
