import numpy as np

#[temperature_C, humidity_percent, vibration_score]

sensor_features = np.array([
    [20.0, 45.0, 0.30],
    [24.0, 52.0, 0.55],
    [27.0, 61.0, 0.70],
    [30.0, 72.0, 0.85]
])

#Part A
Shape = sensor_features.shape
Row_Shape = sensor_features.shape[0]     # row shape
Column_Shape = sensor_features.shape[1]     # column Shape
Dimensions = sensor_features.ndim
Size  = sensor_features.size
Data_Type = sensor_features.dtype
print(Shape , Row_Shape , Column_Shape , Dimensions , Size , Data_Type , sep="\n")

# axis 0 = rows = observations (4 readings, har row ek poori measurement)
# axis 1 = columns = features (temperature_C, humidity_percent, vibration_score)


#Part B
print(sensor_features[0]) # first row
print(sensor_features[3,2]) # fourth row, third column
print(sensor_features[:3])   #first three rows
print(sensor_features[:,1:3])  # second & third column
temperatures = sensor_features[:, 0]      # first column
humidity_column = sensor_features[:, 1:2]     # second column with 2D shape
print("Temperatures:", temperatures, temperatures.shape)
print("Humidity column:", humidity_column, humidity_column.shape)

#Part C
values = np.arange(1, 13)
print(values)
print(values.reshape(4,3))

single_feature = np.array([10, 20, 30, 40])
print(single_feature)
print(single_feature.reshape(4,1))
