import csv

RUNS = [
    ("nominal", "telemetry_nominal.csv", "#38bdf8"),
    ("big_leak", "telemetry_big_leak.csv", "#facc15"),
    ("stuck_valve", "telemetry_stuck_valve.csv", "#f87171"),
]

W, H, PAD = 760, 420, 55
MAX_TICKS, MAX_PSI = 30, 190

def x_pos(tick):
    return PAD + (tick / MAX_TICKS) * (W - 2 * PAD)

def y_pos(psi):
    return H - PAD - (psi / MAX_PSI) * (H - 2 * PAD)

lines_svg = ""
for label, filename, color in RUNS:
    points = []
    with open(filename, "r") as f:
        for row in csv.DictReader(f):
            t = int(row["tick"])
            p = float(row["pressure_psi"])
            points.append(f"{x_pos(t):.1f},{y_pos(p):.1f}")
    lines_svg += f'<polyline fill="none" stroke="{color}" stroke-width="3" points="{" ".join(points)}" />\n'

html = f"""<!doctype html>
<html><body style="background:#0f172a;color:#e2e8f0;font-family:system-ui;padding:24px">
<h2>Tank Pressure Telemetry (10 Hz)</h2>
<p style="color:#94a3b8">Blue = nominal | Yellow = big leak | Red = stuck valve (aborted)</p>
<svg width="{W}" height="{H}" style="background:#1e293b;border-radius:12px">
  <line x1="{PAD}" y1="{y_pos(150):.1f}" x2="{W-PAD}" y2="{y_pos(150):.1f}" stroke="#22c55e" stroke-dasharray="6,6" />
  <text x="{W-PAD-95}" y="{y_pos(150)-6:.1f}" fill="#22c55e" font-size="12">Target 150 psi</text>
  <line x1="{PAD}" y1="{y_pos(165):.1f}" x2="{W-PAD}" y2="{y_pos(165):.1f}" stroke="#ef4444" stroke-dasharray="6,6" />
  <text x="{W-PAD-95}" y="{y_pos(165)-6:.1f}" fill="#ef4444" font-size="12">Abort 165 psi</text>
  {lines_svg}
</svg>
</body></html>"""

with open("plot.html", "w") as f:
    f.write(html)

print("Saved plot.html")
