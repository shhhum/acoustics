"""followup7/footprint: geometry of the rigid stack versus yaw angle. Pure geometry, no acoustics.

Frame (same as followup4/frontsubs/fs.py): x along the front wall (0 = LEFT side wall), y = distance from the
front wall, z = height. Everything is given for the LEFT stack; the right stack is the mirror image x -> W - x.
Yaw th: 0 deg = baffle faces straight down the room (+y, baffle parallel to the front wall);
        90 deg = baffle faces straight across the room (+x, baffle parallel to the side wall).
Facing unit vector f = (sin th, cos th); baffle direction u = (cos th, -sin th) (u points toward the room centre
line at th = 0 and toward the front wall at th = 90).
The rectangular base (BW along u, BD along f) is pushed into the corner until its bounding box touches both
gap lines x = GAP and y = GAP. That position is unique.
"""
import numpy as np, json, os

W, D, H = 6.24, 5.81, 2.84                    # room (report 17)
BW, BD, BH = 1.41, 0.717, 0.975               # sub base (two boxes side by side), outer
LMW, LMD, LMH = 0.70, 0.717, 0.42             # low-mid box, centred on the base
HORN_MW, HORN_MH, HORN_DEPTH = 0.575, 0.505, 0.46
STACK_TOP = 1.975
GAP = 0.02
RECESS_START = 2.15                           # recess starts this far from each side wall (1.94 m wide, centred)
OPENING_NEAR = 2.91                           # near edge of the side openings from the front wall
SOFFIT_DEPTH, SOFFIT_UNDER = 1.0, 2.13
Z_SUB = 0.25                                  # study convention for an upright 21-inch box (fs.py ZL); alt 0.49 = mid height
Z_LM = BH + LMH / 2                           # 1.185 m
Z_HORN = 1.70                                 # study convention (report 30 item 9 / report 35); stack geometry gives 1.40 + 0.29 = 1.69
SRC_OUT = 0.04                                # acoustic centre this far in front of the baffle plane: reproduces the
                                              # study convention "0.78 m out from the wall" at th = 0 (0.02 + 0.717 + 0.04)
AREA = BW * BD

def shoelace(P):
    P = np.asarray(P, float); x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))

def hull(P):
    P = sorted(set(map(lambda p: (round(float(p[0]), 9), round(float(p[1]), 9)), P)))
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo = []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    up = []
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return np.array(lo[:-1] + up[:-1])

def rect(th_deg, gap=GAP, bw=BW, bd=BD):
    """rectangular base pushed into the left front corner. Returns dict with centre, f, u, corners (BL, BR, FR, FL)
    where B = back (wall side), F = front (baffle), L/R as seen from behind the box looking out along f...
    concretely: BL = c - bw/2 u - bd/2 f, BR = c + bw/2 u - bd/2 f, FR = c + bw/2 u + bd/2 f, FL = c - bw/2 u + bd/2 f."""
    t = np.radians(th_deg); f = np.array([np.sin(t), np.cos(t)]); u = np.array([np.cos(t), -np.sin(t)])
    hx = bw / 2 * abs(u[0]) + bd / 2 * abs(f[0]); hy = bw / 2 * abs(u[1]) + bd / 2 * abs(f[1])
    c = np.array([gap + hx, gap + hy])
    C = dict(BL=c - bw / 2 * u - bd / 2 * f, BR=c + bw / 2 * u - bd / 2 * f,
             FR=c + bw / 2 * u + bd / 2 * f, FL=c - bw / 2 * u + bd / 2 * f)
    return dict(th=th_deg, c=c, f=f, u=u, corners=C, baffle_centre=c + bd / 2 * f)

def drivers(th_deg, z_sub=Z_SUB, out=SRC_OUT):
    """acoustic source positions of the LEFT stack (x, y, z). Everything on the common baffle plane (+ `out`)."""
    r = rect(th_deg); b = r['baffle_centre'] + out * r['f']; u = r['u']
    p = lambda off, z: [float(b[0] + off * u[0]), float(b[1] + off * u[1]), float(z)]
    return dict(sub21_a=p(-BW / 4, z_sub), sub21_b=p(+BW / 4, z_sub),          # a = side-wall side at th=0
                lm12_a=p(-LMW / 4, Z_LM), lm12_b=p(+LMW / 4, Z_LM),
                horn_mouth=p(0.0, Z_HORN))

def mirror(p): return [W - p[0], p[1], p[2]]

