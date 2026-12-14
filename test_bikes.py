import pytest
from bike_factory import Bike, ElectricBike

def test_new_bike_starts_at_zero():
    bike = Bike("Splendor", "putput")
    assert bike.speed == 0

def test_accelerate_increases_speed():
    bike = Bike("Splendor", "putput")
    bike.accelerate(40)
    assert bike.speed == 40

def test_low_battery_raises_error():
    ebike = ElectricBike("ather","zooop",5)
    with pytest.raises(ValueError):
        ebike.accelerate(10)

def test_braking_more_than_actual_speed():
    bike = Bike("splendor", "putput")
    bike.speed = 10 
    bike.brake(50)
    assert bike.speed == 0