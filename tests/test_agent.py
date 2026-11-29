
import pytest

from src.tools import (
    load_travel_data,
    calculate_distances,
    optimize_route,
    calculate_trip_cost,
    check_budget,
    plan_route
)


def test_optimized_route():
    locations = load_travel_data()[:5]
    matrix = calculate_distances(locations)

    route, distance = optimize_route(matrix)

    assert route[0] == route[-1]
    assert set(route[:-1]) == set(range(5))
    assert len(route) == 6
    assert distance > 0


def test_total_cost():
    result = calculate_trip_cost(
        5000, 15000, 6000, 8000
    )

    assert result["total_cost_kzt"] == 34000


def test_negative_cost():
    with pytest.raises(ValueError):
        calculate_trip_cost(-1000, 0, 0, 0)


def test_budget_success():
    result = check_budget(10000, 15000)

    assert result["within_budget"] is True
    assert result["remaining_kzt"] == 5000


def test_budget_exceeded():
    result = check_budget(16000, 15000)

    assert result["within_budget"] is False
    assert result["shortage_kzt"] == 1000


def test_invalid_attraction():
    with pytest.raises(ValueError):
        plan_route(["Medeu", "Unknown"])


def test_duplicate_attraction():
    with pytest.raises(ValueError):
        plan_route(["Medeu", "Medeu"])


def test_route_cost():
    result = plan_route([
        "Medeu", "Shymbulak", "Kok Tobe"
    ])

    assert result["activity_cost_kzt"] == 16000
    assert result["distance_km"] > 0
