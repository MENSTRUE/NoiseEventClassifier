import torch
from torch import nn

class Head(nn.Module):
    """Exact architecture used by Day48 V4 Kaggle notebook."""
    def __init__(self, dim: int, classes: int, hidden: int = 512, drop: float = 0.35):
        super().__init__()
        self.net = nn.Sequential(
            nn.LayerNorm(dim), nn.Linear(dim, hidden), nn.GELU(),
            nn.Dropout(drop), nn.Linear(hidden, classes)
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)
