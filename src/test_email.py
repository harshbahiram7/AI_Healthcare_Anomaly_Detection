from email_alert import send_email_alert

data = {
    "age": 60,
    "blood_pressure": 150,
    "cholesterol": 250,
    "heart_rate": 120
}

send_email_alert(data,"HIGH")