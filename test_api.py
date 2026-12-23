
import requests

url = "http://127.0.0.1:5000/predict"

flight_details = {
    "source": "Delhi",
    "destination": "Mumbai",
    "journey_date": "2027-01-15",
    "airline": "IndiGo",
    "class": "ECONOMY",
    "departure_hour": 10,
    "duration": 135,
    "total_stops": "0"
}

response = requests.post(url, json=flight_details)

print("Status Code:", response.status_code)
print("Response:", response.json())
