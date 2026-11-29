
import pytest

from src.tools import replan_budget
from src.memory import TravelMemory


def test_affordable_replanning():
    result = replan_budget(
        "Almaty", ["Nature"], 15000, 3
    )

    assert result["status"] == "success"
    assert result["activity_cost_kzt"] <= 15000


def test_low_budget():
    result = replan_budget(
        "Almaty", ["Nature"], 5000, 3
    )

    assert result["within_budget"] is True


def test_negative_budget():
    with pytest.raises(ValueError):
        replan_budget(
            "Almaty", ["Nature"], -1000, 3
        )


def test_no_solution():
    result = replan_budget(
        "Almaty", ["Museum"], 0, 3
    )

    assert result["status"] == "no_solution"


def test_memory_update():
    memory = TravelMemory()

    memory.update(
        destination="Almaty",
        budget=15000
    )

    memory.update(budget=5000)

    assert memory.get_state()["budget"] == 5000
    assert memory.get_state()["destination"] == "Almaty"


def test_memory_reset():
    memory = TravelMemory()
    memory.update(budget=15000)
    memory.reset()

    assert memory.get_state()["budget"] is None
