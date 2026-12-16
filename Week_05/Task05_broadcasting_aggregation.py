#Part A
import numpy as np
features = np.array([
    [10.0, 100.0, 1.0],
    [20.0, 200.0, 2.0],
    [30.0, 300.0, 3.0],
    [40.0, 400.0, 4.0]
])
Column_Mean = features.mean(axis=0)
Row_Mean = features.mean(axis=1)
Minimum_Value = features.min(axis=0  )
Maximum_Value = features.max(axis=0)

print("Features_Mean: ", features.mean())
print("Column Mean: ", Column_Mean)
print("Row Mean: ", Row_Mean)
print("Minimum Value: ", Minimum_Value)
print("Maximum Value: ", Maximum_Value)
print(Column_Mean.shape)
print(Row_Mean.shape)
print(Minimum_Value.shape)
print(Maximum_Value.shape)


#Part B
Centered_features = features - Column_Mean
print(Centered_features)
print("centered Features Shape : ",Centered_features.shape)
print("Same Shape: " ,(features.shape==Centered_features.shape))
Centered_Column_Mean = Centered_features.mean(axis=0)
print("All Close to Zero: " ,np.allclose(Centered_Column_Mean,0))

factors = np.array([1.0, 0.01, 10.0])
Scaled_features = features * factors
print(f"Scaled Features: {Scaled_features}")
print("Scaled Feature Shape: ", Scaled_features.shape)


#Part C
row_offsets = np.array([1.0, 2.0, 3.0, 4.0])
try:
    result=row_offsets+features
except ValueError as Error:
     print("Error :", Error)
     

column_row_offsets=row_offsets.reshape(4,1)
print(column_row_offsets.shape)
print(column_row_offsets+features)