"""tables.py - prints the report-46 tables from sweep_results.json and writes chart_data.json."""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "sweep_results.json")))
Y = R["yaws"]
ys = [str(y) for y in Y]

# objective: (key, source, 'min'|'max', noise floor, unit)
NOISE_NOTE = "noise floors: sd 0.5 dB; any level or ratio 2 dB; power shares x1.6 (2 dB); stereo area = spread across lobe variants"


def series(block, key):
    return np.array([block[y].get(key, np.nan) for y in ys], float)


def best_and_band(vals, sense, noise, ratio=False):
    v = np.array(vals, float)
    i = np.nanargmin(v) if sense == "min" else np.nanargmax(v)
    if ratio:   # noise is a factor
        okm = (v <= v[i] * noise) if sense == "min" else (v >= v[i] / noise)
    else:
        okm = (v <= v[i] + noise) if sense == "min" else (v >= v[i] - noise)
    return Y[i], [Y[j] for j in range(len(Y)) if okm[j]]


def rng(lst):
    if not lst:
        return "-"
    runs, s, p = [], lst[0], lst[0]
    for a in lst[1:]:
        if a != p + 5:
            runs.append((s, p)); s = a
        p = a
    runs.append((s, p))
    return ", ".join("%d" % a if a == b else "%d-%d" % (a, b) for a, b in runs)


print("=== geometry of the whole stack by yaw (left stack; mouth = horn mouth centre, m from side wall / front wall) ===")
print("yaw  centre x,y     mouth x,y      footprint reach along front wall / along side wall")
for y in ys:
    g = R["geometry"][y]
    print("%3s  %.2f, %.2f    %.2f, %.2f     %.2f / %.2f" % (y, g["centre"][0], g["centre"][1], g["mouth"][0], g["mouth"][1], g["reach_x"], g["reach_y"]))

# stereo-area noise: spread across lobe variants at each yaw
Cm = R["C"]["medium"]
var = R["variants"]
stack_c = np.array([series(Cm, "c_area_3dB_5ms"), series(var["table_66deg"], "c_area_3dB_5ms"),
                    series(var["cos_80x60"], "c_area_3dB_5ms"), series(var["p13_70x55"], "c_area_3dB_5ms")])
c_noise = float(np.median(stack_c.max(axis=0) - stack_c.min(axis=0)))
c_noise = max(c_noise, 2.0)
print("\nstereo-area noise floor (median spread across 4 lobe variants, min 2 m2): %.1f m2" % c_noise)

CORE = ("a_sd_total", "b_q10_total", "c_area_3dB_5ms", "d_DR_mean", "e_open_re_floor", "e_pct_adjacent_walls", "f_centre_sd")
OBJ = [
    ("a  evenness: sd of level, whole floor (dB)", "a_sd_total", "min", 0.5, False),
    ("b  quietest tenth (dB re 1 top @1 m)", "b_q10_total", "max", 2.0, False),
    ("c  stereo area: L/R within 3 dB and 5 ms (m2)", "c_area_3dB_5ms", "max", c_noise, False),
    ("d  direct-to-reflected, floor mean (dB)", "d_DR_mean", "max", 2.0, False),
    ("e1 power into side openings (%)", "e_pct_openings", "min", 1.6, True),
    ("e1b level at the openings re floor mean (dB)", "e_open_re_floor", "min", 2.0, False),
    ("e2 power onto near side wall (%)", "e_pct_near_side_wall", "min", 1.6, True),
    ("e3 power onto near side wall + front wall (%)", "e_pct_adjacent_walls", "min", 1.6, True),
    ("f1 centre line: sd of level (dB)", "f_centre_sd", "min", 0.5, False),
    ("f2 near stacks, all postures: sd (dB)", "f_near_all_sd", "min", 0.5, False),
    ("f3 lying near stacks: |mean re floor median| (dB)", "f_lying_near_abs", "min", 2.0, False),
]


def derive(d, y):
    """derived objectives: openings re floor, adjacent-wall spill, |lying-near deviation|"""
    if "e_opening_level_db" in d:
        d["e_open_re_floor"] = d["e_opening_level_db"] - d.get("_mean_direct", R["C"]["none"][y]["mean_total"])
        d["e_pct_adjacent_walls"] = d["e_pct_near_side_wall"] + d["e_pct_front_wall"]
    d["f_lying_near_abs"] = abs(d["f_lying_near_mean_re_median"])
    return d


def merged(block, y):
    d = dict(block[y]); d.update(R["budget"][y]); return derive(d, y)


def print_table(block, title, cols, budget=True):
    print("\n" + title)
    hdr = "yaw | " + " | ".join(c[0] for c in cols)
    print(hdr)
    for y in ys:
        d = merged(block, y) if budget else block[y]
        print("%3s | " % y + " | ".join(("%" + str(len(c[0])) + "." + str(c[2]) + "f") % d.get(c[1], float("nan")) for c in cols))


