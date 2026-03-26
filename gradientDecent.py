import numpy as np
np.random.seed(42)
X = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
y = np.array([2.0, 4.0, 6.0, 8.0, 10.0]) 

w = 0.0
lr = 0.001

epochs = 100000

for epoch in range(epochs):
    y_pred = w*X
    loss = np.mean((y - y_pred)**2)
    dw = np.mean(2 * (y - y_pred) * X)
    # print(dw)
    w += lr * dw

    if epoch == 0 or epoch == 9 or epoch == 49 or epoch == 99 or epoch == 99999:
        # print(True)
        print(f"Epoch {epoch + 1} | loss={loss:.4f} | w={w:.4f}")

