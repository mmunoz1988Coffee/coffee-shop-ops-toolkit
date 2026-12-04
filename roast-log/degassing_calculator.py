#!/usr/bin/env python3
"""
Generic degassing calculator for specialty coffee.

Degassing time is influenced by:
- Process
- Variety / plant type
- Altitude
- Soil
- Bean density (optional)

Higher density beans generally degas more slowly.
"""

from datetime import datetime, timedelta
from typing import Dict, Optional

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

ALTITUDE_ADJUSTMENT = {
    "low": -1,
    "medium": 0,
    "high": +1,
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


def density_adjustment(density: Optional[float]) -> int:
    """
    Adjust degassing days based on densimeter reading.
    Low density (<60)  → -1 day
    Medium (60-65)     → 0
    High (>65)         → +1 day
    """
    if density is None:
        return 0
    if density < 60:
        return -1
    if density > 65:
        return +1
    return 0


def calculate_degassing(
    roast_date: str,
    process: str = "washed",
    altitude: str = "medium",
    soil: str = "standard",
    variety: str = "standard",
    density: Optional[float] = None,
    today: datetime | None = None,
) -> dict:
    """
    Calculate recommended rest time.

    density: optional densimeter reading (e.g. 63.5)
    """
    base = BASE_DAYS.get(process, 7)
    days = base
    days += ALTITUDE_ADJUSTMENT.get(altitude, 0)
    days += SOIL_ADJUSTMENT.get(soil, 0)
    days += VARIETY_ADJUSTMENT.get(variety, 0)
    days += density_adjustment(density)

    # Practical range for medium roast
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
        "density": density,
        "density_adjustment": density_adjustment(density),
        "recommended_days": days,
        "ready_on": ready_date.strftime("%Y-%m-%d"),
        "days_left": max(days_left, 0),
        "ready": days_left <= 0,
        "status": "READY" if days_left <= 0 else f"{days_left} days left",
    }


def examples():
    print("=== Degassing Calculator (with Density) ===\n")

    samples = [
        ("2026-12-01", "washed", "medium", "standard", "catuai", 62.9, "Medium density washed"),
        ("2026-12-01", "washed_anaerobic", "high", "volcanic", "bourbon", 67.1, "High density anaerobic"),
        ("2026-12-02", "coferment_anaerobic", "high", "rich_organic", "caturra", 64.2, "Co-ferment medium-high"),
        ("2026-12-01", "washed", "medium", "standard", "standard", None, "No density provided"),
    ]

    for roast_date, process, alt, soil, variety, dens, label in samples:
        r = calculate_degassing(roast_date, process, alt, soil, variety, dens)
        dens_txt = f"{dens}" if dens else "not provided"
        print(f"{label}")
        print(f"  Factors    : {process}, {alt} alt, {soil}, {variety}, density {dens_txt}")
        print(f"  Days       : {r['recommended_days']} (density adj: {r['density_adjustment']:+d})")
        print(f"  Ready on   : {r['ready_on']}")
        print(f"  Status     : {r['status']}")
        print()


if __name__ == "__main__":
    examples()
