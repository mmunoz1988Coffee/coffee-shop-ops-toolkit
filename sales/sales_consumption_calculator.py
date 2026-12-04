#!/usr/bin/env python3
"""
Sales Consumption Calculator for specialty coffee shops.

Estimates how much coffee was used based on:
- Cups sold (default 18 g per cup)
- Whole bean sales (250 g, 500 g, 1 kg)
- Drip bags (12 g each or boxes of 10)
- Staff coffee and waste

Useful to compare against roasted coffee and detect waste or discrepancies.
"""

from typing import Dict

GRAMS_PER_CUP = 18
DRIP_BAG_GRAMS = 12


def calculate_consumption(
    cups: int = 0,
    whole_bean_250g: int = 0,
    whole_bean_500g: int = 0,
    whole_bean_1kg: int = 0,
    drip_bags: int = 0,
    drip_boxes_10: int = 0,
    staff_coffee_g: float = 0,
    waste_g: float = 0,
    grams_per_cup: float = GRAMS_PER_CUP,
) -> Dict:
    """
    Calculate total coffee used in grams and kilograms.
    """
    cup_grams = cups * grams_per_cup
    whole_bean_grams = (
        whole_bean_250g * 250
        + whole_bean_500g * 500
        + whole_bean_1kg * 1000
    )
    drip_grams = drip_bags * DRIP_BAG_GRAMS + drip_boxes_10 * (DRIP_BAG_GRAMS * 10)

    total_grams = cup_grams + whole_bean_grams + drip_grams + staff_coffee_g + waste_g
    total_kg = round(total_grams / 1000, 2)

    return {
        "cups": cups,
        "cup_grams": cup_grams,
        "whole_bean_grams": whole_bean_grams,
        "drip_grams": drip_grams,
        "staff_coffee_g": staff_coffee_g,
        "waste_g": waste_g,
        "total_grams": total_grams,
        "total_kg": total_kg,
    }


def examples():
    print("=== Sales Consumption Calculator ===\n")

    # Example day
    day = calculate_consumption(
        cups=120,
        whole_bean_250g=4,
        whole_bean_500g=2,
        whole_bean_1kg=1,
        drip_bags=15,
        drip_boxes_10=3,
        staff_coffee_g=80,
        waste_g=40,
    )

    print("Example day:")
    print(f"  Cups (120 x 18g)     : {day['cup_grams']} g")
    print(f"  Whole bean           : {day['whole_bean_grams']} g")
    print(f"  Drip bags            : {day['drip_grams']} g")
    print(f"  Staff + waste        : {day['staff_coffee_g'] + day['waste_g']} g")
    print(f"  TOTAL                : {day['total_kg']} kg")
    print()

    # Weekly example
    weekly_cups = 120 * 6  # 6 days
    weekly = calculate_consumption(
        cups=weekly_cups,
        whole_bean_250g=20,
        whole_bean_500g=8,
        whole_bean_1kg=5,
        drip_boxes_10=12,
        staff_coffee_g=400,
        waste_g=200,
    )
    print("Example week (approx):")
    print(f"  TOTAL                : {weekly['total_kg']} kg")


if __name__ == "__main__":
    examples()
