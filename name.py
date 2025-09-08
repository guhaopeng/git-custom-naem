import torch
from torch import nn

a = torch.randn(1, 3, 224, 224)
for i in a:
    print(i)
    print(i.shape)