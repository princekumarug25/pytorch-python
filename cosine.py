import numpy as np

def cosine_similarity(A,B):
    return np.dot(A,B)/((np.linalg.norm(A))*(np.linalg.norm(B)))

a1 = np.array([1.0, 0.0, 0.0])
b1 = np.array([1.0, 0.0, 0.0])   # identical → should be 1.0

a2 = np.array([1.0, 0.0, 0.0])
b2 = np.array([0.0, 1.0, 0.0])   # orthogonal → should be 0.0

a3 = np.array([1.0, 2.0, 3.0])
b3 = np.array([4.0, 5.0, 6.0])   # similar → should be ~0.9746



print(f'similarity(a1,b1) = {cosine_similarity(a1,b1):.4f}')
print(f'similarity(a2,b2) = {cosine_similarity(a2,b2):.4f}')
print(f'similarity(a3,b3) = {cosine_similarity(a3,b3):.4f}')