MAIN = [("sd tot", "a_sd_total", 2), ("sd dir", "a_sd_direct", 2), ("q10", "b_q10_total", 1), ("mean", "mean_total", 1),
        ("stereo m2", "c_area_3dB_5ms", 1), ("3dB only", "c_area_3dB_only", 1), ("D/R", "d_DR_mean", 1),
        ("open %", "e_pct_openings", 2), ("nearwall %", "e_pct_near_side_wall", 1), ("front %", "e_pct_front_wall", 1),
        ("ceil %", "e_pct_ceiling_soffit", 1), ("open re floor", "e_open_re_floor", 1), ("adj walls %", "e_pct_adjacent_walls", 1),
        ("ctr sd", "f_centre_sd", 2), ("ctr rng", "f_centre_range", 1), ("near sd", "f_near_all_sd", 2),
        ("lying near", "f_lying_near_mean_re_median", 1), ("posture gap", "f_posture_gap_near", 1),
        ("hot p99", "hot_p99_minus_median", 1), ("tonal", "tonal_spread_p10_p90", 1), ("floor m2", "floor_area_m2", 1)]

for room in ("medium", "dead", "live"):
    print_table(R["C"][room], "=== C: WHOLE STACK, %s room, 80x60 TABLE horn ===" % room, MAIN)
print_table(R["C"]["none"], "=== C: WHOLE STACK, reflections off ===", [c for c in MAIN if c[1] != "d_DR_mean"])

print("\n=== LADDER: evenness sd / quiet tenth / stereo area / D-R (medium room) ===")
print("yaw | A aim only @0.76 (r35 floor) | B aim only @45-deg mouth pos | C whole stack | Cfix whole stack, common floor")
for y in ys:
    row = []
    for k in ("A", "B", "C", "Cfix"):
        d = R[k]["medium"][y]
        row.append("%4.2f %6.1f %5.1f %5.1f" % (d["a_sd_total"], d["b_q10_total"], d["c_area_3dB_5ms"], d["d_DR_mean"]))
    print("%3s | " % y + " | ".join(row))

print("\n=== BEST ANGLE AND TIE RANGE PER OBJECTIVE (whole stack) ===  " + NOISE_NOTE)
summary = {}
for room in ("dead", "medium", "live"):
    print("-- room: %s" % room)
    for name, key, sense, noise, ratio in OBJ:
        v = np.array([merged(R["C"][room], y).get(key, np.nan) for y in ys])
        b, band = best_and_band(v, sense, noise, ratio)
        summary.setdefault(room, {})[key] = dict(best=b, tie=band, best_value=float(v[Y.index(b)]))
        print("   %-50s best %2d deg (%.2f)   within noise: %s" % (name, b, v[Y.index(b)], rng(band)))
    common = set(Y)
    for name, key, sense, noise, ratio in OBJ:
        common &= set(summary[room][key]["tie"])
    summary[room]["all_objectives"] = sorted(common)
    print("   ALL objectives within their noise floor of best: %s" % rng(sorted(common)))
    core = set(Y)
    for name, key, sense, noise, ratio in OBJ:
        if key not in CORE:
            continue
        core &= set(summary[room][key]["tie"])
    summary[room]["core_set"] = sorted(core)
    print("   CORE set (a, b, c, d, e1b, e3, f1): %s" % rng(sorted(core)))

print("\n=== VARIANTS (medium room, whole stack): best angle / tie range ===")
vsum = {}
allv = {}
for vn in var:
    allv[vn] = {}
    for y in ys:
        d = dict(var[vn][y]); d["_mean_direct"] = d["mean_total"] - (Cm[y]["mean_total"] - R["C"]["none"][y]["mean_total"])
        allv[vn][y] = derive(d, y)
allv["baseline"] = {y: merged(Cm, y) for y in ys}
for vn, blk in allv.items():
    print("-- %s" % vn)
    common = set(Y); core = set(Y)
    for name, key, sense, noise, ratio in OBJ:
        v = np.array([blk[y].get(key, np.nan) for y in ys])
        b, band = best_and_band(v, sense, noise, ratio)
        common &= set(band)
        if key in CORE:
            core &= set(band)
        vsum.setdefault(vn, {})[key] = dict(best=b, tie=band)
        print("   %-50s best %2d (%.2f)  tie: %s" % (name, b, v[Y.index(b)], rng(band)))
    vsum[vn]["all_objectives"] = sorted(common); vsum[vn]["core_set"] = sorted(core)
    print("   ALL: %s | CORE set: %s" % (rng(sorted(common)), rng(sorted(core))))

