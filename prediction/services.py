import pickle
from functools import lru_cache
from pathlib import Path

import pandas as pd
from django.conf import settings


MODEL_PATH = Path(settings.BASE_DIR) / "ml_models" / "rfr_model.pkl"

WEATHER_MAPPING = {
    "clear": 0,
    "windy": 1,
    "snowy": 2,
    "foggy": 3,
    "rainy": 4,
    "rain": 4,
}

VEHICLE_MAPPING = {
    "bike": 0,
    "car": 1,
    "scooter": 2,
    "scooty": 2,
    "bicycle": 3,
}


@lru_cache(maxsize=1)
def load_model():
    with MODEL_PATH.open("rb") as model_file:
        return pickle.load(model_file)


def predict_delivery_minutes(distance, weather, vehicle_type):
    weather_code = WEATHER_MAPPING.get(weather.strip().lower())
    vehicle_code = VEHICLE_MAPPING.get(vehicle_type.strip().lower())
    if weather_code is None:
        raise ValueError("Unsupported weather value.")
    if vehicle_code is None:
        raise ValueError("Unsupported vehicle type.")

    features = pd.DataFrame(
        [[float(distance), weather_code, vehicle_code]],
        columns=["Distance_km", "Weather", "Vehicle_type"],
    )
    prediction = load_model().predict(features)[0]
    return round(float(prediction), 2)
