from datetime import datetime

def send_email_alert(data, severity):

    alert_message = f"""
=====================================
AI HEALTHCARE ALERT
Time: {datetime.now()}

Patient Data:
Age: {data['age']}
Sex: {data['sex']}
Blood Pressure: {data['blood_pressure']}
Cholesterol: {data['cholesterol']}
Heart Rate: {data['heart_rate']}

Severity Level: {severity}
=====================================
"""

    print("📧 ALERT GENERATED")
    print(alert_message)

    # Save alert to file
    with open("alerts.log", "a") as file:
        file.write(alert_message)