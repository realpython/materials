import numpy as np
import torch

x = np.array([[2.0, 4.0, 6.0]])
y = np.array([[1.0], [3.0], [5.0]])

m = torch.mul(torch.from_numpy(x), torch.from_numpy(y))

print(m.numpy())
