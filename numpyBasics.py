import numpy as np 

arr = np.zeros((3,4))

arr2 = np.arange(2,22,2)


arr3 = np.random.rand(4,4)



print(arr)
print(arr2)

print(f"shape: {(arr3.shape)} ndim: {(arr3.ndim)} size: {(arr3.size)}")

arr4 = arr3.reshape(2,8)

print(arr4.shape)

flat = arr4.reshape(-1)

print(flat.shape)