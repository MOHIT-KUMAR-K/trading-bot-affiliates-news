import pandas as pd
def load_signals(path):
    # For now expect a Parquet with index 'date' and columns tickers
    df = pd.read_parquet(path)
    df.index = pd.to_datetime(df.index)
    return df.stack().rename('score').unstack().T  # keep consistent shape (dates x tickers)

def load_returns(path):
    df = pd.read_parquet(path)
    df.index = pd.to_datetime(df.index)
    return df
