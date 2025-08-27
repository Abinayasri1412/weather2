# Weather App API 

A RESTful **Weather App API** built with **Flask** and **SQLite** that supports **CRUD operations**.  

# Features

    - Users can enter a location (City, Town, Zip Code, GPS, or Landmark) and get weather info.
    - Store weather records in a database with a date range.
    - Perform **CRUD** operations:
    - Create new weather records
    - Read all or single records
    - Update records
    - Delete records
    - Automatic testing of CRUD functionality with `requests_test.py`.

# Project Structure

weather_app/
    ─ app.py 
    ─ database.py   
    ─ weather_api.py 
    ─ requests_test.py 
    ─ result.txt    
    ─ requirements.txt
    ─ README.md 

# Create virtual environment & activate

python -m venv .venv1
.venv1\Scripts\activate

# Install dependencies

pip install -r requirements.txt
Run Flask API
python app.py

# output:

✅ Weather App API is running! Use /weather endpoints for CRUD operations.
API Endpoints
Create Record (POST)
POST http://127.0.0.1:5000/weather

Read Records (GET)
All records
GET http://127.0.0.1:5000/weather

Single record by ID
GET http://127.0.0.1:5000/weather/<id>

Update Record (PUT)
PUT http://127.0.0.1:5000/weather/1

Delete Record (DELETE)
DELETE http://127.0.0.1:5000/weather/1

Automated CRUD Testing
You can test all CRUD operations with requests_test.py:
python requests_test.py

This script will generate result.txt with results like:
🔄 Running CRUD tests against http://127.0.0.1:5000/weather

CREATE
    201 {'id': 1, 'message': 'Weather record created'}

READ ALL
    200 [{'id': 1, 'location': 'Chennai', 'temperature': 32.0, ...}]

# Requirements
    Python 3.9+     
    Flask 
    SQLAlchemy
    Requests

                Author: ABINAYA SRI M

