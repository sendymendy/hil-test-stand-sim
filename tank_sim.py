import csv
from controller import step_controller

TARGET_PSI = 150.0
ABORT_PSI = 165.0

def run_test(name, stuck_valve=False, leak_rate=0.5, sensor_dead=False):
    pressure_psi = 14.7
    fill_valve = True
    vent_valve = False
    aborted = False
    peak_psi = 14.7
    hold_start_psi = None

    filename = f"telemetry_{name}.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["tick", "pressure_psi", "fill_valve", "vent_valve", "state"])

        for tick in range(1, 31):
            if sensor_dead and tick == 5:
                pressure_psi = -999.0
            fill_valve, vent_valve, aborted = step_controller(pressure_psi, fill_valve, vent_valve, aborted)
            if stuck_valve and not aborted:
                fill_valve = True
            if not fill_valve and not aborted and hold_start_psi is None:
                hold_start_psi = pressure_psi

            if fill_valve:
                pressure_psi += 12.0
            if vent_valve:
                pressure_psi -= 25.0
            pressure_psi = max(14.7, pressure_psi - leak_rate)
            peak_psi = max(peak_psi, pressure_psi)

            state = "ABORT" if aborted else ("HOLD" if not fill_valve else "FILL")
            writer.writerow([tick, round(pressure_psi, 1), int(fill_valve), int(vent_valve), state])

    pressure_drop = (hold_start_psi - pressure_psi) if hold_start_psi is not None else 0.0
    return {
        "name": name,
        "peak_psi": round(peak_psi, 1),
        "drop_psi": round(pressure_drop, 1),
        "aborted": aborted,
        "file": filename,
    }

# Run 3 test scenarios back-to-back (instant — no sleep!)
s1 = run_test("nominal", stuck_valve=False, leak_rate=0.2)
s2 = run_test("big_leak", stuck_valve=False, leak_rate=2.0)
s3 = run_test("stuck_valve", stuck_valve=True, leak_rate=0.2)
s4 = run_test("tiny_leak", stuck_valve=False, leak_rate=0.05)
s5 = run_test("dead_sensor", sensor_dead=True)

# Automatic PASS/FAIL grading
results = [
    (s1, (not s1["aborted"]) and s1["drop_psi"] < 5.0),
    (s2, (not s2["aborted"]) and s2["drop_psi"] < 5.0),
    (s3, s3["aborted"] is True),
    (s4, (not s4["aborted"]) and s4["drop_psi"] < 5.0),
    (s5, s5["aborted"] is True),
]

for r, passed in results:
    verdict = "PASS" if passed else "FAIL"
    print(f"[{verdict}] {r['name']:12s} | peak={r['peak_psi']:5.1f} psi | drop={r['drop_psi']:4.1f} psi | aborted={r['aborted']} | log={r['file']}")
