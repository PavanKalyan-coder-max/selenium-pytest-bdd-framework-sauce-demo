import pytest


@pytest.fixture
def vehicle_name():
    return "Test Car"


@pytest.fixture
def vehicle_details(vehicle_name):
    return {
        "name": vehicle_name,
        "type": "Sedan"
    }


def test_vehicle_details(vehicle_details):
    assert vehicle_details["name"] == "Test Car"
    assert vehicle_details["type"] == "Sedan"