def metrics(th_deg):
    r = rect(th_deg); C = r['corners']; P = np.array([C['BL'], C['BR'], C['FR'], C['FL']])
    xmax, ymax = P[:, 0].max(), P[:, 1].max()
    dist = np.hypot(P[:, 0], P[:, 1])
    # floor trapped behind the box: convex hull of (box + room corner) minus the box -> closed off, unreachable
    trapped = shoelace(hull(list(P) + [(0, 0)])) - AREA
    # floor denied: everything between the box and the two walls (box + trapped corner + the wedges beside the
    # box's end faces + the 20 mm gaps) = hull of box, room corner and the box's shadow on each wall
    denied = shoelace(hull(list(P) + [(0, 0), (xmax, 0), (0, ymax)]))
    baffle_dist = float(np.dot(r['baffle_centre'], r['f']))          # perpendicular distance corner -> baffle plane
    # height check against the side soffit: the soffit covers x < 1.0 m; the stack top is at STACK_TOP everywhere
    under_soffit = bool(P[:, 0].min() < SOFFIT_DEPTH)
    return dict(th=th_deg,
                corners={k: [round(float(v[0]), 3), round(float(v[1]), 3)] for k, v in C.items()},
                centre=[round(float(r['c'][0]), 3), round(float(r['c'][1]), 3)],
                baffle_centre=[round(float(r['baffle_centre'][0]), 3), round(float(r['baffle_centre'][1]), 3)],
                front_wall_occupied=float(xmax), side_wall_occupied=float(ymax),
                max_dist_from_corner=float(dist.max()), baffle_plane_dist=baffle_dist,
                trapped_m2=float(trapped), denied_m2=float(denied), wasted_m2=float(denied - AREA),
                clear_front_wall_between_stacks=float(W - 2 * xmax),
                recess_margin=float(RECESS_START - xmax),                # > 0: stack does not reach the recess
                opening_clearance=float(OPENING_NEAR - ymax),
                under_soffit=under_soffit, soffit_clearance=float(SOFFIT_UNDER - STACK_TOP),
                horn_mouth_from_side_wall=float(drivers(th_deg)['horn_mouth'][0]),
                horn_mouth_from_front_wall=float(drivers(th_deg)['horn_mouth'][1]))

# ---------------- corner-filling (non-rectangular) footprints with the same area and baffle direction ----------------
def tri(th_deg, area=AREA):
    """wall-to-wall triangle: the two walls + a baffle line with normal f. Only exists for 0 < th < 90."""
    t = np.radians(th_deg); s2 = np.sin(2 * t)
    if s2 < 1e-9: return None
    d = np.sqrt(area * s2)                                           # corner -> baffle plane
    a, b = d / np.sin(t), d / np.cos(t)                              # legs along the front wall / the side wall
    return dict(d=float(d), leg_front=float(a), leg_side=float(b), baffle_width=float(np.hypot(a, b)),
                poly=[[0, 0], [float(a), 0], [0, float(b)]], max_dist=float(max(a, b)))

def poly5(th_deg, d, s, bw=BW):
    """corner-filling polygon with a baffle of exactly bw: baffle segment centred at (d f + s u), ends E1 (+u, toward the
    front wall / room centre) and E2 (-u, toward the side wall); E1 is joined square to the front wall, E2 square to
    the side wall. Returns None when an end falls outside the room corner."""
    t = np.radians(th_deg); f = np.array([np.sin(t), np.cos(t)]); u = np.array([np.cos(t), -np.sin(t)])
    m = d * f + s * u; E1 = m + bw / 2 * u; E2 = m - bw / 2 * u
    if E1[1] < -1e-9 or E2[0] < -1e-9 or E1[0] < -1e-9 or E2[1] < -1e-9: return None
    P = [(0, 0), (E1[0], 0), tuple(E1), tuple(E2), (0, E2[1])]
    return P

def pent(th_deg, area=AREA, bw=BW):
    """same-area corner-filling footprint with a 1.41 m baffle: of all (d, s) that give the area, take the one whose
    farthest point from the corner is nearest (least projection into the room)."""
    best = None
    for s in np.linspace(-1.2, 1.2, 4801):
        lo, hi = 0.0, 3.0; ok = False
        # area is monotonic in d where the polygon exists; bisection on d
        for _ in range(60):
            mid = (lo + hi) / 2; P = poly5(th_deg, mid, s, bw)
            if P is None: lo = mid; continue
            ok = True
            if shoelace(P) > area: hi = mid
            else: lo = mid
        if not ok: continue
        P = poly5(th_deg, hi, s, bw)
        if P is None or abs(shoelace(P) - area) > 1e-6: continue
        md = max(np.hypot(p[0], p[1]) for p in P)
        if best is None or md < best['max_dist'] - 1e-9:
            best = dict(d=float(hi), s=float(s), poly=[[round(float(p[0]), 4), round(float(p[1]), 4)] for p in P], max_dist=float(md))
    if best is None: return None
    P = np.array(best['poly'])
    # drop duplicate vertices (ends sitting on a wall) to name the shape
    uniq = []
    for p in best['poly']:
        if not any(abs(p[0] - q[0]) < 2e-3 and abs(p[1] - q[1]) < 2e-3 for q in uniq): uniq.append(p)
    best.update(n_sides=len(uniq), front_wall=float(P[:, 0].max()), side_wall=float(P[:, 1].max()),
                depth_at_front_wall_end=float(P[2][1]), depth_at_side_wall_end=float(P[3][0]),
                E1=best['poly'][2], E2=best['poly'][3])
    return best

