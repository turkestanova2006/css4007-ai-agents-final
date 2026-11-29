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


