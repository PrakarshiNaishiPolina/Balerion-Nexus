import joblib

model = joblib.load('models/crime_classifier.pkl')

def predict_crime(description):

    prediction = model.predict([description])

    return prediction[0]