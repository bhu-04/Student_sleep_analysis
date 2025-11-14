import numpy as np

def safe_div(a, b):
    return a / b if (b and not np.isnan(b)) else np.nan

def standardize_column_names(df):
    df.columns = [c.strip() for c in df.columns]
    return df

def calculate_sleep_deficit(sleep_duration):
    return 8.0 - sleep_duration

def calculate_screen_to_study_ratio(screen_time, study_hours):
    return safe_div(screen_time, study_hours)

def calculate_sleep_consistency(weekday_sleep_start, weekend_sleep_start):
    # Assuming inputs are decimal hours like 14.16
    try:
        diff = abs(float(weekday_sleep_start) - float(weekend_sleep_start))
        # Adjust if difference > 12 (wrap around)
        return diff if diff <= 12 else 24 - diff
    except Exception:
        return np.nan

def create_high_performer_flag(cgpa):
    return (cgpa >= 9.0).astype(int) if cgpa is not None else np.nan
