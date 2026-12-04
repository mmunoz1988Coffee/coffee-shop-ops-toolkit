#!/usr/bin/env python3
"""
Simple degassing calculator for specialty coffee.
Medium roast defaults based on real shop practice.
"""

from datetime import datetime, timedelta

DEGASSING_DAYS = {
    "espresso_washed": 7,
    "filter_washed_anaerobic": 8,
    "filter_anaerobic": 10,
    "medium_default": 7,
}

def days_ready(roast_date: str, process_type: str = "medium_default") -> dict:
    """
    roast_date: YYYY-MM-DD
    process_type: one of the keys in DEGASSING_DAYS
    """
    roast = datetime.strptime(roast_date, "%Y-%m-%d")
    days_needed = DEGASSING_DAYS.get(process_type, 7)
    ready_date = roast + timedelta(days=days_needed)
    today = datetime.now()
    days_left = (ready_date - today).days

    return {
        "roast_date": roast_date,
        "process_type": process_type,
        "days_needed": days_needed,
        "ready_on": ready_date.strftime("%Y-%m-%d"),
        "days_left": max(days_left, 0),
        "ready": days_left <= 0,
    }

if __name__ == "__main__":
    # Example
    result = days_ready("2026-12-01", "espresso_washed")
    print(result)
