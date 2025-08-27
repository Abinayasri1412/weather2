import requests

BASE_URL = "http://127.0.0.1:5000/weather"
OUTPUT_FILE = "results.txt"

def log(file, title, response):
    file.write(f"\n--- {title} ---\n")
    file.write(f"{response.status_code} {response.json()}\n")

def main():
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(f"🔄 Running CRUD tests against {BASE_URL}\n")

        # CREATE
        data = {"location": "Chennai", "start_date": "2025-08-01", "end_date": "2025-08-05"}
        r = requests.post(BASE_URL, json=data)
        log(file, "CREATE", r)
        record_id = r.json().get("id", 1)

        # READ ALL
        r = requests.get(BASE_URL)
        log(file, "READ ALL", r)

        # UPDATE
        r = requests.put(f"{BASE_URL}/{record_id}", json={"location": "Bangalore"})
        log(file, "UPDATE", r)

        # READ SINGLE
        r = requests.get(f"{BASE_URL}/{record_id}")
        log(file, "READ SINGLE", r)

        # DELETE
        r = requests.delete(f"{BASE_URL}/{record_id}")
        log(file, "DELETE", r)

        # READ ALL AGAIN
        r = requests.get(BASE_URL)
        log(file, "READ ALL AGAIN", r)

if __name__ == "__main__":
    main()
