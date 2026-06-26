def predict_severity(crime_type):

    severity_map = {

        "Theft": "Medium",

        "Robbery": "High",

        "Fraud": "Medium",

        "Cyber Crime": "Medium",

        "Assault": "High",

        "Murder": "Critical"

    }

    return severity_map.get(crime_type, "Low")