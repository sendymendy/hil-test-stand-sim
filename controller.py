TARGET_PSI = 150.0
ABORT_PSI = 165.0

def step_controller(pressure_psi, fill_valve, vent_valve, aborted):
    if aborted or pressure_psi >= ABORT_PSI or pressure_psi < 0:
        return False, True, True

    if pressure_psi >= TARGET_PSI:
        fill_valve = False

    return fill_valve, vent_valve, aborted
