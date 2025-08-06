def find_closest_events(change_dates, events_df):
    matched = []
    for change_date in change_dates:
        closest_event = min(events_df.to_dict('records'),
                            key=lambda x: abs((change_date - x['Date']).days))
        matched.append({
            'change_date': change_date,
            'event': closest_event['Event'],
            'event_date': closest_event['Date'],
            'description': closest_event['Description'],
            'days_diff': abs((change_date - closest_event['Date']).days)
        })
    return matched
