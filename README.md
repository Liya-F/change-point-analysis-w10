# Brent Crude Oil Price Change Point Analysis

This project investigates structural changes in Brent crude oil prices in response to major geopolitical and economic events. The core objective is to detect significant change points in the time series and correlate them with real-world impactful events.

---

## Project Structure

```
.
├── data/                      # Contains raw datasets
│   ├── brent_oil_prices.csv
│   └── key_events.csv
├── src/                       # Source code modules
│   ├── data_loader.py
│   ├── event_alignment.py
│   ├── change_point.py
│   ├── time_series_utils.py
│   ├── visualization.py
│   └── config.py
├── notebooks/                 # Exploratory and results notebooks
│   ├── 01_exploratory_analysis.ipynb
│   ├── 02_stationarity_tests.ipynb
│   ├── 03_change_point_detection.ipynb
│   ├── 04_event_alignment_analysis.ipynb
│   └── 05_final_analysis.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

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

## Status

✅ Task 1 complete (foundation laid)  
