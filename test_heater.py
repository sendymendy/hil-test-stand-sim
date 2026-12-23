from heater_controller import step_heater

def test_keeps_heating_below_target():
    heater, aborted = step_heater(20.0, True, False)
    assert heater is True
    assert aborted is False

def test_stops_at_target():
    heater, aborted = step_heater(42.0, True, False)
    assert heater is False
    assert aborted is False

def test_overheat_aborts():
    heater, aborted = step_heater(65.0, True, False)
    assert heater is False
    assert aborted is True

def test_dead_sensor_aborts():
    heater, aborted = step_heater(65.0, True, False)
    heater, aborted = step_heater (-99.0, True, False)
    assert heater is False
    assert aborted is True
