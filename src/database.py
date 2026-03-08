import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="healthcare_ai",
    user="postgres",
    password="1192"
)

cursor = conn.cursor()

def save_anomaly(data, score, severity):

    cursor.execute(
        """
        INSERT INTO patient_anomalies
        (patient_id, age, blood_pressure, cholesterol, heart_rate, anomaly_score, severity)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            data["patient_id"],
            data["age"],
            data["blood_pressure"],
            data["cholesterol"],
            data["heart_rate"],
            score,
            severity
        )
    )

    conn.commit()