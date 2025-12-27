
Real Estate House Price Prediction Project

This project is an end-to-end **Real Estate House Price Prediction system** that predicts house prices based on user inputs such as location, total square footage, number of bedrooms (BHK), bathrooms, and balconies.  
It integrates **machine learning**, a **FastAPI backend**, and a **web-based frontend** to deliver real-time price predictions.

---

Project Overview

The objective of this project is to:
- Build a machine learning model to predict house prices
- Deploy the trained model using FastAPI
- Create a simple and interactive frontend for users

Users enter property details through a web interface and receive an estimated house price instantly.

---
Project Structure

├── Realestateproject.ipynb   # Data preprocessing & model training
├── main.py                  # FastAPI backend
├── model.pkl                # Trained machine learning model
├── app.js                   # Frontend JavaScript logic
├── app.css                  # Frontend styling
├── index.html               # Web UI served by FastAPI
├── columns.json             # Model feature columns
└── README.md                # Project documentation

---

Machine Learning Workflow

- Data cleaning and preprocessing
- Feature engineering (location one-hot encoding)
- Model training using regression techniques
- Model serialization using `pickle`
- Price prediction based on user-provided inputs

Tech Stack

### Backend
- Python
- FastAPI
- Pydantic

### Machine Learning
- NumPy
- Pandas
- Scikit-learn

### Frontend
- HTML
- CSS
- JavaScript (jQuery)

---

How to Run the Project

Install Required Dependencies
```bash
pip install fastapi uvicorn scikit-learn pandas numpy
````

Start the FastAPI Server

```bash
uvicorn main:app --reload
```

Open the Application in Browser

```
http://127.0.0.1:8000
```

---

Input Features

* Total Square Footage
* Number of Bedrooms (BHK)
* Number of Bathrooms
* Number of Balconies
* Location

---

API Endpoints

* `GET /`
  Loads the frontend user interface

* `GET /get_location_names`
  Returns the list of available locations

* `POST /predict`
  Predicts the house price based on input data

Example request body:

```json
{
  "total_sqft": 1200,
  "bhk": 2,
  "bath": 2,
  "balcony": 1,
  "location": "whitefield"
}
```

---

Output

The model predicts and returns the **estimated house price in Lakhs**, which is displayed directly on the web interface.