if __name__ == '__main__':
    HERE = os.path.dirname(os.path.abspath(__file__))
    ANG = list(range(0, 91, 5)); OUT = dict(meta=dict(
        frame="x along front wall from LEFT side wall, y from front wall, z up (m). Left stack; right stack = mirror x -> 6.24 - x.",
        yaw="0 = facing straight down the room, 90 = facing across the room along the front wall",
        base=[BW, BD, BH], gap=GAP, z_sub=Z_SUB, z_lowmid=Z_LM, z_horn=Z_HORN, src_out=SRC_OUT,
        note="driver positions are acoustic centres on the baffle plane + 0.04 m (study convention); 21-inch z=0.25 m is the "
             "study convention, the real cone centre height depends on the box drawing (0.25-0.49 m)"), angles=[])
    print("=== A. rectangular base, pushed into the corner (20 mm gap) ===")
    print(" yaw | BL(x,y)        BR(x,y)        FR(x,y)        FL(x,y)       | front-wall side-wall | max-dist baffle-d | trapped denied wasted | clear-mid recess-margin opening-clr | horn mouth x,y")
    for a in ANG:
        m = metrics(a); d = drivers(a); c = m['corners']
        m['drivers_left'] = {k: [round(v, 3) for v in p] for k, p in d.items()}
        m['drivers_right'] = {k: [round(v, 3) for v in mirror(p)] for k, p in d.items()}
        t = tri(a); p = pent(a); m['triangle'] = t; m['pentagon'] = p
        OUT['angles'].append(m)
        print(f" {a:3d} | " + '  '.join(f"({c[k][0]:5.3f},{c[k][1]:5.3f})" for k in ('BL', 'BR', 'FR', 'FL')) +
              f" | {m['front_wall_occupied']:6.3f}   {m['side_wall_occupied']:6.3f}   | {m['max_dist_from_corner']:6.3f}  {m['baffle_plane_dist']:6.3f}  |"
              f" {m['trapped_m2']:6.3f} {m['denied_m2']:6.3f} {m['wasted_m2']:6.3f} | {m['clear_front_wall_between_stacks']:6.3f}   {m['recess_margin']:6.3f}      {m['opening_clearance']:6.3f}   |"
              f" {m['horn_mouth_from_side_wall']:5.3f},{m['horn_mouth_from_front_wall']:5.3f}")
    print(f"\nbox area {AREA:.3f} m2. soffit: stack top {STACK_TOP} m vs underside {SOFFIT_UNDER} m -> clearance {SOFFIT_UNDER-STACK_TOP:.3f} m at every angle "
          f"(the stack is under the 1.0 m deep soffit at every angle: {all(x['under_soffit'] for x in OUT['angles'])})")
    print("\n=== B. driver acoustic centres, LEFT stack (x, y, z) ===")
    for m in OUT['angles']:
        d = m['drivers_left']; print(f" {m['th']:3d} | 21a {d['sub21_a']} 21b {d['sub21_b']} | 12a {d['lm12_a']} 12b {d['lm12_b']} | horn {d['horn_mouth']}")
    print("\n=== C. corner-filling footprints of the same area (1.011 m2) and the same baffle direction ===")
    print(" yaw | TRIANGLE wall-to-wall: leg-front leg-side baffle-width corner->baffle | 1.41 m-BAFFLE POLYGON: sides front-wall side-wall corner->baffle max-dist end-depths(front-wall end, side-wall end) | rectangle max-dist baffle-d")
    for m in OUT['angles']:
        t, p = m['triangle'], m['pentagon']
        ts = f"{t['leg_front']:6.3f} {t['leg_side']:6.3f}  {t['baffle_width']:6.3f}  {t['d']:6.3f}" if t else "   (none: degenerates to a strip)   "
        ps = (f"{p['n_sides']}  {p['front_wall']:6.3f} {p['side_wall']:6.3f}  {p['d']:6.3f}  {p['max_dist']:6.3f}  ({p['depth_at_front_wall_end']:5.3f}, {p['depth_at_side_wall_end']:5.3f})") if p else "none"
        print(f" {m['th']:3d} | {ts} | {ps} | {m['max_dist_from_corner']:6.3f} {m['baffle_plane_dist']:6.3f}")
    json.dump(OUT, open(os.path.join(HERE, 'out', 'geometry_by_angle.json'), 'w'), indent=1)
    # compact driver-position file for other analysts
    DP = dict(meta=OUT['meta'], angles={str(m['th']): dict(left=m['drivers_left'], right=m['drivers_right'],
              baffle_centre_left=m['baffle_centre'], facing_unit_left=[round(float(np.sin(np.radians(m['th']))), 4), round(float(np.cos(np.radians(m['th']))), 4)])
              for m in OUT['angles']})
    json.dump(DP, open(os.path.join(HERE, 'driver_positions_by_angle.json'), 'w'), indent=1)
