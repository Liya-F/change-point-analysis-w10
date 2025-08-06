# Brent Crude Oil Price Change Point Analysis

This project investigates structural changes in Brent crude oil prices in response to major geopolitical and economic events. The core objective is to detect significant change points in the time series and correlate them with real-world impactful events.

---

## Setup Instructions

1. **Clone the repository**  
   ```bash
   git clone <your-repo-url>
   cd <your-repo-name>
   ```

2. **Create virtual environment and install dependencies**  
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
   pip install -r requirements.txt
   ```

3. **Data Placement**  
   Place `brent_oil_prices.csv` and `key_events.csv` in the `data/` directory.

---

## Key Tasks

- Analyze the time series for trend and stationarity
- Apply change point detection models (Bayesian, PELT, etc.)
- Align detected changes with major oil market events
- Visualize price series, change points, and event overlays
- Summarize findings for stakeholders

---

## Models and Concepts

This project involves:
- Time series decomposition
- Stationarity testing (ADF, KPSS)
- Change point detection
- Event alignment for causal inference discussion

---

## Output

The final output includes:
- A report of major detected shifts in Brent oil prices
- Visual correlations with real-world events
- A reproducible pipeline for analysis and visualization

---

