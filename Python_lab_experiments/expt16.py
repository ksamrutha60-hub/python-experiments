# Program to create, append, and remove elements using NumPy  
import numpy as np  
# Step 1: Create a NumPy array 
arr = np.array([10, 20, 30, 40, 50])
print("Original array:", arr)  
# Step 2: Append new elements
arr = np.append(arr, [60, 70]) 
print("Array after appending elements:", arr) 
# Step 3: Remove elements (for example, remove element at index 2)
arr = np.delete(arr, 2)
print("Array after removing element at index 2:", arr) 
