import numpy as np
class NeuralLayer:
    def __init__(self,in_features,out_features,activation="relu"):
        self.in_features = in_features
        self.out_features = out_features
        self.activation = activation
        self.W = np.random.randn(in_features,out_features)
        self.b = np.zeros(out_features)
        self.activation = activation
    def forward(self,X):
        Z = X @ self.W + self.b
        if self.activation == "relu":
            Z[Z<0] = 0
        return Z 
    def __repr__(self):
        return f'(Linear {self.in_features} -> {self.out_features}, activation={self.activation})'


a = NeuralLayer(3,4,"relu")

X = np.random.randn(5,3)


print(a)

print(a.forward(X).shape)
