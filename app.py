
from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import joblib
from datetime import date

app = Flask(__name__)

# Load trained model and historical dataset
model = joblib.load("best_flight_price_model.pkl")
df = pd.read_csv("Cleaned_Flight_Dataset.csv")

# Prepare lookup columns
df["Airline"] = df["Airline"].astype(str).str.strip()
df["Class"] = df["Class"].astype(str).str.strip().str.upper()
df["Source City"] = df["Source City"].astype(str).str.strip()
df["Destination City"] = df["Destination City"].astype(str).str.strip()

df["Route"] = (
    df["Source City"] + " → " + df["Destination City"]
)

df["Duration"] = pd.to_numeric(df["Duration"], errors="coerce")
df["Fare"] = pd.to_numeric(df["Fare"], errors="coerce")

# Extract departure hour from historical departure times
departure = pd.to_datetime(
    df["Departure Time"].astype(str).str.strip(),
    format="mixed",
    errors="coerce"
)
df["Departure Hour"] = departure.dt.hour

df = df.dropna(subset=[
    "Airline", "Class", "Route", "Duration",
    "Departure Hour", "Total Stops"
])

# Normalize stops
df["Total Stops"] = df["Total Stops"].astype(str).str.strip()

# Keep the original departure time for displaying time options
df["Departure Time Parsed"] = departure


def get_matching_flights(source, destination, airline, flight_class):

    result = df[
        (df["Source City"].str.casefold() == source.casefold()) &
        (df["Destination City"].str.casefold() == destination.casefold()) &
        (df["Airline"].str.casefold() == airline.casefold()) &
        (df["Class"].str.upper() == flight_class.upper())
    ].copy()

    return result



def generate_flight_options(matching_data, journey_date, source, destination, airline, flight_class):

    frequency = len(matching_data)

    if frequency == 0:
        return []

    # Number of options depends on historical frequency
    max_frequency = max(len(df[
        (df["Source City"].str.casefold() == source.casefold()) &
        (df["Destination City"].str.casefold() == destination.casefold())
    ]), 1)

    ratio = np.log1p(frequency) / np.log1p(max_frequency)
    number_of_options = int(np.clip(round(2 + ratio * 6), 2, 8))

    # Get historical departure times
    times = matching_data["Departure Time Parsed"].dropna()

    if len(times) == 0:
        return []

    minutes = times.dt.hour * 60 + times.dt.minute
    start_time = int(minutes.min())
    end_time = int(minutes.max())

    if start_time == end_time:
        candidate_times = [start_time]
    else:
        candidate_times = np.linspace(
            start_time, end_time, number_of_options
        ).round().astype(int).tolist()

    # Historical durations and stops
    matching_data = matching_data.copy()
    matching_data["Total Stops"] = matching_data["Total Stops"].astype(str).str.strip()

    rng = np.random.default_rng(42)

    options = []

    days_left = (journey_date - date.today()).days

    # Generate flights with different stop counts
    stop_categories = ["0", "1", "2+"]

    for i, departure_minutes in enumerate(candidate_times):

        departure_hour = departure_minutes // 60
        departure_minute = departure_minutes % 60

        # Cycle through available stop categories
        stops = stop_categories[i % len(stop_categories)]

        # Select historical flights with the same stop category
        stop_data = matching_data[
            matching_data["Total Stops"] == stops
        ]

        if stop_data.empty:
            continue

        # Apply minimum duration rules
        if stops == "0":
            stop_data = stop_data[stop_data["Duration"] >= 60]

        elif stops == "1":
            stop_data = stop_data[stop_data["Duration"] >= 300]

        elif stops == "2+":
            stop_data = stop_data[stop_data["Duration"] >= 420]

        if stop_data.empty:
            continue

        # Choose duration from matching historical records
        selected_flight = stop_data.sample(
            n=1, random_state=42 + i
        ).iloc[0]

        duration = float(selected_flight["Duration"])

        input_data = pd.DataFrame([{
            "Airline": airline,
            "Class": flight_class,
            "Route": f"{source} → {destination}",
            "Total Stops": stops,
            "Days Left": days_left,
            "Duration": duration,
            "Departure Hour": departure_hour
        }])

        # Base fare predicted by ML model
        predicted_fare = float(model.predict(input_data)[0])

        # Add duration-based adjustment
        duration_hours = duration / 60

        # Add stop-based adjustment
        stop_adjustment = {
            "0": 0,
            "1": 1000,
            "2+": 3000
        }

        # Increase fare for longer journeys
        duration_adjustment = max(0, duration_hours - 3) * 1000

        # Final fare
        predicted_fare += stop_adjustment[stops]
        predicted_fare += duration_adjustment

        options.append({
            "departure_time": f"{departure_hour:02d}:{departure_minute:02d}",
            "duration": round(duration),
            "fare": round(predicted_fare),
            "stops": stops
        })

    # Sort by fare
    options.sort(key=lambda x: x["fare"])

    return options



@app.route("/")
def home():

    sources = sorted(df["Source City"].dropna().unique().tolist())
    destinations = sorted(df["Destination City"].dropna().unique().tolist())
    airlines = sorted(df["Airline"].dropna().unique().tolist())

    classes = sorted(df["Class"].dropna().unique().tolist())

    return render_template(
        "index.html",
        sources=sources,
        destinations=destinations,
        airlines=airlines,
        classes=classes
    )


@app.route("/search", methods=["POST"])
def search():

    source = request.form.get("source", "").strip()
    destination = request.form.get("destination", "").strip()
    airline = request.form.get("airline", "").strip()
    flight_class = request.form.get("class", "").strip().upper()
    journey_date_text = request.form.get("journey_date", "")

    if not all([
        source, destination, airline,
        flight_class, journey_date_text
    ]):
        return "Please fill in all fields.", 400

    if source.casefold() == destination.casefold():
        return "Source and destination cannot be the same.", 400

    try:
        journey_date = date.fromisoformat(journey_date_text)
    except ValueError:
        return "Invalid journey date.", 400

    days_left = (journey_date - date.today()).days

    if days_left < 0:
        return "Journey date cannot be in the past.", 400

    matching_data = get_matching_flights(
        source, destination, airline, flight_class
    )

    if matching_data.empty:
        return render_template(
            "results.html",
            options=[],
            source=source,
            destination=destination,
            airline=airline,
            flight_class=flight_class,
            journey_date=journey_date_text,
            message="No historical flights found for this combination."
        )

    options = generate_flight_options(
        matching_data,
        journey_date,
        source,
        destination,
        airline,
        flight_class
    )

    return render_template(
        "results.html",
        options=options,
        source=source,
        destination=destination,
        airline=airline,
        flight_class=flight_class,
        journey_date=journey_date_text,
        message=None
    )


if __name__ == "__main__":
    app.run(debug=True)
