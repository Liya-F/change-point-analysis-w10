import numpy as np
import pandas as pd
import pymc3 as pm
import arviz as az
import matplotlib.pyplot as plt


def load_brent_data(filepath: str, start_date: str = "2010-01-01") -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'], format='%d-%b-%y')
    df = df[df['Date'] >= start_date].sort_values('Date').reset_index(drop=True)
    df['Log_Returns'] = np.log(df['Price']).diff()
    df.dropna(inplace=True)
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


def load_key_events(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def find_closest_event(change_date: pd.Timestamp, events_df: pd.DataFrame) -> pd.Series:
    events_df['days_diff'] = (events_df['Date'] - change_date).abs()
    closest = events_df.loc[events_df['days_diff'].idxmin()]
    return closest
