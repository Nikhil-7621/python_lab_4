import numpy as np

# Input
n = int(input())
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Maximum, Minimum, Mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

# Elements at indices 1, 3, 5, ...
print("Elements at indices 1,3,5,...:", arr[1::2])

# Add 5 to every element
new_arr = arr + 5
print("Array after adding 5:", new_arr)