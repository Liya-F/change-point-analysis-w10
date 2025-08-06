import json
from pathlib import Path
from .data_cleaning import load_and_clean_brent_data, load_event_data
from .change_point_detection import detect_change_points
from .event_matching import find_closest_events

def run_pipeline():
    brent_df = load_and_clean_brent_data("data/brent_prices.csv")
    events_df = load_event_data("data/major_events.csv")

    change_dates = detect_change_points(brent_df)
    matched_events = find_closest_events(change_dates, events_df)

    # Save to results folder
    Path("results").mkdir(exist_ok=True)

    # Store change points
    with open("results/change_points.json", "w") as f:
        json.dump([str(d.date()) for d in change_dates], f)

    # Store matched events
    with open("results/matched_events.json", "w") as f:
        json.dump([
            {
                "change_date": str(d['change_date'].date()),
                "event": d['event'],
                "event_date": str(d['event_date'].date()),
                "description": d['description'],
                "days_diff": d['days_diff']
            } for d in matched_events
        ], f)
