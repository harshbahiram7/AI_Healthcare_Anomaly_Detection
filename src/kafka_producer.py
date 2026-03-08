import pandas as pd
import json
import time
from kafka import KafkaProducer

# Load dataset
data = pd.read_csv("../data/healthcare_dataset.csv")

# Create Kafka Producer
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

topic = "health_data"

print("Streaming patient data to Kafka...")

for index, row in data.iterrows():

    message = {
    "patient_id": index,
    "age": int(row["age"]),
    "sex": 1 if row["sex"] == "Male" else 0,
    "blood_pressure": int(row["trestbps"]),
    "cholesterol": int(row["chol"]),
    "heart_rate": int(row["thalch"])
}

    producer.send(topic, value=message)

    print("Sent:", message)

    time.sleep(1)

producer.flush()