# HIL Pressure-Tank Test Stand Simulator (Layer 1)

A Python hardware-in-the-loop (HIL) pressure-tank simulator with a standalone valve controller, fault injection, CSV telemetry logging, SVG plot generation, and automated pytest verification.

## What's Inside
- controller.py: Standalone control logic (TARGET_PSI = 150.0, ABORT_PSI = 165.0, latched safety abort, dead-sensor protection).
- tank_sim.py: Runs 5 scenarios (nominal, big_leak, stuck_valve, tiny_leak, dead_sensor), grades PASS/FAIL, and logs per-tick CSV telemetry.
- plot_runs.py: Generates an SVG pressure-curve report (plot.html) from the CSV logs.
- test_controller.py: Automated pytest unit tests for normal fill, setpoint shutoff, overpressure abort, dead-sensor abort, and abort latching.

## Run Locally
    python3 tank_sim.py
    python3 plot_runs.py
    pytest -v
