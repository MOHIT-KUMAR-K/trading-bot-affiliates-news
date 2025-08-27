import pandas as pd
import numpy as np
from portfolio import rebalance
from data_loader import load_signals, load_returns

def run_backtest(config):
    signals = load_signals(config['signals_path'])
    returns = load_returns(config['returns_path'])

    pnl = []
    w_prev = None
    for day in sorted(signals.index.unique()):
        mu = signals.loc[day]  # expected return scores (Series indexed by ticker)
        w = rebalance(mu, config, w_prev)
        if w_prev is None:
            pnl_day = 0.0
        else:
            r = returns.loc[day].reindex(w_prev.index).fillna(0.0)
            pnl_day = float((w_prev * r).sum())
        pnl.append({'day': day, 'pnl': pnl_day})
        w_prev = w
    df_pnl = pd.DataFrame(pnl).set_index('day')
    return df_pnl
