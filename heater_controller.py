TARGET_TEMP_C = 40.0
ABORT_TEMP_C = 60.0

def step_heater(temp_c, heater_on, aborted):
    if aborted or temp_c >= ABORT_TEMP_C or temp_c < -50:
        return False, True
    if temp_c >= TARGET_TEMP_C:
        heater_on = False
    return heater_on, aborted
