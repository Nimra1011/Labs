#Part A: Convert temperatures from Celsius to Fahrenheit using a for loop
temperatures_c = [0.0, 10.0, 22.5, 30.0, 40.0]
temp_f = []
for temperature_c in temperatures_c:
    temperature_f = (temperature_c * 9/5) + 32
    temp_f.append(temperature_f)

print(f"Temperatures in Fahrenheit: {temp_f}")

#Convert temperatures from Celsius to Fahrenheit using vectorization
import numpy as np
Temperatures_c = np.array([0.0, 10.0, 22.5, 30.0, 40.0])
Temperature_f = (Temperatures_c * 9/5) + 32
print(Temperature_f)

print("same Results:", np.allclose(temp_f, Temperature_f))

#Part B
base_scores = np.array([0.70, 0.82, 0.91, 0.77])
score_adjustments = np.array([0.03, -0.02, 0.01, 0.05])
adjusted_scores=base_scores + score_adjustments
print(f"Adjusted Scores: {adjusted_scores}")
print(f"Maximum Adjusted Score: {adjusted_scores.max()}")
print(f"Minimum Adjusted Score: {adjusted_scores.min()}")
print(f"Mean Adjusted Score: {adjusted_scores.mean()}")

#Part C
pixels = np.array([0, 64, 128, 255], dtype=np.uint8)
print(pixels.dtype)
pixels_float = pixels.astype(float)
pixel_scales = pixels_float/255
print(pixel_scales)
print(pixel_scales.dtype)