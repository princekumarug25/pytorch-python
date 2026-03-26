import numpy as np
np.random.seed(0)

X = np.random.randn(5,3)

W = np.random.randn(3,4)

b = np.zeros((4,))

Z = X@W + b 
print(Z.shape)
Z[Z < 0] = 0
count = np.sum(Z == 0)
print(f"Z shape: {Z.shape}")
print(f"values clipped to 0: {count}")
