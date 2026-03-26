class NeuralLayer:
    def __init__(self,*layer_sizes,activation="relu"):
        self.layer_sizes = layer_sizes
        self.activation = activation
    def forward(self,X):
        