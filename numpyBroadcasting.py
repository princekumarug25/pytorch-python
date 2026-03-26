import numpy as np
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

arr0 = A - np.mean(A,axis=0)
arr1 = np.sum(A,axis=1)
arr2 = np.max(A,axis=0)
print(arr0)
print(arr1)
print(arr2)

b = [10,20,30]

arr3 = b + A

print(arr3)

print(arr3.shape)