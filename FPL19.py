import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split())))

print("Maximum:", arr.max())
print("Minimum:", arr.min())
print(f"Mean: {arr.mean():.2f}")
print("Elements at odd indices:", arr[1::2].tolist())

shifted = arr + 5
print("Array after adding 5:", shifted.tolist())
