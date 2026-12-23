# ✈️ Flight Price Prediction System

A Machine Learning-based web application that predicts flight ticket prices based on historical flight data. Users can select their source, destination, airline, travel class, and journey date to explore generated flight options with estimated fares.

## 📌 Project Overview

Flight ticket prices vary depending on several factors, such as airline, travel class, route, departure time, journey duration, number of stops, and days remaining before departure.

The objective of this project is to build a machine learning system that analyses historical flight data and predicts ticket prices. A Flask-based web application provides an interactive interface for users to explore flight options and their predicted fares.


## 🎯 Objectives

- Analyse historical flight data to identify important pricing patterns.
- Perform data cleaning and preprocessing.
- Explore relationships between flight attributes and ticket prices.
- Train and evaluate machine learning regression models.
- Build an interactive flight price prediction website.
- Generate flight options using historical route and airline patterns.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Web Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Model Serialization | Joblib |
| Development Environment | Google Colab, VS Code |

## 📊 Dataset

The project uses historical flight data containing information such as:

- Airline
- Source City
- Destination City
- Class
- Departure Time
- Duration
- Total Stops
- Date of Booking
- Date of Journey
- Ticket Price

The dataset was cleaned and preprocessed before being used for model training.

## ⚙️ Data Preprocessing

The following preprocessing operations were performed:

1. Handling missing values.
2. Converting date columns into datetime format.
3. Extracting departure hour from departure time.
4. Calculating days left before journey.
5. Creating a route feature using source and destination cities.
6. Converting categorical variables into numerical representations using OneHotEncoder.
7. Preparing numerical and categorical features using ColumnTransformer and Pipeline.

## 📈 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the factors influencing flight ticket prices.

Some of the analyses included:

- Price distribution across different airlines.
- Price comparison between Economy and Business classes.
- Relationship between journey duration and ticket price.
- Impact of number of stops on ticket prices.
- Relationship between days left before departure and ticket prices.
- Route-wise price analysis.

## 🤖 Machine Learning Models

Multiple regression models were explored to predict flight ticket prices.

The models evaluated included:

- Linear Regression
- Random Forest Regressor

### Model Evaluation

The models were evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 5189.53 | 7850.27 | 0.8534 |
| Random Forest | 3795.09 | 6288.24 | 0.9060 |

Random Forest performed better than Linear Regression on the evaluated test set.

## 🌐 Web Application

The Flask application allows users to:

1. Select source and destination cities.
2. Select an airline.
3. Choose their travel class.
4. Select their journey date.
5. View generated flight options.
6. Compare departure times, durations, stops, and predicted fares.

### Flight Option Generation

Flight options are generated using historical records matching the selected route, airline, and class.

The application uses historical departure-time patterns, journey durations, and stop categories to construct candidate options. The trained machine learning pipeline predicts the fare for each candidate.

An additional duration-based pricing adjustment is applied to favour shorter-duration flights within the same stop category.

**Important:** Generated options and adjusted fares are estimates for demonstration purposes, not actual airline quotations.

## 📂 Project Structure

```text
Flight-Price-Prediction/
│
├── app.py
├── best_flight_price_model.pkl
├── Cleaned_Flight_Dataset.csv
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── results.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Flight-Price-Prediction
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

## 🔮 Future Improvements

- Integrate real-time flight information through airline or travel APIs.
- Improve prediction accuracy using additional features and larger datasets.
- Experiment with advanced regression algorithms.
- Add interactive visualizations and fare comparison dashboards.
- Improve flight option generation using more detailed historical patterns.
- Deploy the application on a cloud hosting platform.

## ⚠️ Limitations

- Predictions depend on the quality and coverage of historical data.
- Generated flight options do not represent verified live schedules.
- Predicted fares may differ from actual airline ticket prices.
- The duration-based pricing adjustment is an additional heuristic, not a guaranteed market pricing rule.

## 👨‍💻 Author

**Your Name**

[GitHub Profile](YOUR_GITHUB_PROFILE_URL) | [LinkedIn Profile](YOUR_LINKEDIN_PROFILE_URL)

---

⭐ If you find this project interesting, consider giving the repository a star!
