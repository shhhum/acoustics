"""Geometry model of ONE half of the five-sided corner sub base (Addendum 9). 2026-12-11.
Nothing measured. Outer dimensions are the owner's (README Addendum 9); panel thicknesses follow the
audited rectangular box (scripts/followup/corner-plinth-vented/cabinet.py): 18 mm birch ply, top and
baffle doubled to 36 mm (ASSUMPTION carried over), bottom 18 mm.

Two coordinate frames:
  room frame (x, y): room corner at origin, wall along x.   Outer outline OUT_XY.
  baffle frame (t, d): t = distance along the front face from the dividing wall (0..0.705),
                       d = depth behind the OUTER front face, towards the room corner.
  z = height above the outer bottom (0..0.975).
"""
import math
R2 = math.sqrt(2.0)
# ---- outer outline, room frame (owner's numbers)
OUT_XY = [(0.0, 0.0), (1.228, 0.0), (1.228, 0.231), (0.7295, 0.7295)]
H_OUT = 0.975
T_PLY, T_BAFFLE, T_TOP, T_BOT = 0.018, 0.036, 0.036, 0.018
M = (0.7295, 0.7295)                       # face midpoint = baffle/dividing-wall corner
def xy_to_td(p):
    dx, dy = p[0] - M[0], p[1] - M[1]
    return ((dx - dy) / R2, -(dx + dy) / R2)
def td_to_xy(p):
    t, d = p
    return (M[0] + (t - d) / R2, M[1] + (-t - d) / R2)
def area(poly):
    s = 0.0
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % len(poly)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2
def seglen(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
OUT_TD = [xy_to_td(p) for p in OUT_XY]      # (0,1.032) (0.868,0.163) (0.705,0) (0,0)
FACE = seglen(OUT_XY[2], OUT_XY[3])         # 0.705 front face
DIAG = seglen(OUT_XY[3], OUT_XY[0])         # 1.032 dividing wall
SUM_OUT = DIAG                              # wall-side panel outer line:  t + d = DIAG
DIF_OUT = FACE                              # end-face outer line:         t - d = FACE
def inner(tb=T_BAFFLE, tp=T_PLY):
    """Inner outline in (t,d). Lines: t>=tp ; d>=tb ; t+d<=S ; t-d<=Dd."""
    S = SUM_OUT - tp * R2; Dd = DIF_OUT - tp * R2
    return dict(t0=tp, d0=tb, S=S, Dd=Dd,
                poly=[(tp, tb), (Dd + tb, tb), ((S + Dd) / 2, (S - Dd) / 2), (tp, S - tp)])
INN = inner()
Z0, Z1 = T_BOT, H_OUT - T_TOP               # inner floor / ceiling heights
H_IN = Z1 - Z0
# ---- driver: B&C 21SW152-4 (manufacturer web page, fetched 2026-12-11)  [DS]
DRV = dict(od=0.547, bolt_circle=0.527, cutout=0.508, depth=0.261, flange=0.016, vol=0.016, mass=18.5,
           vc=0.153,
           # NOT on the datasheet page -> GUESS from the 153 mm coil / neodymium inside-slug motor:
           magnet_d=0.250, basket_end_depth=0.160)
RC = DRV['cutout'] / 2; RF = DRV['od'] / 2; RM = DRV['magnet_d'] / 2
DRV_BACK = DRV['depth'] - DRV['flange']     # 0.245 behind the outer baffle face (front-mounted)
CLR = 0.025                                 # required clearance to frame / magnet
EDGE = 0.010                                # flange to outer baffle edge
def driver_profile(tc):
    """(t,d) corner points of the frame/motor silhouette in plan (GUESS for the taper)."""
    pts = []
    for sgn in (-1, 1):
        pts += [(tc + sgn * RC, T_BAFFLE), (tc + sgn * RM, DRV['basket_end_depth']), (tc + sgn * RM, DRV_BACK)]
    return pts
def driver_limits():
    """Allowed driver-centre range: cut-out >= CLR from inner panel faces, flange >= EDGE from outer edges."""
    tmin = max(INN['t0'] + CLR + RC, EDGE + RF)
    tmax = min(INN['Dd'] + INN['d0'] - CLR - RC, FACE - EDGE - RF)
    zmin = max(Z0 + CLR + RC, EDGE + RF)
    zmax = min(Z1 - CLR - RC, H_OUT - EDGE - RF)
    return tmin, tmax, zmin, zmax
def driver_panel_clear(tc):
    """Smallest distance (m) from the frame/motor silhouette to the wall-side and end-face inner faces."""
    dw = min((INN['S'] - t - d) / R2 for t, d in driver_profile(tc))
    de = min((INN['Dd'] - (t - d)) / R2 for t, d in driver_profile(tc))
    return dw, de
BRACE_FRAC = 0.025                          # bracing allowance, 2.5 % of gross (same as cabinet.py)
def volumes(tb=T_BAFFLE):
    inn = inner(tb)
    a_out = area(OUT_XY); a_in = area(inn['poly'])
    gross = a_in * H_IN
    return dict(plan_out=a_out, outer=a_out * H_OUT, plan_in=a_in, gross=gross,
                driver=DRV['vol'], bracing=BRACE_FRAC * gross,
                avail=gross - DRV['vol'] - BRACE_FRAC * gross)   # for air + port (air and its panels)
if __name__ == '__main__':
    print("outer (t,d):", [(round(a, 4), round(b, 4)) for a, b in OUT_TD])
    print("face %.4f  dividing wall %.4f  wall panel %.4f  end face %.4f" % (FACE, DIAG, seglen(OUT_XY[0], OUT_XY[1]), seglen(OUT_XY[1], OUT_XY[2])))
    print("inner (t,d):", [(round(a, 4), round(b, 4)) for a, b in INN['poly']])
    p = INN['poly']
    print("inner side lengths: baffle %.4f  end face %.4f  wall panel %.4f  dividing wall %.4f" % (seglen(p[0], p[1]), seglen(p[1], p[2]), seglen(p[2], p[3]), seglen(p[3], p[0])))
    for tb in (0.036, 0.018):
        v = volumes(tb)
        print("baffle %d mm: outer %.1f L, plan in %.4f m2, gross internal %.1f L, driver %.1f, bracing %.1f, left for air+port %.1f L" % (tb * 1e3, v['outer'] * 1e3, v['plan_in'], v['gross'] * 1e3, v['driver'] * 1e3, v['bracing'] * 1e3, v['avail'] * 1e3))
    print("internal height %.3f (z %.3f..%.3f)" % (H_IN, Z0, Z1))
    tmin, tmax, zmin, zmax = driver_limits()
    print("driver centre may sit at t %.4f..%.4f, z %.4f..%.4f" % (tmin, tmax, zmin, zmax))
    for tc in (tmin, FACE / 2, tmax):
        dw, de = driver_panel_clear(tc)
        print("  t_c=%.4f: frame/motor to wall-side panel %.0f mm, to end-face panel %.0f mm; outer depth on axis %.0f mm" % (tc, dw * 1e3, de * 1e3, (DIAG - tc) * 1e3))
