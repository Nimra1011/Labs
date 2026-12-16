import numpy as np
raw_sensor_data = np.array([
    [21.0, 42.0, 0.30],
    [24.0, 51.0, 0.55],
    [-10.0, 40.0, 0.45],  # invalid temperature
    [26.0, 68.0, 0.80],
    [32.0, 110.0, 0.95],  # invalid humidity
    [28.0, 59.0, 0.72],
    [23.0, 48.0, -0.20],  # invalid vibration
    [30.0, 74.0, 1.00]
], dtype=float)

def clean_sensor_rows(readings):
    temp_ok = (readings[:, 0] >= 0) & (readings[:, 0] <= 50)           # 0 <= temperature_C <= 50
    humidity_ok = (readings[:, 1] >= 0) & (readings[:, 1] <= 100)      # 0 <= humidity_percent <= 100
    vibration_ok = (readings[:, 2] >= 0) & (readings[:, 2] <= 1)       # 0 <= vibration_score <= 1
    valid_rows = temp_ok & humidity_ok & vibration_ok
    return readings[valid_rows]


#Part B
def summarize_features(readings):
    if readings.shape[0] == 0:
        raise ValueError("Cannot summarize: no valid rows in the data.")
    return {
        "mean": readings.mean(axis=0),
        "min": readings.min(axis=0),
        "max": readings.max(axis=0),
    }


def minmax_scale(readings):
    if readings.shape[0] == 0:
        raise ValueError("Cannot scale: no rows in the data.")
    column_mins = readings.min(axis=0)
    column_maxs = readings.max(axis=0)
    column_spans = column_maxs - column_mins
    safe_spans = np.where(column_spans == 0, 1, column_spans)
    return (readings - column_mins) / safe_spans


REVIEW_TEMPERATURE = 27
REVIEW_VIBRATION = 0.70

def flag_for_review(readings):
    high_temperature = readings[:, 0] > REVIEW_TEMPERATURE  # 27 se bara
    high_vibration = readings[:, 2] > REVIEW_VIBRATION    # 0.70 ya zyada
    return high_temperature | high_vibration


