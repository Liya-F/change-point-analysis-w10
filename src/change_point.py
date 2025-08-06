import numpy as np
import pandas as pd
import pymc as pm
import arviz as az
import matplotlib.pyplot as plt
from dateutil.parser import parse
import csv
from typing import Union

def clean_and_parse_dates(date_series):
    cleaned_dates = []

    for date_str in date_series:
        # Basic cleaning: strip whitespace
        if isinstance(date_str, str):
            date_str = date_str.strip()
        else:
            # If not a string (NaN?), keep as is
            cleaned_dates.append(pd.NaT)
            continue
        
        # Try to parse the date using dateutil parser (very flexible)
        try:
            parsed_date = parse(date_str, dayfirst=True)
            cleaned_dates.append(parsed_date)
        except Exception:
            # If parsing fails, append NaT
            cleaned_dates.append(pd.NaT)
    
    return pd.Series(cleaned_dates)


def load_brent_data(filepath: str, start_date: str = "2010-01-01") -> pd.DataFrame:
    df = pd.read_csv(filepath)
    
    # Clean & parse dates robustly
    df['Date'] = clean_and_parse_dates(df['Date'])
    
    # Drop rows where date couldn't be parsed
    df = df.dropna(subset=['Date'])
    
    # Filter dates and sort
    df = df[df['Date'] >= pd.to_datetime(start_date)].sort_values('Date').reset_index(drop=True)
    
    # Calculate log returns
    df['Log_Returns'] = np.log(df['Price']).diff()
    
    return df


def plot_prices(df: pd.DataFrame) -> None:
    plt.figure(figsize=(14, 5))
    plt.plot(df['Date'], df['Price'], label='Brent Price')
    plt.title('Brent Oil Price Over Time')
    plt.xlabel('Date')
    plt.ylabel('USD per Barrel')
    plt.grid(True)
    plt.legend()
    plt.show()


def plot_log_returns(df: pd.DataFrame) -> None:
    plt.figure(figsize=(14, 4))
    plt.plot(df['Date'], df['Log_Returns'])
    plt.title('Log Returns of Brent Oil Prices')
    plt.xlabel('Date')
    plt.ylabel('Log Return')
    plt.grid(True)
    plt.show()


def build_and_run_model(returns: np.ndarray):
    n = len(returns)

    with pm.Model() as model:
        tau = pm.DiscreteUniform('tau', lower=0, upper=n)

        mu_1 = pm.Normal('mu_1', mu=0, sigma=1)
        mu_2 = pm.Normal('mu_2', mu=0, sigma=1)
        sigma_1 = pm.HalfNormal('sigma_1', sigma=1)
        sigma_2 = pm.HalfNormal('sigma_2', sigma=1)

        mu = pm.math.switch(tau >= np.arange(n), mu_1, mu_2)
        sigma = pm.math.switch(tau >= np.arange(n), sigma_1, sigma_2)

        obs = pm.Normal('obs', mu=mu, sigma=sigma, observed=returns)

        trace = pm.sample(2000, tune=1000, target_accept=0.95, return_inferencedata=True)

    return trace


def summarize_and_plot_trace(trace):
    az.plot_trace(trace, var_names=['mu_1', 'mu_2', 'sigma_1', 'sigma_2', 'tau'])
    plt.show()
    summary = az.summary(trace, var_names=['mu_1', 'mu_2', 'sigma_1', 'sigma_2', 'tau'])
    return summary


def extract_change_point(df: pd.DataFrame, trace):
    tau_samples = trace.posterior['tau'].values.flatten()
    most_likely_tau = int(np.median(tau_samples))
    change_date = df.iloc[most_likely_tau]['Date']
    return change_date, tau_samples, most_likely_tau


def plot_change_point(df: pd.DataFrame, change_date: pd.Timestamp):
    plt.figure(figsize=(14, 5))
    plt.plot(df['Date'], df['Price'], label='Brent Price')
    plt.axvline(change_date, color='red', linestyle='--', label='Detected Change Point')
    plt.title('Brent Oil Prices with Change Point')
    plt.xlabel('Date')
    plt.ylabel('USD per Barrel')
    plt.legend()
    plt.grid(True)
    plt.show()


def quantify_impact(trace):
    mu_1_samples = trace.posterior['mu_1'].values.flatten()
    mu_2_samples = trace.posterior['mu_2'].values.flatten()
    diff = mu_2_samples - mu_1_samples
    prob_increase = np.mean(diff > 0)

    print(f"There is a {prob_increase * 100:.2f}% probability that the mean return increased after the change point.")

    plt.figure(figsize=(8, 4))
    plt.hist(diff, bins=50, color='skyblue')
    plt.axvline(0, color='red', linestyle='--')
    plt.title('Posterior of Mean Difference (mu_2 - mu_1)')
    plt.xlabel('Mean Difference')
    plt.ylabel('Frequency')
    plt.grid(True)
    plt.show()

    return prob_increase, diff

def clean_and_parse_datess(date_series: Union[pd.Series, list]) -> pd.Series:
    """
    Try to clean and parse a series of date strings.
    """
    # Try parsing with dayfirst=True and fallback to individual parsing
    try:
        cleaned = pd.to_datetime(date_series, errors="coerce", dayfirst=True)
    except Exception as e:
        print(f"Initial date parsing failed: {e}")
        cleaned = pd.to_datetime(date_series, format='mixed', errors="coerce")

    return cleaned



def load_key_events(filepath: str) -> pd.DataFrame:
    """
    Load the key events CSV with properly quoted fields.
    Assumes CSV is now fixed and clean.
    """
    df = pd.read_csv(filepath)
    df['Date'] = clean_and_parse_datess(df['Date'])
    df = df.dropna(subset=['Date'])
    return df


def find_closest_event(change_date: pd.Timestamp, events_df: pd.DataFrame) -> pd.Series:
    events_df['days_diff'] = (events_df['Date'] - change_date).abs()
    closest = events_df.loc[events_df['days_diff'].idxmin()]
    return closest
