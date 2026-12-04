#!/usr/bin/env python3
"""
Degassing calculator for specialty coffee.

Based on real medium-roast practice:
- Espresso washed: 7+ days
- Filter washed anaerobic: 8+ days
- Filter co-fermented / anaerobic: 10+ days

Usage:
    python degassing_calculator.py
"""

from datetime import datetime, timedelta
from typing import Dict

# Minimum rest days by process (medium roast)
DEGASSING_RULES: Dict[str, int] = {
    "espresso_washed": 7,
    "espresso_natural": 8,
    "filter_washed": 7,
    "filter_washed_anaerobic": 8,
    "filter_anaerobic": 10,
    "filter_coferment": 10,
    "medium_default": 7,
}

def calculate_degassing(
    roast_date: str,
    process_type: str = "medium_default",
    today: datetime | None = None,
) -> dict:
    """
    Calculate when a roast is ready to pack.

    Args:
        roast_date: YYYY-MM-DD
        process_type: key from DEGASSING_RULES
        today: optional datetime (defaults to now)

    Returns:
        Dictionary with ready date, days left, and status.
    """
    roast = datetime.strptime(roast_date, "%Y-%m-%d")
    days_needed = DEGASSING_RULES.get(process_type, 7)
    ready_date = roast + timedelta(days=days_needed)

    if today is None:
        today = datetime.now()

    days_left = (ready_date.date() - today.date()).days

    return {
        "roast_date": roast_date,
        "process_type": process_type,
        "days_needed": days_needed,
        "ready_on": ready_date.strftime("%Y-%m-%d"),
        "days_left": max(days_left, 0),
        "ready": days_left <= 0,
        "status": "READY" if days_left <= 0 else f"{days_left} days left",
    }


def example_runs():
    """Print a few real-world style examples."""
    examples = [
        ("2026-12-01", "espresso_washed", "Bolivia Los Yungas – espresso"),
        ("2026-12-01", "filter_washed_anaerobic", "Bolivia Kantutani – filter"),
        ("2026-12-02", "filter_coferment", "Colombia Nitro – filter"),
        ("2026-11-28", "espresso_washed", "Brazil Cerrado – already rested"),
    ]

    print("=== Degassing Calculator Examples ===\n")
    for roast_date, process, label in examples:
        result = calculate_degassing(roast_date, process)
        print(f"{label}")
        print(f"  Roast date : {result['roast_date']}")
        print(f"  Process    : {result['process_type']} ({result['days_needed']} days)")
        print(f"  Ready on   : {result['ready_on']}")
        print(f"  Status     : {result['status']}")
        print()


if __name__ == "__main__":
    example_runs()

    # Interactive example
    print("--- Custom check ---")
    custom = calculate_degassing("2026-12-04", "filter_anaerobic")
    print(custom)
