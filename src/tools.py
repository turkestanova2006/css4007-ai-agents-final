import json
from math import radians, sin, cos, asin, sqrt

def load_travel_data(file_path="data/attractions.json"):
    with open(file_path, encoding="utf-8") as f:
        records = json.load(f)

    if not isinstance(records, list) or not records:
        raise ValueError("Invalid dataset")

    required = {
        "id", "name", "category",
        "destination", "estimated_cost_kzt",
        "latitude", "longitude"
    }

    for record in records:
        if not required.issubset(record):
            raise ValueError("Missing required fields")

        if record["estimated_cost_kzt"] < 0:
            raise ValueError("Invalid cost")

        if not -90 <= record["latitude"] <= 90:
            raise ValueError("Invalid latitude")

        if not -180 <= record["longitude"] <= 180:
            raise ValueError("Invalid longitude")

    return records


def find_attractions(destination, interests):
    if not isinstance(destination, str) or not destination.strip():
        raise ValueError("Invalid destination")

    if isinstance(interests, str):
        interests = [interests]

    if not isinstance(interests, list):
        raise ValueError("Invalid interests")

    data = load_travel_data()

    return [
        place for place in data
        if place["destination"].lower() == destination.lower()
        and (
            not interests or
            place["category"].lower() in
            [i.lower() for i in interests]
        )
    ]


def haversine(lat1, lon1, lat2, lon2):
    R = 6371

    lat1, lon1, lat2, lon2 = map(
        radians, [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2)**2
        + cos(lat1) * cos(lat2)
        * sin(dlon / 2)**2
    )

    return 2 * R * asin(sqrt(min(1, a)))


def calculate_distances(locations):
    return [
        [
            round(haversine(
                a["latitude"], a["longitude"],
                b["latitude"], b["longitude"]
            ), 3)
            for b in locations
        ]
        for a in locations
    ]




# WEEK 13 TOOLS

import math
from ortools.constraint_solver import pywrapcp
from ortools.constraint_solver import routing_enums_pb2

def optimize_route(distance_matrix, start_location=0):
    n = len(distance_matrix)

    if n < 2:
        raise ValueError("At least two locations are required")

    if not 0 <= start_location < n:
        raise ValueError("Invalid starting location")

    manager = pywrapcp.RoutingIndexManager(
        n, 1, start_location
    )

    routing = pywrapcp.RoutingModel(manager)

    def distance_callback(from_index, to_index):
        i = manager.IndexToNode(from_index)
        j = manager.IndexToNode(to_index)

        return int(round(distance_matrix[i][j] * 1000))

    callback = routing.RegisterTransitCallback(
        distance_callback
    )

    routing.SetArcCostEvaluatorOfAllVehicles(callback)

    parameters = pywrapcp.DefaultRoutingSearchParameters()

    parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy
        .PATH_CHEAPEST_ARC
    )

    parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic
        .GUIDED_LOCAL_SEARCH
    )

    parameters.time_limit.seconds = 2

    solution = routing.SolveWithParameters(parameters)

    if solution is None:
        raise RuntimeError("Route optimization failed")

    route = []
    index = routing.Start(0)

    while not routing.IsEnd(index):
        route.append(manager.IndexToNode(index))
        index = solution.Value(routing.NextVar(index))

    route.append(manager.IndexToNode(index))

    total_distance = sum(
        distance_matrix[a][b]
        for a, b in zip(route, route[1:])
    )

    return route, round(total_distance, 3)


def calculate_trip_cost(
    transport_cost,
    hotel_cost,
    food_cost,
    activity_cost
):
    costs = {
        "transport_cost": transport_cost,
        "hotel_cost": hotel_cost,
        "food_cost": food_cost,
        "activity_cost": activity_cost
    }

    for name, value in costs.items():
        if type(value) not in (int, float):
            raise ValueError(f"Invalid {name}")

        if not math.isfinite(value) or value < 0:
            raise ValueError(f"Invalid {name}")

    return {
        **costs,
        "total_cost_kzt": sum(costs.values())
    }


