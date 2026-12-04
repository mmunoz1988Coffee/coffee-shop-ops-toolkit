#!/usr/bin/env python3
"""
Blend Calculator for specialty coffee.

Calculates:
- Percentage of each component
- Resulting density of the blend (weighted average)
- Total green weight needed
- Expected roasted weight based on typical medium-roast loss

Density of a blend is a weighted average of the individual densities.
Weight loss is estimated using a typical medium-roast percentage (user can adjust).
"""

from typing import List, Dict

# Typical weight loss ranges for medium roast (practical values)
# These are common industry ranges, not exact predictions.
TYPICAL_LOSS_PERCENT = {
    "light": 12.0,
    "medium": 14.5,
    "medium_dark": 16.0,
}


def calculate_blend(components: List[Dict]) -> Dict:
    """
    Calculate blend percentages and resulting density.

    components: list of dicts with keys:
        - name: str
        - percentage: float (0-100)
        - density: float
    """
    total_percent = sum(c["percentage"] for c in components)
    if abs(total_percent - 100) > 0.1:
        raise ValueError(f"Percentages must sum to 100. Current sum: {total_percent}")

    weighted_density = 0.0
    for c in components:
        weighted_density += (c["percentage"] / 100) * c["density"]

    return {
        "components": components,
        "total_percent": total_percent,
        "blend_density": round(weighted_density, 2),
    }


def green_weight_needed(total_kg: float, components: List[Dict]) -> List[Dict]:
    """Calculate kg of each coffee needed for a total green batch."""
    result = []
    for c in components:
        kg = round(total_kg * (c["percentage"] / 100), 2)
        result.append({
            "name": c["name"],
            "percentage": c["percentage"],
            "kg_needed": kg,
        })
    return result


def expected_roasted_weight(
    green_kg: float,
    roast_level: str = "medium",
    custom_loss_percent: float | None = None,
) -> Dict:
    """
    Estimate roasted weight from green weight.

    roast_level: light, medium, medium_dark
    custom_loss_percent: override the typical value if desired
    """
    if custom_loss_percent is not None:
        loss = custom_loss_percent
    else:
        loss = TYPICAL_LOSS_PERCENT.get(roast_level, 14.5)

    roasted_kg = round(green_kg * (1 - loss / 100), 2)
    loss_kg = round(green_kg - roasted_kg, 2)

    return {
        "green_kg": green_kg,
        "roast_level": roast_level,
        "loss_percent": loss,
        "loss_kg": loss_kg,
        "expected_roasted_kg": roasted_kg,
    }


def examples():
    print("=== Blend Calculator ===\n")

    blend = [
        {"name": "Robusta", "percentage": 30, "density": 64.2},
        {"name": "Arabica", "percentage": 70, "density": 62.9},
    ]

    result = calculate_blend(blend)
    print("Blend: 30% Robusta + 70% Arabica")
    print(f"  Resulting density : {result['blend_density']}")
    print()

    print("Green weight needed for 6 kg batch:")
    weights = green_weight_needed(6.0, blend)
    for w in weights:
        print(f"  {w['name']}: {w['kg_needed']} kg")
    print()

    print("Expected roasted weight (medium roast):")
    roasted = expected_roasted_weight(6.0, "medium")
    print(f"  Green             : {roasted['green_kg']} kg")
    print(f"  Loss              : {roasted['loss_percent']}% ({roasted['loss_kg']} kg)")
    print(f"  Expected roasted  : {roasted['expected_roasted_kg']} kg")


if __name__ == "__main__":
    examples()
