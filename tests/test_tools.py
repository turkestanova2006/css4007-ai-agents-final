
import pytest

from src.tools import (
    load_travel_data,
    find_attractions,
    haversine,
    calculate_distances
)


def test_dataset():
    assert len(load_travel_data()) >= 20


def test_search():
    results = find_attractions("Almaty", ["Nature"])
    assert len(results) > 0
    assert all(p["category"] == "Nature" for p in results)


def test_unknown_destination():
    assert find_attractions("Unknown", []) == []


def test_same_location():
    assert haversine(43, 76, 43, 76) == 0


def test_distance_positive():
    assert haversine(43, 76, 44, 77) > 0


def test_distance_matrix():
    matrix = calculate_distances(load_travel_data()[:5])
    assert len(matrix) == 5
    assert all(len(row) == 5 for row in matrix)


def test_matrix_diagonal():
    matrix = calculate_distances(load_travel_data()[:5])
    assert all(matrix[i][i] == 0 for i in range(5))


def test_matrix_symmetry():
    matrix = calculate_distances(load_travel_data()[:5])

    for i in range(5):
        for j in range(5):
            assert matrix[i][j] == matrix[j][i]
