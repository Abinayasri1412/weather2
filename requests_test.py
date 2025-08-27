import requests
import json
import os

BASE_URL = "http://127.0.0.1:5000/weather"
RESULT_FILE = "results.txt"


def log(file, section, response):
    file.write(f"\n--- {section} ---\n")
    try:
        file.write(f"{response.status_code} {response.json()}\n")
    except Exception:
        file.write(f"{response.status_code} {response.text}\n")


def check_server():
    try:
        r = requests.get("http://127.0.0.1:5000/weather")
        return r.status_code in [200, 404]
    except requests.exceptions.ConnectionError:
        return False


def main():
    with open(RESULT_FILE, "w", encoding="utf-8") as file:
        file.write(f"🔄 Running CRUD tests against {BASE_URL}\n")


        if not check_server():
            file.write("\n❌ ERROR: Flask server is not running at http://127.0.0.1:5000\n")
            print("❌ Please start your Flask app first with: python app.py")
            return


        r = requests.post(f"{BASE_URL}/weather", json={
            "location": "Chennai",
            "start_date": "2025-08-01",
            "end_date": "2025-08-05",
            "temperature": 32.0  # ✅ provide value
        })

        # READ ALL
        r = requests.get(BASE_URL)
        log(file, "READ ALL", r)

        # UPDATE
        r = requests.put(f"{BASE_URL}/1", json={"location": "Bangalore"})
        log(file, "UPDATE", r)

        # READ SINGLE
        r = requests.get(f"{BASE_URL}/1")
        log(file, "READ SINGLE", r)

        # DELETE
        r = requests.delete(f"{BASE_URL}/1")
        log(file, "DELETE", r)

        # AGAIN READ ALL
        r = requests.get(BASE_URL)
        log(file, "READ ALL AGAIN", r)


if __name__ == "__main__":
    main()
