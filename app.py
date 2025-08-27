from flask import Flask, request, jsonify
from database import SessionLocal, engine, Weather, Base
from datetime import datetime

# Create tables
Base.metadata.create_all(bind=engine)

app = Flask(__name__)

# get DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.route("/")
def home():
    return "✅ Weather App API is running! Use /weather endpoints for CRUD operations."

# CREATE

@app.route("/weather", methods=["POST"])
def create_weather():
    db = next(get_db())
    data = request.json

    try:
        start_date = datetime.strptime(data["start_date"], "%Y-%m-%d").date()
        end_date = datetime.strptime(data["end_date"], "%Y-%m-%d").date()
    except Exception:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400

    new_record = Weather(
        location=data["location"],
        start_date=start_date,
        end_date=end_date,
        temperature=data.get("temperature")  # can be None
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return jsonify({"message": "Weather record created", "id": new_record.id}), 201

# READ (all)

@app.route("/weather", methods=["GET"])
def get_weather_records():
    db = next(get_db())
    records = db.query(Weather).all()
    return jsonify([
        {
            "id": r.id,
            "location": r.location,
            "start_date": r.start_date.strftime("%Y-%m-%d"),
            "end_date": r.end_date.strftime("%Y-%m-%d"),
            "temperature": r.temperature
        } for r in records
    ])

# READ (single)

@app.route("/weather/<int:record_id>", methods=["GET"])
def get_weather_record(record_id):
    db = next(get_db())
    record = db.query(Weather).filter(Weather.id == record_id).first()
    if not record:
        return jsonify({"error": "Record not found"}), 404

    return jsonify({
        "id": record.id,
        "location": record.location,
        "start_date": record.start_date.strftime("%Y-%m-%d"),
        "end_date": record.end_date.strftime("%Y-%m-%d"),
        "temperature": record.temperature
    })

# UPDATE

@app.route("/weather/<int:record_id>", methods=["PUT"])
def update_weather(record_id):
    db = next(get_db())
    record = db.query(Weather).filter(Weather.id == record_id).first()

    if not record:
        return jsonify({"error": "Record not found"}), 404

    data = request.json

    if "location" in data:
        record.location = data["location"]

    if "start_date" in data:
        try:
            record.start_date = datetime.strptime(data["start_date"], "%Y-%m-%d").date()
        except Exception:
            return jsonify({"error": "Invalid start_date format"}), 400

    if "end_date" in data:
        try:
            record.end_date = datetime.strptime(data["end_date"], "%Y-%m-%d").date()
        except Exception:
            return jsonify({"error": "Invalid end_date format"}), 400

    if "temperature" in data:
        record.temperature = data["temperature"]

    db.commit()
    db.refresh(record)

    return jsonify({"message": "Weather record updated"})

# DELETE

@app.route("/weather/<int:record_id>", methods=["DELETE"])
def delete_weather(record_id):
    db = next(get_db())
    record = db.query(Weather).filter(Weather.id == record_id).first()

    if not record:
        return jsonify({"error": "Record not found"}), 404

    db.delete(record)
    db.commit()

    return jsonify({"message": "Weather record deleted"})

# Run App

if __name__ == "__main__":
    app.run(debug=True)
