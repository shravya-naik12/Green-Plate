from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from pathlib import Path
import sqlite3, math
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
DB_PATH = Path(__file__).resolve().parent / "predictions.db"

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
CORS(app)

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                hospital TEXT NOT NULL,
                average_rate REAL NOT NULL,
                patients INTEGER NOT NULL,
                interval TEXT NOT NULL,
                probability REAL NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

def poisson_probability(lam, x):
    # P(X=x) = e^(-lambda) * lambda^x / x!
    if lam == 0:
        return 1.0 if x == 0 else 0.0
    return math.exp(-lam + x * math.log(lam) - math.lgamma(x + 1))

@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "message": "Patient Arrival Prediction API is running"})

@app.post("/api/predict")
def predict():
    data = request.get_json(silent=True) or {}
    try:
        hospital = str(data.get("hospital", "My Hospital")).strip()[:100]
        lam = float(data["average_rate"])
        patients = int(data["patients"])
        interval = str(data.get("interval", "hour"))
        if not hospital:
            raise ValueError("Hospital name is required.")
        if not math.isfinite(lam) or lam < 0 or lam > 10000:
            raise ValueError("Average arrival rate must be between 0 and 10,000.")
        if patients < 0 or patients > 10000:
            raise ValueError("Patient count must be between 0 and 10,000.")
        if interval not in {"hour", "shift", "day"}:
            raise ValueError("Choose hour, shift, or day.")
    except (KeyError, TypeError, ValueError) as exc:
        return jsonify({"error": str(exc) or "Please enter valid values."}), 400

    probability = poisson_probability(lam, patients)
    # Expected value and standard deviation are both lambda for a Poisson distribution.
    result = {
        "hospital": hospital,
        "average_rate": lam,
        "patients": patients,
        "interval": interval,
        "probability": probability,
        "percentage": probability * 100,
        "expected_patients": lam,
        "standard_deviation": math.sqrt(lam)
    }

    with db() as conn:
        cur = conn.execute("""
            INSERT INTO predictions
            (hospital, average_rate, patients, interval, probability, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (hospital, lam, patients, interval, probability, datetime.now().isoformat(timespec="seconds")))
        result["id"] = cur.lastrowid

    return jsonify(result)

@app.get("/api/history")
def history():
    with db() as conn:
        rows = conn.execute("""
            SELECT id, hospital, average_rate, patients, interval, probability, created_at
            FROM predictions ORDER BY id DESC LIMIT 20
        """).fetchall()
    return jsonify([dict(row) for row in rows])

@app.delete("/api/history")
def clear_history():
    with db() as conn:
        conn.execute("DELETE FROM predictions")
    return jsonify({"message": "Prediction history cleared."})

if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="127.0.0.1", port=5000)
