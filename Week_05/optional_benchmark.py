import time
import numpy as np

values_list = list(range(200_000))
values_array = np.array(values_list, dtype=float)

RUNS = 5

list_times = []
array_times = []

for _ in range(RUNS):
    start = time.perf_counter()
    list_result = [value * 2 for value in values_list]
    end = time.perf_counter()
    list_times.append(end - start)

    start = time.perf_counter()
    array_result = values_array * 2
    end = time.perf_counter()
    array_times.append(end - start)

print("List times (s): ", [round(t, 6) for t in list_times])
print("NumPy times (s):", [round(t, 6) for t in array_times])
print("List average (s): ", sum(list_times) / RUNS)
print("NumPy average (s):", sum(array_times) / RUNS)

print("Same results:", np.allclose(list_result, array_result))