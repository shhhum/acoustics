"""Inside effective length (port length + bend + inner end correction + cavity flow) of the full-height port
candidates, by the plan-view potential-flow solve in lib.interior_2d.  MODELLED (rigid walls, driver body
ignored), nothing measured.  2026-12-11.  Writes results/02_interior.json for 03_designs.py.

Families
  P   end-face mouth, straight channel of width w along the wall-side panel (layouts 5a/5b of report 50)
  F8  front-face slot of width w against the dividing wall, straight (layout 8a)
  F11 front-face mouth at the outer end of the baffle, 45-degree turn, then along the wall-side panel (11a)
For each: Leff_in for several physical lengths L; report d_in = Leff_in - L_duct, where L_duct = port plan
area / w (equal to the physical length for the straight ports)."""
import json, math, sys, numpy as np
import geom_copy_of_layouts as G
import lib
R2 = math.sqrt(2)
INN_TD = G.INN['poly']; INN_XY = [G.td_to_xy(p) for p in INN_TD]
S_IN = G.INN['S']; TB = G.T_BAFFLE; TP = G.T_PLY
out = {}; log = []
def P(s=''):
    print(s); log.append(s); sys.stdout.flush()

def solve_P(w, L, h):
    y0, y1 = TP, TP + w
    port = [(1.228 - L, y0), (1.228, y0), (1.228, y1), (1.228 - L, y1)]
    wall = ((1.228 - L + 0.0, y1 + TP / 2), (1.228 - TP, y1 + TP / 2))
    r = lib.interior_2d(INN_XY, [port], [wall], ('x', 1.228, y0, y1, 1), h=h)
    return r['Leff'], L

def solve_F8(w, L, h):
    t0, t1 = TP, TP + w
    port = [(t0, 0.0), (t1, 0.0), (t1, L), (t0, L)]
    wall = ((t1 + TP / 2, TB), (t1 + TP / 2, L))
    r = lib.interior_2d(INN_TD, [port], [wall], ('y', 0.0, t0, t1, -1), h=h)
    return r['Leff'], L

def geom_F11(w, s, tpart=0.600):
    """(t,d) frame.  Mouth t = tpart .. tpart+w on the front face.  Partition: front leg at t = tpart-18..tpart
    from the baffle to the knee, then parallel to the wall-side panel at clear distance w, length s."""
    kd = S_IN - w * R2 - tpart                    # d of the knee on the near (port-side) face: t + d = S - w*sqrt2
    c_leg = tpart - TP / 2
    kc = (c_leg, S_IN - w * R2 - TP / R2 - c_leg)  # knee on the partition centre lines
    tip = (kc[0] - s / R2, kc[1] + s / R2)
    corner = INN_TD[2]                             # end-face / wall-panel inner corner
    # port polygon: mouth, baffle thickness, end-face inner, wall-panel inner up to the foot of the tip, tip, knee
    foot = (tip[0] + (w + TP / 2) / R2, tip[1] + (w + TP / 2) / R2)
    near_tip = (tip[0] + TP / 2 / R2, tip[1] + TP / 2 / R2)
    port = [(tpart, 0.0), (tpart + w, 0.0), (tpart + w, TB), INN_TD[1], corner, foot, near_tip, (tpart, kd)]
    walls = [((c_leg, TB), kc), (kc, tip)]
    return port, walls, kc, tip

def solve_F11(w, s, h):
    port, walls, kc, tip = geom_F11(w, s)
    r = lib.interior_2d(INN_TD, [port], walls, ('y', 0.0, 0.600, 0.600 + w, -1), h=h)
    return r['Leff'], r['port_area'] / w

P("grid convergence, family P, w 0.116, L 0.50:")
for h in (0.006, 0.004, 0.003, 0.002):
    Le, Ld = solve_P(0.116, 0.50, h)
    P(f"  h {h*1e3:.0f} mm: Leff_in {Le*1e3:.1f} mm  -> inner end correction {1e3*(Le-Ld):.1f} mm")
H = 0.003
P("\nfamily P (end-face mouth, channel along the wall-side panel):")
out['P'] = []
for w in (0.110, 0.116, 0.122, 0.128):
    for L in (0.35, 0.50, 0.65):
        Le, Ld = solve_P(w, L, H)
        P(f"  w {w*1e3:.0f}  L {L*1e3:.0f}: Leff_in {Le*1e3:.1f}  d_in {1e3*(Le-Ld):.1f} mm  ({(Le-Ld)/math.sqrt(w*0.921/math.pi):.2f} r of the full-height slot)")
        out['P'].append(dict(w=w, L=L, Leff_in=Le, L_duct=Ld))
P("\nfamily F8 (front-face slot against the dividing wall):")
out['F8'] = []
for w in (0.100, 0.106):
    for L in (0.30, 0.45, 0.60):
        Le, Ld = solve_F8(w, L, H)
        P(f"  w {w*1e3:.0f}  L {L*1e3:.0f}: Leff_in {Le*1e3:.1f}  d_in {1e3*(Le-Ld):.1f} mm")
        out['F8'].append(dict(w=w, L=L, Leff_in=Le, L_duct=Ld))
P("\nfamily F11 (front-face mouth at the outer end, 45-degree turn, along the wall-side panel); s = length of the angled partition:")
out['F11'] = []
for w in (0.110, 0.116):
    for s in (0.10, 0.25, 0.40):
        for h in ((0.003, 0.002) if (w == 0.116 and s == 0.25) else (0.003,)):
            Le, Ld = solve_F11(w, s, h)
            port, walls, kc, tip = geom_F11(w, s)
            P(f"  w {w*1e3:.0f}  s {s*1e3:.0f} (h {h*1e3:.0f} mm): duct length (plan area / w) {Ld*1e3:.1f}  Leff_in {Le*1e3:.1f}  d_in {1e3*(Le-Ld):.1f} mm; knee at d {kc[1]*1e3:.0f}")
        out['F11'].append(dict(w=w, s=s, Leff_in=Le, L_duct=Ld, knee_d=kc[1]))
json.dump(out, open('results/02_interior.json', 'w'), indent=1)
open('results/02_interior.txt', 'w').write("\n".join(log) + "\n")
