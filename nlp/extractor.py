import re

def extract_information(text):

    data = {}

    fir = re.search(r'FIR\s*NO[:\s]*([A-Za-z0-9]+)', text, re.IGNORECASE)
    data['fir_number'] = fir.group(1) if fir else "Not Found"

    date = re.search(r'Date[:\s]*(\d{2}/\d{2}/\d{4})', text, re.IGNORECASE)
    data['date'] = date.group(1) if date else "Not Found"

    victim = re.search(r'Victim Name[:\s]*(.*)', text, re.IGNORECASE)
    data['victim_name'] = victim.group(1).strip() if victim else "Not Found"

    accused = re.search(r'Accused Name[:\s]*(.*)', text, re.IGNORECASE)
    data['accused_name'] = accused.group(1).strip() if accused else "Not Found"

    station = re.search(r'Police Station[:\s]*(.*)', text, re.IGNORECASE)
    data['police_station'] = station.group(1).strip() if station else "Not Found"

    location = re.search(r'Incident Location[:\s]*(.*)', text, re.IGNORECASE)
    data['location'] = location.group(1).strip() if location else "Not Found"

    crime = re.search(r'Crime Type[:\s]*(.*)', text, re.IGNORECASE)
    data['crime_type'] = crime.group(1).strip() if crime else "Not Found"

    return data