import pandas as pd
import numpy as np

def rebalance(mu, config, w_prev):
    # mu: pandas Series (expected returns)
    # simple vol-scaled long-only sizing with caps
    max_pos = config.get('max_position_size', 0.02)
    # normalize mu to weights
    scores = mu.copy().fillna(0.0)
    if scores.abs().sum() == 0:
        return pd.Series(dtype=float)
    raw = scores / scores.abs().sum()
    raw = raw.clip(-max_pos, max_pos)
    # ensure sum of abs weights <= 1 - cash_buffer
    cash_buffer = config.get('cash_buffer', 0.01)
    scale = (1 - cash_buffer) / raw.abs().sum()
    w = raw * scale
    return w
