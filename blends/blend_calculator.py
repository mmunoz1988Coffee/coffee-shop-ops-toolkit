#!/usr/bin/env python3
"""
Blend Calculator for specialty coffee.

Calculates:
- Percentage of each component
- Resulting density of the blend (weighted average)
- Total green weight needed

Density of a blend is calculated as a weighted average of the individual densities.
This is the standard practical method used when combining coffees of known density.
"""

from typing import List, Dict


def calculate_blend(components: List[Dict]) -> Dict:
    """
    Calculate blend percentages and resulting density.

    components: list of dicts with keys:
        - name: str
        - percentage: float (0-100)
        - density: float (densimeter reading)

    Returns blend summary with weighted density.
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
    """
    Calculate how many kg of each coffee are needed for a given total green weight.
    """
    result = []
    for c in components:
        kg = round(total_kg * (c["percentage"] / 100), 2)
        result.append({
            "name": c["name"],
            "percentage": c["percentage"],
            "kg_needed": kg,
        })
    return result


def examples():
    print("=== Blend Calculator ===\n")

    # Example: 30% Robusta + 70% Arabica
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
        print(f"  {w['name']}: {w['kg_needed']} kg ({w['percentage']}%)")
    print()

    # Another example
    blend2 = [
        {"name": "Coffee A", "percentage": 50, "density": 66.0},
        {"name": "Coffee B", "percentage": 50, "density": 60.0},
    ]
    result2 = calculate_blend(blend2)
    print("Blend: 50/50")
    print(f"  Resulting density : {result2['blend_density']}")


if __name__ == "__main__":
    examples()
