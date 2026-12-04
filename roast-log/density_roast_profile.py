#!/usr/bin/env python3
"""
Bean density and roast profile guidance for specialty coffee.

Density (measured with a densimeter) influences:
- How the bean takes heat
- Recommended development time ratio (DTR)
- Expected weight loss
- Degassing behavior

Higher density beans generally need more development and degas slower.
"""

from typing import Dict

# Approximate guidance for medium roasts based on density (g/L or relative densimeter reading)
# These are practical ranges, not absolute rules.

DENSITY_GUIDE: Dict[str, dict] = {
    "low": {
        "range": "< 60",
        "dtr_suggestion": "16–18%",
        "expected_loss": "12–14%",
        "degassing_note": "Faster degassing. Can be used a bit earlier.",
        "heat_note": "Takes heat quickly. Watch for tipping or scorching.",
    },
    "medium": {
        "range": "60–65",
        "dtr_suggestion": "18–20%",
        "expected_loss": "13–15%",
        "degassing_note": "Standard degassing for the process.",
        "heat_note": "Balanced heat absorption.",
    },
    "high": {
        "range": "> 65",
        "dtr_suggestion": "19–22%",
        "expected_loss": "14–16%",
        "degassing_note": "Slower degassing. Give extra rest if possible.",
        "heat_note": "Denser beans. Needs more energy to develop fully.",
    },
}


def analyze_density(density: float) -> dict:
    """
    Analyze a densimeter reading and return roast + degassing guidance.

    density: numeric reading (example: 63.5)
    """
    if density < 60:
        category = "low"
    elif density <= 65:
        category = "medium"
    else:
        category = "high"

    guide = DENSITY_GUIDE[category]

    return {
        "density": density,
        "category": category,
        "range": guide["range"],
        "suggested_dtr": guide["dtr_suggestion"],
        "expected_weight_loss": guide["expected_loss"],
        "degassing_note": guide["degassing_note"],
        "heat_behavior": guide["heat_note"],
    }


def examples():
    print("=== Bean Density & Roast Profile Guidance ===\n")

    samples = [58.5, 62.9, 64.2, 67.1]

    for d in samples:
        r = analyze_density(d)
        print(f"Density: {r['density']}  →  {r['category'].upper()} ({r['range']})")
        print(f"  Suggested DTR          : {r['suggested_dtr']}")
        print(f"  Expected weight loss   : {r['expected_weight_loss']}")
        print(f"  Heat behavior          : {r['heat_behavior']}")
        print(f"  Degassing note         : {r['degassing_note']}")
        print()


if __name__ == "__main__":
    examples()

    print("--- Custom ---")
    print(analyze_density(63.3))
