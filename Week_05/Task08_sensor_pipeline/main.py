import numpy as np
from sensor_utils import raw_sensor_data, clean_sensor_rows, summarize_features, minmax_scale, flag_for_review


cleaned_data = clean_sensor_rows(raw_sensor_data)
print("Cleaned Data: ", cleaned_data)
print("Raw shape:", raw_sensor_data.shape)
print("Cleaned shape:", cleaned_data.shape)

summary = summarize_features(cleaned_data)
print("Feature means:", summary["mean"])
print("Feature mins:", summary["min"])
print("Feature maxs:", summary["max"])


scaled_data = minmax_scale(cleaned_data)
print("Scaled shape:", scaled_data.shape)
print("Scaled data:\n", scaled_data)


review_flags = flag_for_review(cleaned_data)
print("Review flags:", review_flags)
print("Flagged count:", review_flags.sum())


cleaned_data = clean_sensor_rows(raw_sensor_data)
summary = summarize_features(cleaned_data)
scaled_data = minmax_scale(cleaned_data)
review_flags = flag_for_review(cleaned_data)

total_readings = raw_sensor_data.shape[0]
valid_readings = cleaned_data.shape[0]
invalid_readings = total_readings - valid_readings
flagged_count = review_flags.sum()

print("Raw shape:", raw_sensor_data.shape)
print("Cleaned shape:", cleaned_data.shape)
print("Total readings:", total_readings)
print("Valid readings:", valid_readings)
print("Invalid readings:", invalid_readings)
print("Flagged for review:", flagged_count)


