import ruptures as rpt
import numpy as np
import pandas as pd

def detect_change_points(df, penalty=8):
    series = df['Brent_Price'].values
    model = rpt.Pelt(model="rbf").fit(series)
    change_indices = model.predict(pen=penalty)

    change_dates = [df.iloc[idx - 1]['Date'] for idx in change_indices if idx < len(df)]
    return change_dates
