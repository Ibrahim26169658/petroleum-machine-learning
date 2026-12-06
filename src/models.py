
import joblib
import pandas as pd


def predict_oil_production(model_path, input_data):
    model = joblib.load(model_path)
    return model.predict(input_data)


def predict_drilling_failure(model_path, input_data):
    model = joblib.load(model_path)
    return model.predict(input_data)


def cluster_wells(model_path, scaler_path, input_data):
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)

    scaled_data = scaler.transform(input_data)

    return model.predict(scaled_data)
