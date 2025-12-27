from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import pickle, json
import os

app = FastAPI()

# Load model and columns
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("columns.json", "r") as f:
    data_columns = json.load(f)["data_columns"]

# Serve static files (CSS, JS)
app.mount("/static", StaticFiles(directory="."), name="static")  # "." because all files are in same folder

# Input schema
class HouseData(BaseModel):
    total_sqft: float
    bath: int
    balcony: int
    bhk: int
    location: str

# Home page
@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html") as f:
        return f.read()

# Get location names
@app.get("/get_location_names")
def get_location_names():
    locations = [col for col in data_columns if col not in ["total_sqft","bath","balcony","bhk"]]
    return {"locations": locations}

# Predict price
@app.post("/predict")
def predict_price(house: HouseData):
    x = [0]*len(data_columns)
    x[data_columns.index("total_sqft")] = house.total_sqft
    x[data_columns.index("bath")] = house.bath
    x[data_columns.index("balcony")] = house.balcony
    x[data_columns.index("bhk")] = house.bhk
    if house.location.lower() in data_columns:
        x[data_columns.index(house.location.lower())] = 1
    predicted_price = model.predict([x])[0]
    return {"estimated_price": round(predicted_price, 2)}
