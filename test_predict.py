from predict import predict_heart_disease

sample = {
    "age": 63,
    "sex": 1,
    "cp": 3,
    "trestbps": 145,
    "chol": 233,
    "fbs": 1,
    "restecg": 0,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 2.3,
    "slope": 0,
    "ca": 0,
    "thal": 1
}

prediction, confidence, probability = predict_heart_disease(sample)

print(f"Prediction : {prediction}")
print(f"Confidence : {confidence:.2%}")
print(f"Probabilities : {probability}")