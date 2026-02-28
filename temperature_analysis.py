# temprature
import numpy as np
temps_celsius = np.array([22,25,28,24,26])
celsius = temps_celsius.copy()
fahrenheit = celsius * 1.8 + 32
print(f"Celsius : {celsius}")
print(f"Fahrenheit: {fahrenheit}")
avg_f = np.mean(fahrenheit)
print(f"Average fahrenheit: {avg_f}")

#Task-2
arr = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
print(f"Shape: {np.shape(arr)}")
print(f"Total elements: {np.size(arr)}")
print(f"Highest score: {np.max(arr)}")
print(f"Lowest score: {np.min(arr)}")
print(f"Range: {np.max(arr)-np.min(arr)}")

#Task-3
import numpy as np
import time
​
arr = np.arange(1, 50001)
lst = list(range(1, 50001))
​
# NumPy timing
start = time.time()
numpy_sum = np.sum(arr)
numpy_time = time.time() - start
​
# Python timing
start = time.time()
python_sum = sum(lst)
python_time = time.time() - start
​
print("NumPy sum:", numpy_sum)
print("Python sum:", python_sum)
​
print(f"NumPy time: {numpy_time:.4f} seconds")
print(f"Python time: {python_time:.4f} seconds")
​
if numpy_time > 0:
    print(f"NumPy is {python_time / numpy_time:.2f}x faster")
else:
    print("NumPy time too small to measure")
