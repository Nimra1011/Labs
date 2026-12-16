"""Week 1 introductory script for AI-216."""
import numpy as np
import sys

print("Name: Nimra Sayyad")
print("Student ID: 10601")
print(f"Python Version: {sys.version}")

print("\nWhat Programming for AI means to me:")
print("Programming helps me solve problems using computers and AI.")
print("It allows me to build, test, and improve AI-based solutions.")
print("I am learning Git and GitHub as part of my AI engineering journey.")



# Each row is one observation; each column is one feature.
features = np.array([
    [20, 150],
    [24, 200],
    [22, 180]
], dtype=float)

feature_means = features.mean(axis=0)
centered_features = features - feature_means

print("Means:", feature_means)
print("Centered shape:", centered_features.shape)
print(centered_features)