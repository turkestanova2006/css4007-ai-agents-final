
import json
import math

from pathlib import Path
from src.tools import load_travel_data, calculate_distances


def save_travel_plan(plan, approved=False, output_dir=None):

    if approved is not True:
        raise PermissionError("User approval required")

    if not isinstance(plan, dict):
        raise ValueError("Invalid plan")

    if plan.get("status") != "success":
        raise ValueError("Plan is not successful")

    route = plan.get("optimized_route")

    if not isinstance(route, list) or len(route) < 3:
        raise ValueError("Invalid route")

    if not all(isinstance(name, str) for name in route):
        raise ValueError("Invalid attraction name")

    if route[0] != route[-1]:
        raise ValueError("Route must return to its start")

    names = route[:-1]

    if len(names) != len(set(names)):
        raise ValueError("Duplicate attractions")

    lookup = {
        p["name"]: p
        for p in load_travel_data()
    }

    if any(name not in lookup for name in names):
        raise ValueError("Unknown attraction")

    actual_cost = sum(
        lookup[name]["estimated_cost_kzt"]
        for name in names
    )

    budget = plan.get("budget_kzt")

    if type(budget) not in (int, float):
        raise ValueError("Invalid budget")

    if not math.isfinite(budget) or budget < actual_cost:
        raise ValueError("Budget exceeded or invalid")

    if actual_cost != plan.get("activity_cost_kzt"):
        raise ValueError("Incorrect cost")

    if plan.get("within_budget") is not True:
        raise ValueError("Budget validation failed")

    if plan.get("remaining_kzt") != budget - actual_cost:
        raise ValueError("Incorrect remaining budget")

    matrix = calculate_distances(
        [lookup[name] for name in names]
    )

    order = list(range(len(names))) + [0]

    actual_distance = sum(
        matrix[a][b]
        for a, b in zip(order, order[1:])
    )

    distance = plan.get("distance_km")

    if type(distance) not in (int, float):
        raise ValueError("Invalid distance")

    if not math.isclose(
        distance, actual_distance, abs_tol=0.002
    ):
        raise ValueError("Incorrect route distance")

    directory = (
        Path(output_dir)
        if output_dir is not None
        else Path(__file__).resolve().parents[1] / "outputs"
    )

    directory.mkdir(parents=True, exist_ok=True)

    path = directory / "approved_plan.json"

    path.write_text(
        json.dumps(plan, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    saved = json.loads(path.read_text(encoding="utf-8"))

    if saved != plan:
        raise RuntimeError("Saved plan verification failed")

    return {
        "status": "saved",
        "verified": True,
        "path": str(path)
    }
