import numpy as np

feature_matrix = np.array([
    [10.0, 100.0, 5.0],
    [20.0, 150.0, 5.0],
    [30.0, 200.0, 5.0],
    [40.0, 250.0, 5.0]
])

# 1. Mins, maxs, spans
column_mins = feature_matrix.min(axis=0)
column_maxs = feature_matrix.max(axis=0)
column_spans = column_maxs - column_mins

print("Column mins:", column_mins)
print("Column maxs:", column_maxs)
print("Column spans:", column_spans)

# 2. Zero span ko 1 se badlo (0 / 0 se bachne ke liye)
safe_spans = np.where(column_spans == 0, 1, column_spans)

# 3. Scaling (broadcasting)
scaled_features = (feature_matrix - column_mins) / safe_spans
print("Scaled features:\n", scaled_features)

# 4. Checks
print("Same shape:", scaled_features.shape == feature_matrix.shape)
print("All finite:", np.isfinite(scaled_features).all())

#Part B
features = np.array([
    [1.0, 2.0],
    [2.0, 3.0],
    [3.0, 4.0]
])
weights = np.array([0.4, 0.6])
bias = 0.5
scores1 = features @ weights + bias
print(scores1)
print(scores1.shape)
scores2=features * weights
print(scores2)
print(scores2.shape)