def check_budget(total_cost, budget):
    for value in [total_cost, budget]:
        if type(value) not in (int, float):
            raise ValueError("Invalid amount")

        if not math.isfinite(value) or value < 0:
            raise ValueError("Invalid amount")

    return {
        "total_cost_kzt": total_cost,
        "budget_kzt": budget,
        "within_budget": total_cost <= budget,
        "remaining_kzt": max(0, budget - total_cost),
        "shortage_kzt": max(0, total_cost - budget)
    }


def plan_route(attraction_names):
    if not isinstance(attraction_names, list):
        raise ValueError("Expected a list of attractions")

    if not all(isinstance(n, str) for n in attraction_names):
        raise ValueError("Invalid attraction names")

    if not 2 <= len(attraction_names) <= 20:
        raise ValueError("Select 2–20 attractions")

    if len(attraction_names) != len(set(attraction_names)):
        raise ValueError("Duplicate attractions")

    data = load_travel_data()

    lookup = {p["name"]: p for p in data}

    if any(name not in lookup for name in attraction_names):
        raise ValueError("Unknown attraction")

    locations = [lookup[name] for name in attraction_names]

    matrix = calculate_distances(locations)

    route, distance = optimize_route(matrix)

    return {
        "optimized_route": [
            locations[i]["name"] for i in route
        ],
        "distance_km": distance,
        "activity_cost_kzt": sum(
            p["estimated_cost_kzt"] for p in locations
        )
    }




# UPDATED SEARCH FUNCTION
def find_attractions(destination, interests):
    if not isinstance(destination, str) or not destination.strip():
        raise ValueError("Invalid destination")

    if isinstance(interests, str):
        interests = [interests]

    if not isinstance(interests, list):
        raise ValueError("Invalid interests")

    if not all(isinstance(i, str) for i in interests):
        raise ValueError("Invalid interest type")

    aliases = {
        "museums": "museum",
        "historical": "history",
        "historical places": "history",
        "parks": "nature",
        "natural attractions": "nature",
        "cultural": "culture",
        "shops": "shopping"
    }

    categories = [
        aliases.get(i.lower().strip(), i.lower().strip())
        for i in interests
    ]

    data = load_travel_data()

    return [
        p for p in data
        if p["destination"].lower() == destination.lower().strip()
        and (
            not categories
            or p["category"].lower() in categories
        )
    ]


# WEEK 14 REPLANNING
from itertools import combinations, permutations

def replan_budget(destination, interests, budget, count=3):

    if type(budget) not in (int, float):
        raise ValueError("Invalid budget")

    if not math.isfinite(budget) or budget < 0:
        raise ValueError("Invalid budget")

    if type(count) is not int or not 2 <= count <= 4:
        raise ValueError("Select 2-4 attractions")

    places = find_attractions(destination, interests)

    if len(places) < count:
        return {
            "status": "no_solution",
            "reason": "Not enough attractions"
        }

    matrix = calculate_distances(places)

    best = None

    for group in combinations(range(len(places)), count):

        cost = sum(
            places[i]["estimated_cost_kzt"]
            for i in group
        )

        if cost > budget:
            continue

        for order in permutations(group[1:]):

            route = (group[0],) + order + (group[0],)

            distance = sum(
                matrix[a][b]
                for a, b in zip(route, route[1:])
            )

            if best is None or distance < best["distance_km"]:

                best = {
                    "status": "success",
                    "optimized_route": [
                        places[i]["name"] for i in route
                    ],
                    "distance_km": round(distance, 3),
                    "activity_cost_kzt": cost,
                    "budget_kzt": budget,
                    "remaining_kzt": budget - cost,
                    "within_budget": True
                }

    if best is None:
        return {
            "status": "no_solution",
            "reason": "No route fits the budget"
        }

    return best

