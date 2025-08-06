import pandas as pd

def load_and_clean_brent_data(path):
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date')
    df = df[['Date', 'Close']].dropna()
    df = df.rename(columns={'Close': 'Brent_Price'})
    return df

def load_event_data(path):
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Date'])
    return df
