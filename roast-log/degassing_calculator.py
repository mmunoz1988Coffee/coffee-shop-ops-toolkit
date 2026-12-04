#!/usr/bin/env python3
"""
Generic degassing calculator for specialty coffee.

Degassing time is influenced by:
- Process (washed, natural, anaerobic, co-ferment, etc.)
- Variety / plant type
- Altitude (higher altitude = denser beans = slower degassing)
- Soil and growing conditions (volcanic, rich soils often produce denser beans)

This script gives a practical starting point for medium roasts.
Adjust the base days according to your own cupping and experience.
"""

from datetime import datetime, timedelta
from typing import Dict

# Base rest days for medium roast by process
BASE_DAYS: Dict[str, int] = {
    "washed": 7,
    "natural": 8,
    "honey": 8,
    "washed_anaerobic": 8,
    "natural_anaerobic": 9,
    "coferment_anaerobic": 10,
    "anaerobic": 10,
}

# Adjustments
ALTITUDE_ADJUSTMENT = {
    "low": -1,      # < 1200 masl
    "medium": 0,    # 1200–1600 masl
    "high": +1,     # > 1600 masl
}

SOIL_ADJUSTMENT = {
    "standard": 0,
    "volcanic": +1,
    "rich_organic": +1,
}

VARIETY_ADJUSTMENT = {
    "standard": 0,
    "bourbon": +1,
    "geisha": +1,
    "pacamara": +1,
    "caturra": 0,
    "catuai": 0,
}


def calculate_degassing(
    roast_date: str,
    process: str = "washed",
    altitude: str = "medium",
    soil: str = "standard",
    variety: str = "standard",
    today: datetime | None = None,
) -> dict:
    """
    Calculate recommended rest time based on coffee characteristics.

    Args:
        roast_date: YYYY-MM-DD
        process: washed, natural, honey, washed_anaerobic, coferment_anaerobic, etc.
        altitude: low, medium, high
        soil: standard, volcanic, rich_organic
        variety: standard, bourbon, geisha, pacamara, caturra, catuai
    """
    base = BASE_DAYS.get(process, 7)
    days = base
    days += ALTITUDE_ADJUSTMENT.get(altitude, 0)
    days += SOIL_ADJUSTMENT.get(soil, 0)
    days += VARIETY_ADJUSTMENT.get(variety, 0)

    # Minimum 5 days, maximum 14 for medium roast practical range
    days = max(5, min(days, 14))

    roast = datetime.strptime(roast_date, "%Y-%m-%d")
    ready_date = roast + timedelta(days=days)

    if today is None:
        today = datetime.now()

    days_left = (ready_date.date() - today.date()).days

    return {
        "roast_date": roast_date,
        "process": process,
        "altitude": altitude,
        "soil": soil,
        "variety": variety,
        "recommended_days": days,
        "ready_on": ready_date.strftime("%Y-%m-%d"),
        "days_left": max(days_left, 0),
        "ready": days_left <= 0,
        "status": "READY" if days_left <= 0 else f"{days_left} days left",
    }


def examples():
    print("=== Generic Degassing Examples (Medium Roast) ===\n")

    samples = [
        ("2026-12-01", "washed", "medium", "standard", "catuai", "Washed medium altitude"),
        ("2026-12-01", "washed_anaerobic", "high", "volcanic", "bourbon", "Washed anaerobic high altitude"),
        ("2026-12-02", "coferment_anaerobic", "high", "rich_organic", "caturra", "Co-ferment anaerobic"),
        ("2026-11-28", "washed", "medium", "standard", "standard", "Already rested example"),
    ]

    for roast_date, process, alt, soil, variety, label in samples:
        r = calculate_degassing(roast_date, process, alt, soil, variety)
        print(f"{label}")
        print(f"  Process + factors : {process}, {alt} altitude, {soil} soil, {variety}")
        print(f"  Recommended days  : {r['recommended_days']}")
        print(f"  Ready on          : {r['ready_on']}")
        print(f"  Status            : {r['status']}")
        print()


if __name__ == "__main__":
    examples()
