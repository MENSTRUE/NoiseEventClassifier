import torch
from app.inference.head import Head

def test_head_dimensions():
    net = Head(2048, 10).eval()
    with torch.no_grad():
        y = net(torch.zeros(2, 2048))
    assert y.shape == (2, 10)
