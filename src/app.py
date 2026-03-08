from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    host="localhost",
    database="healthcare_ai",
    user="postgres",
    password="1192"
)

@app.route("/")
def home():
    return "Healthcare Monitoring API Running"

@app.route("/anomalies")
def get_anomalies():

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patient_anomalies LIMIT 20")

    rows = cursor.fetchall()

    data = []

    for r in rows:
        data.append({
            "patient_id": r[1],
            "age": r[2],
            "blood_pressure": r[3],
            "cholesterol": r[4],
            "heart_rate": r[5],
            "score": r[6],
            "severity": r[7]
        })

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)