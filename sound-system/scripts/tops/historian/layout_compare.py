"""4-point vs 2-point top-cabinet layout comparison (direct field only).

Model (computed, simple): walls treated as anechoic above ~150 Hz (room brief: wall
energy reflection ~0.11 at 150 Hz-1 kHz). Floor/ceiling reflections ignored (they add
roughly equal ripple to both layouts). Sources = top cabinets at corner stacks, each
toed in to aim at an aim point; free-field 1/r; incoherent (power) sum, which is right
above a few hundred Hz for spaced sources and multiple listeners.

Directivity model: Gaussian-in-dB pattern  L(theta) = -6*(theta/half)^2, clamped -25 dB,
where 'half' is the -6 dB half-angle (90x40 horn -> 45 deg H, 20 deg V).

Outputs: level uniformity, per-stack 1 m SPL needed to hit a target at the worst seat,
arrival-time spread between stacks, and vertical-angle penalty for lying listeners.
"""
import json, math, itertools
import numpy as np

W, D = 6.2, 5.8           # room inner x (front wall width), y (depth)
C = 343.0
TARGET_PEAK = 118.0       # dB peak at listener, whole system (brief: 115-118)

def stacks(layout, hf_h):
    s = [(0.45, 0.45, hf_h), (W - 0.45, 0.45, hf_h)]
    if layout == "4pt":
        s += [(0.45, D - 0.45, hf_h), (W - 0.45, D - 0.45, hf_h)]
    return s

def aim_point(layout):
    return (W / 2, D / 2) if layout == "4pt" else (W / 2, 3.25)

def level(src, aim, tilt_deg, p, hhalf, vhalf):
    sx, sy, sz = src
    px, py, pz = p
    dx, dy, dz = px - sx, py - sy, pz - sz
    r = math.sqrt(dx * dx + dy * dy + dz * dz)
    az_axis = math.atan2(aim[1] - sy, aim[0] - sx)
    az = math.atan2(dy, dx) - az_axis
    az = (az + math.pi) % (2 * math.pi) - math.pi
    el = math.degrees(math.atan2(dz, math.hypot(dx, dy))) + tilt_deg  # tilt down = +
    th = math.degrees(abs(az))
    lh = max(-25.0, -6.0 * (th / hhalf) ** 2)
    lv = max(-25.0, -6.0 * (el / vhalf) ** 2)
    return -20 * math.log10(max(r, 0.3)) + lh + lv, r

def run(layout, ear, hf_h=1.75, tilt=10.0, hhalf=45.0, vhalf=20.0,
        y0=1.5, y1=5.0, x0=0.8, x1=W - 0.8):
    aim = aim_point(layout)
    S = stacks(layout, hf_h)
    xs = np.arange(x0, x1 + 1e-9, 0.2)
    ys = np.arange(y0, y1 + 1e-9, 0.2)
    L, spread, spread10 = [], [], []
    for x, y in itertools.product(xs, ys):
        lv = [level(s, aim, tilt, (x, y, ear), hhalf, vhalf) for s in S]
        tot = 10 * math.log10(sum(10 ** (l / 10) for l, _ in lv))
        L.append(tot)
        t = [r / C * 1000 for _, r in lv]
        spread.append(max(t) - min(t))
        lmax = max(l for l, _ in lv)
        tt = [r / C * 1000 for l, r in lv if l > lmax - 10]
        spread10.append(max(tt) - min(tt))
    L = np.array(L); spread = np.array(spread); spread10 = np.array(spread10)
    return dict(layout=layout, ear=ear, y_range=[y0, y1],
                mean=round(float(L.mean()), 1), std=round(float(L.std()), 2),
                p5_p95=round(float(np.percentile(L, 95) - np.percentile(L, 5)), 1),
                max_min=round(float(L.max() - L.min()), 1),
                req_1m_peak=round(TARGET_PEAK - float(L.min()), 1),
                req_1m_peak_p5=round(TARGET_PEAK - float(np.percentile(L, 5)), 1),
                t_spread_ms_median=round(float(np.median(spread)), 2),
                t_spread_ms_max=round(float(spread.max()), 2),
                t_spread_within10dB_ms_median=round(float(np.median(spread10)), 2),
                frac_spread10_gt5ms=round(float((spread10 > 5).mean()), 2))

out = []
for layout in ("2pt", "4pt"):
    for ear in (0.3, 0.9, 1.6):
        out.append(run(layout, ear))
# 4pt with listening area kept 1.5 m off the rear wall (y<=4.3)
for ear in (0.3, 0.9, 1.6):
    r = run("4pt", ear, y1=4.3); r["layout"] = "4pt_rear_clear"; out.append(r)
# wider vertical pattern (60 deg, e.g. coax / cone mid) for 2pt
for ear in (0.3, 0.9, 1.6):
    r = run("2pt", ear, vhalf=30.0); r["layout"] = "2pt_v60"; out.append(r)

# distances from front stack to sample seats
seats = {"front_centre(3.1,1.5)": (3.1, 1.5), "centre(3.1,2.9)": (3.1, 2.9),
         "rear_centre(3.1,5.0)": (3.1, 5.0), "rear_side(1.0,5.0)": (1.0, 5.0)}
dist = {k: [round(math.hypot(v[0] - s[0], v[1] - s[1]), 2) for s in stacks("4pt", 0)]
        for k, v in seats.items()}

# vertical angle from HF (1.75 m) to ears at 1.5 m / 3 m horizontal distance
vang = {f"ear{e}_d{d}": round(math.degrees(math.atan2(1.75 - e, d)), 1)
        for e in (0.3, 0.9, 1.6) for d in (1.5, 3.0, 5.0)}

res = dict(results=out, seat_dist_to_FL_FR_RL_RR_m=dist, vertical_angle_deg=vang)
print(json.dumps(res, indent=1))
json.dump(res, open("/private/tmp/claude-501/s/233873943112/scratchpad/tops/historian/layout_compare.json", "w"), indent=1)
