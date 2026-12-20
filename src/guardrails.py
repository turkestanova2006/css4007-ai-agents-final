
import math

ALLOWED_TOOLS = {
    "find_attractions",
    "plan_route",
    "calculate_trip_cost",
    "check_budget",
    "replan_budget"
}

MAX_STEPS = 8
MAX_TOOL_CALLS = 12
MAX_FAILURES = 2


def validate_arguments(name, args, schemas):

    if name not in ALLOWED_TOOLS:
        raise PermissionError("Unauthorized tool")

    if not isinstance(args, dict):
        raise ValueError("Arguments must be an object")

    schema = schemas[name]

    properties = schema["properties"]
    required = set(schema["required"])

    if not required.issubset(args):
        raise ValueError("Missing arguments")

    if set(args) - set(properties):
        raise ValueError("Unexpected arguments")

    for key, value in args.items():

        rule = properties[key]
        kind = rule["type"]

        if kind == "string":
            if not isinstance(value, str):
                raise ValueError("Invalid string")
            if not value.strip() or len(value) > 150:
                raise ValueError("Invalid string length")

        elif kind == "array":
            if not isinstance(value, list):
                raise ValueError("Invalid list")

            if len(value) > 20:
                raise ValueError("List too long")

            if not all(
                isinstance(v, str)
                and v.strip()
                and len(v) <= 150
                for v in value
            ):
                raise ValueError("Invalid list items")

        elif kind in ("number", "integer"):

            if kind == "integer" and type(value) is not int:
                raise ValueError("Invalid integer")

            if type(value) not in (int, float):
                raise ValueError("Invalid number")

            if not math.isfinite(value):
                raise ValueError("Invalid numeric value")

            if value < rule.get("minimum", 0):
                raise ValueError("Value below minimum")

            if value > rule.get("maximum", 100000000):
                raise ValueError("Value above maximum")

        else:
            raise ValueError("Unsupported argument type")

    return True


# WEEK 16 COST VALIDATION

import re


def cost_inputs_match(request, args):

    labels = {
        "transport_cost": r"transport(?:ation)?",
        "hotel_cost": r"hotel",
        "food_cost": r"food",
        "activity_cost": r"activit(?:y|ies)"
    }

    for key, label in labels.items():

        pattern = (
            rf"\b{label}(?:\s+cost)?\b"
            r"\s*(?:[:=]|is)?\s*"
            r"(\d+(?:,\d{3})*(?:\.\d+)?)"
            r"(?!\w|[.,]\d)"
        )

        matches = re.findall(
            pattern,
            request,
            flags=re.IGNORECASE
        )

        if len(matches) != 1:
            return False

        amount = float(matches[0].replace(",", ""))

        if amount != args.get(key):
            return False

    return True
