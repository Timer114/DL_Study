import torch

x = torch.arange(12)

print(x, x.shape, x.numel())

x = x.reshape(3,4)

print(x, x.shape, x.numel())

x = torch.arange(12, dtype=torch.float32).reshape((3,4))
y = torch.tensor([[2.0,1,4,3],[1,2,3,4]])
print(torch.cat((x, y), dim=0))

print(x.sum())