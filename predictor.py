import joblib
import numpy as np

model = joblib.load("model/pitstop_model.pkl")

def predict_pit_stop(features):
    features = np.array(features).reshape(1, -1)

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]

    return prediction, probability.max()