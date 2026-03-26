import numpy as np
np.random.seed(42)
arr = np.random.randint(0, 100, size=(4, 5))

print(arr[1])
print(arr[2][3])
print(arr[:2,2:])
filterd = arr[arr > 50]
print(filterd)
mask = arr < 20
arr[mask] = 0
print(arr)
