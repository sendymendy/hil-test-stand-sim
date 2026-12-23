from controller import step_controller

def test_normal_fill_stops_at_target():
    fill, vent, aborted = step_controller(152.0, True, False, False)
    assert fill is False
    assert vent is False
    assert aborted is False

def test_overpressure_aborts():
    fill, vent, aborted = step_controller(166.0, True, False, False)
    assert fill is False
    assert vent is True
    assert aborted is True

def test_dead_sensor_aborts():
    fill, vent, aborted = step_controller(-999.0, True, False, False)
    assert fill is False
    assert vent is True
    assert aborted is True

def test_abort_stays_latched():
    fill, vent, aborted = step_controller(150.0, True, False, True)
    assert fill is False
    assert vent is True
    assert aborted is True
def test_below_target_keeps_filling():
    fill, vent, aborted = step_controller(100.0, True, False, False)
    assert fill is True
    assert vent is False
    assert aborted is False