print("\n=== VARIANT TABLE: sd tot / q10 / stereo m2 by yaw (medium room) ===")
names = ["baseline", "table_66deg", "cos_80x60", "p13_70x55", "setback_0.23", "keepout_1.0", "tilt_15"]
print("yaw | " + " | ".join("%-18s" % n for n in names))
for y in ys:
    print("%3s | " % y + " | ".join("%4.2f %6.1f %5.1f " % (allv[n][y]["a_sd_total"], allv[n][y]["b_q10_total"], allv[n][y]["c_area_3dB_5ms"]) for n in names))

print("\n=== STEREO criterion sensitivity (medium/any room: direct sound only), m2 ===")
print("yaw | 3dB+5ms | 3dB only | 5ms only | 3dB+2ms | 5dB+5ms | 1dB+5ms")
for y in ys:
    d = Cm[y]
    print("%3s | %7.1f | %8.1f | %8.1f | %7.1f | %7.1f | %7.1f" % (y, d["c_area_3dB_5ms"], d["c_area_3dB_only"], d["c_area_5ms_only"], d["c_area_3dB_2ms"], d["c_area_5dB_5ms"], d["c_area_1dB_5ms"]))

print("\n=== ASYMMETRY: right stack 5 deg off (medium room). change vs symmetric: sd, q10, stereo m2; centre-line L-R level diff mean/max (dB), max time diff (ms) ===")
print("yaw | R = yaw-5                                  | R = yaw+5")
asym = {}
for y in ys:
    row = []
    for d in ("-5", "5"):
        a = R["asym"][d].get(y)
        if a is None:
            row.append(" " * 42); continue
        s = Cm[y]
        asym.setdefault(d, {})[y] = dict(d_sd=a["a_sd_total"] - s["a_sd_total"], d_q10=a["b_q10_total"] - s["b_q10_total"],
                                         d_area=a["c_area_3dB_5ms"] - s["c_area_3dB_5ms"], lr_mean=a["centre_LR_leveldiff_mean_abs"],
                                         lr_max=a["centre_LR_leveldiff_max_abs"], t_ms=a["centre_LR_time_ms_max"])
        z = asym[d][y]
        row.append("%+5.2f %+5.2f %+5.1f | %4.2f %4.2f %5.2f" % (z["d_sd"], z["d_q10"], z["d_area"], z["lr_mean"], z["lr_max"], z["t_ms"]))
    print("%3s | " % y + " | ".join(row))

chart = {
    "title": "Report 46 - whole-stack yaw sweep, independent second model (nothing measured)",
    "x": {"name": "yaw of the whole stack", "unit": "deg", "values": Y,
          "note": "0 = facing straight down the room, 90 = facing across the room along the front wall"},
    "noise_floors": {"sd_dB": 0.5, "level_or_ratio_dB": 2.0, "power_share_factor": 1.6, "stereo_area_m2": c_noise},
    "series": {}, "best": summary, "variants_best": vsum, "asymmetry": asym,
    "geometry": R["geometry"],
}
for room in ("none", "dead", "medium", "live"):
    for label, key, _p in MAIN:
        if key.startswith("e_") or key == "floor_area_m2":
            continue
        chart["series"]["%s__%s" % (key, room)] = [None if np.isnan(x) else round(float(x), 3) for x in series(R["C"][room], key)]
chart["series"]["e_open_re_floor"] = [round(merged(Cm, y)["e_open_re_floor"], 3) for y in ys]
chart["series"]["e_pct_adjacent_walls"] = [round(merged(Cm, y)["e_pct_adjacent_walls"], 3) for y in ys]

for key in ("e_pct_openings", "e_pct_near_side_wall", "e_pct_front_wall", "e_pct_far_side_wall", "e_pct_rear_wall",
            "e_pct_ceiling_soffit", "e_pct_floor", "e_opening_level_db", "DI_dB"):
    chart["series"][key] = [round(R["budget"][y][key], 3) for y in ys]
chart["series"]["floor_area_m2"] = [round(Cm[y]["floor_area_m2"], 2) for y in ys]
for k in ("A", "B", "Cfix"):
    for key in ("a_sd_total", "b_q10_total", "c_area_3dB_5ms", "d_DR_mean"):
        chart["series"]["ladder_%s__%s__medium" % (k, key)] = [round(R[k]["medium"][y][key], 3) for y in ys]
for vn in var:
    for key in ("a_sd_total", "b_q10_total", "c_area_3dB_5ms", "d_DR_mean"):
        chart["series"]["variant_%s__%s" % (vn, key)] = [round(var[vn][y][key], 3) for y in ys]
json.dump(chart, open(os.path.join(HERE, "chart_data.json"), "w"), indent=1)
print("\nwrote chart_data.json")
