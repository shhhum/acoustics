"""sweep.py - yaw sweeps for report 46. Run control.py first.

Ladder (one variable at a time):
  A  aim only, source fixed at the report-35 point (0.76, 0.76, 1.70 m), report-35 floor
  B  aim only, source fixed at the whole-stack 45-deg mouth position, floor fixed (45-deg floor)
  C  whole rigid stack: yaw changes aim AND position (stack pushed into the corner), floor = free floor
  Cfix  as C but scored on one common floor (points free at every yaw) - removes the floor-definition effect
Variants of C (medium room): 66-deg horn, cos-power lobe, report-35 lobe formula, acoustic centre 0.23 m
behind the mouth, 1.0 m keep-out around the stacks.
Asymmetry: left stack at yaw, right stack at yaw +/- 5 deg.
Writes sweep_results.json.
"""
import json, os, sys
import numpy as np
import model2 as m
import metrics as M

HERE = os.path.dirname(os.path.abspath(__file__))
YAWS = list(range(0, 91, 5))
ROOMS = ["none", "dead", "medium", "live"]
base = m.Horn(40, 30, "TABLE")
out = {"yaws": YAWS, "geometry": {}, "A": {}, "B": {}, "C": {}, "Cfix": {}, "variants": {}, "asym": {}, "budget": {}}

for y in YAWS:
    g = m.stack_geometry(y, "L")
    out["geometry"][y] = dict(centre=[round(v, 3) for v in g["centre"]], mouth=[round(v, 3) for v in g["mouth"]],
                              reach_x=round(float(g["corners"][:, 0].max()), 3), reach_y=round(float(g["corners"][:, 1].max()), 3))

# common floor for Cfix
P2 = m.floor_grid(0.1)
ok_all = np.ones(len(P2), bool); near_min = np.full(len(P2), 1e9)
for y in YAWS:
    ok, near = m.stack_floor_mask(P2, [m.stack_geometry(y, "L"), m.stack_geometry(y, "R")], 0.3)
    ok_all &= ok; near_min = np.minimum(near_min, near)
g45 = [m.stack_geometry(45, "L"), m.stack_geometry(45, "R")]
ok45, near45 = m.stack_floor_mask(P2, g45, 0.3)
m45 = m.whole_stack_source(45, "L").pos
print("common floor %.1f m2; 45-deg floor %.1f m2" % (ok_all.sum() * 0.01, ok45.sum() * 0.01))

for room in ROOMS:
    for k in ("A", "B", "C", "Cfix"):
        out[k][room] = {}
    for y in YAWS:
        # A
        sL = m.Source([0.76, 0.76, 1.70], y, "L"); sR = m.Source([m.LX - 0.76, 0.76, 1.70], y, "R")
        out["A"][room][y] = M.evaluate(sL, sR, base, room, floor="r35", step=0.1)
        # B
        sL = m.Source(m45, y, "L"); sR = m.Source([m.LX - m45[0], m45[1], m45[2]], y, "R")
        out["B"][room][y] = M.evaluate(sL, sR, base, room, floor="stack", fixed_mask=(ok45, near45))
        # C
        sL = m.whole_stack_source(y, "L"); sR = m.whole_stack_source(y, "R")
        gg = [sL.footprint, sR.footprint]
        out["C"][room][y] = M.evaluate(sL, sR, base, room, floor="stack", geoms=gg)
        ok, near = m.stack_floor_mask(P2, gg, 0.3)
        out["Cfix"][room][y] = M.evaluate(sL, sR, base, room, floor="stack", fixed_mask=(ok_all, near))
        if room == "medium":
            out["budget"][y] = M.budget(sL, sR, base)
    print("room", room, "done"); sys.stdout.flush()

VAR = {
    "table_66deg": dict(horn=m.Horn(33, 27.5, "TABLE")),
    "cos_80x60": dict(horn=m.Horn(40, 30, "COS")),
    "p13_70x55": dict(horn=m.Horn(35, 27.5, "P13")),
    "setback_0.23": dict(horn=base, setback=0.23),
    "keepout_1.0": dict(horn=base, keepout=1.0),
    "tilt_15": dict(horn=base, tilt=15.0),
}
for name, v in VAR.items():
    out["variants"][name] = {}
    for y in YAWS:
        sL = m.whole_stack_source(y, "L", v.get("setback", 0.0), v.get("tilt", m.TILT_DEG))
        sR = m.whole_stack_source(y, "R", v.get("setback", 0.0), v.get("tilt", m.TILT_DEG))
        r = M.evaluate(sL, sR, v["horn"], "medium", floor="stack", geoms=[sL.footprint, sR.footprint],
                       keepout=v.get("keepout", 0.3))
        r.update(M.budget(sL, sR, v["horn"]))
        out["variants"][name][y] = r
    print("variant", name, "done"); sys.stdout.flush()

for d in (-5, 5):
    out["asym"][d] = {}
    for y in YAWS:
        yr = y + d
        if yr < 0 or yr > 90:
            continue
        sL = m.whole_stack_source(y, "L"); sR = m.whole_stack_source(yr, "R")
        out["asym"][d][y] = M.evaluate(sL, sR, base, "medium", floor="stack", geoms=[sL.footprint, sR.footprint])

json.dump(out, open(os.path.join(HERE, "sweep_results.json"), "w"), indent=0)
print("wrote sweep_results.json")
