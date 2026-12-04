#!/usr/bin/env python3
"""
Weekly Report Generator for specialty coffee shops.

Reads simple roast and sales data and produces a short operational summary:
- Coffee roasted this week
- Coffee used (from sales)
- Estimated remaining stock
- Batches ready to pack
- Recommendation for next week

This is a standalone example. In a real setup it would read from CSV or Google Sheets.
"""

from datetime import datetime, timedelta
from typing import List, Dict


def generate_weekly_report(
    roasted_kg: float,
    used_kg: float,
    previous_stock_kg: float,
    batches_ready: List[str],
    batches_pending: List[str],
) -> Dict:
    """
    Generate a simple weekly operational report.
    """
    remaining_stock = round(previous_stock_kg + roasted_kg - used_kg, 2)
    waste_estimate = round(max(roasted_kg - used_kg, 0) * 0.05, 2)  # rough 5% if over-roasted

    if remaining_stock < 8:
        recommendation = "Roast more next week. Stock is getting low."
    elif remaining_stock > 20:
        recommendation = "Stock is high. Reduce roasting next week."
    else:
        recommendation = "Stock looks balanced. Maintain current roasting level."

    return {
        "roasted_kg": roasted_kg,
        "used_kg": used_kg,
        "previous_stock_kg": previous_stock_kg,
        "remaining_stock_kg": remaining_stock,
        "waste_estimate_kg": waste_estimate,
        "batches_ready": batches_ready,
        "batches_pending": batches_pending,
        "recommendation": recommendation,
    }


def print_report(report: Dict):
    print("=== Weekly Coffee Report ===\n")
    print(f"Roasted this week     : {report['roasted_kg']} kg")
    print(f"Used this week        : {report['used_kg']} kg")
    print(f"Previous stock        : {report['previous_stock_kg']} kg")
    print(f"Remaining stock       : {report['remaining_stock_kg']} kg")
    print(f"Estimated waste       : {report['waste_estimate_kg']} kg")
    print()
    print("Batches ready to pack:")
    if report["batches_ready"]:
        for b in report["batches_ready"]:
            print(f"  - {b}")
    else:
        print("  None")
    print()
    print("Batches still resting:")
    if report["batches_pending"]:
        for b in report["batches_pending"]:
            print(f"  - {b}")
    else:
        print("  None")
    print()
    print(f"Recommendation: {report['recommendation']}")


def example():
    report = generate_weekly_report(
        roasted_kg=24.0,
        used_kg=18.5,
        previous_stock_kg=12.0,
        batches_ready=["Batch 32-0001 (Los Yungas style)", "Batch 22-0003"],
        batches_pending=["Batch 43-0002 (resting until 12 Dec)"],
    )
    print_report(report)


if __name__ == "__main__":
    example()
