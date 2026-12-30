# CareCast — Hospital Patient Arrival Prediction System

A full-stack academic project that uses the **Poisson probability distribution** to estimate the probability of an exact number of patient arrivals during a selected time interval.

## Features

- Responsive landing page with Home, Predictor and About sections.
- Inputs for hospital name, average arrival rate (λ), target patient count (x), and time interval.
- Calculates exact-count probability using `P(X = x) = e^(-λ) × λ^x / x!`.
- Displays probability percentage, expected arrivals and standard deviation.
- Saves calculations to SQLite and displays recent prediction history.
- REST API built with Python Flask.

## Project structure

```text
hospital_patient_arrival_prediction/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── README.md
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or newer
- pip
- A modern web browser

## Run locally

1. Download and extract this repository.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r backend/requirements.txt
   ```

5. Start the server:

   ```bash
   python backend/app.py
   ```

6. Open **http://127.0.0.1:5000** in your browser.

The SQLite database is created automatically in `backend/predictions.db` when the server starts.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check API status |
| POST | `/api/predict` | Calculate and save a prediction |
| GET | `/api/history` | Get the latest 20 predictions |
| DELETE | `/api/history` | Clear prediction history |

### Example request

```json
{
  "hospital": "City Care Hospital",
  "average_rate": 5,
  "patients": 4,
  "interval": "hour"
}
```

## About the Poisson model

The Poisson distribution models the number of events occurring in a fixed interval when events happen independently at a constant average rate.

- λ (lambda): average number of arrivals in the selected interval.
- x: exact number of arrivals being evaluated.
- Mean: λ.
- Variance: λ.
- Standard deviation: √λ.

The calculator assumes that the average arrival rate is representative of the interval being studied. Real hospital arrivals may vary by time, day, season, emergencies and other factors. This is an educational planning aid, not a clinical or operational guarantee.

## Technologies used

- Frontend: HTML5, CSS3, JavaScript
- Backend: Python, Flask, Flask-CORS
- Database: SQLite
- Mathematics: Poisson probability distribution

## Push to GitHub

Create an empty repository on GitHub, then run these commands from the project folder:

```bash
git init
git add .
git commit -m "Add hospital patient arrival prediction system"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own GitHub repository URL.

## Academic project note

This is a reconstructed implementation based on the project description. It is not an export of the original Airo-generated website source. Review the project details, add your team/college information, and test it locally before submission.
