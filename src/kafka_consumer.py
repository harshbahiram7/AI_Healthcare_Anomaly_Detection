import json
import numpy as np
from kafka import KafkaConsumer
from sklearn.ensemble import IsolationForest
from email_alert import send_email_alert
from database import save_anomaly
# Kafka consumer
consumer = KafkaConsumer(
    'health_data',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Listening for patient data...")

training_data = np.array([
    [60,120,200,150],
    [55,130,210,140],
    [50,110,190,160],
    [65,140,220,155],
    [45,115,180,145]
])

model = IsolationForest(contamination=0.1)
model.fit(training_data)

for message in consumer:

    data = message.value

    features = np.array([[
        data["age"],
        data["blood_pressure"],
        data["cholesterol"],
        data["heart_rate"]
    ]])

    prediction = model.predict(features)
    score = model.decision_function(features)

    if prediction == -1:

        if score < -0.2:
            severity = "HIGH"
            save_anomaly(data, score, severity)
        elif score < -0.05:
            severity = "MEDIUM"
        else:
            severity = "LOW"

        print("⚠️ ANOMALY DETECTED")
        print("Patient Data:", data)
        print("Anomaly Score:", score)
        print("Severity:", severity)

        if True:
            send_email_alert(data, severity)

    else:
        print("Normal Data:", data)

