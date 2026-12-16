import numpy as np

#Part A
readings = np.array([10, 20, 30, 40, 50])
slice = readings[:3]
slice[0] = 999
print(readings)
print(slice)

#Part B
readings2 = np.array([10, 20, 30, 40, 50])
slice2 = readings2[:3].copy()
slice2[0] = 999
print(readings2)
print(slice2)

#Part C
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
a = matrix[:2,:2]
a[0,0]= 999
print("without copy")
print(matrix)
print(a)

b = matrix[:2,:2].copy()
b[0,0]= 111
print("with copy")
print(matrix)
print(b)
