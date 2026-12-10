"""Report 48: two extra checks.  python3 review_extra.py > review_extra_out.txt   (PYTHONDONTWRITEBYTECODE=1)
 1. Does the 0.70 x 0.717 m top fit on the five-sided base, flush with its baffle? (report 45 section 3 says depth is not the limit)
 2. 100 Hz hand-over (direct sound, same-stack path difference, report 45 section 5 method) for a base that stays flat on
    the front wall with the top turned 45 deg above it. Control: reproduce report 45's 0 and 45 deg rows first.
Imports scripts/followup7/footprint/fs.py and geo.py read-only for the listening positions and the control. Nothing measured."""
import sys, os, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FP = os.path.join(HERE, '..', 'footprint'); sys.path.insert(0, FP)
cwd = os.getcwd(); os.chdir(FP)
from fs import S_pool
import geo
os.chdir(cwd)
from review_geo_lib import rect, GAP, BW, BD, TOPW, TOPD

print('=== 1. top on the five-sided base at 45 deg ===')
half = BW / math.sqrt(2); L = math.sqrt(BW * BD + half ** 2 / 2); e = L - half
f = np.array([1, 1]) / math.sqrt(2); u = np.array([1, -1]) / math.sqrt(2)
m5 = np.array([(L + e) / 2, (L + e) / 2]) + GAP               # baffle centre of the base, 20 mm gap
for proud in (0.0, 0.01, 0.025, 0.035, 0.05):
    back = [m5 + proud * f + s * TOPW / 2 * u - TOPD * f for s in (-1, 1)]
    clr_wall = min(min(b) for b in back); clr_box = clr_wall - GAP
    mouth = m5 + proud * f
    print(f'  top standing {1000 * proud:3.0f} mm proud of the base baffle: back corners {1000 * clr_wall:+5.0f} mm from the wall surface, {1000 * clr_box:+5.0f} mm inside the base outline; horn mouth {mouth[0]:.3f} m from each wall')
print(f'  depth of the base behind its baffle: {(L + e) / math.sqrt(2):.3f} m on the centre line but {(L + e) / math.sqrt(2) - TOPW / 2:.3f} m at the top box\'s back corners (0.35 m off centre); the top is {TOPD} m deep.')
pt, mt = rect(45, TOPW, TOPD)
print(f'  a 0.70 x 0.717 m box at 45 deg tucked into the corner (20 mm gap) has its mouth {mt[0]:.3f} m from each wall - the closest any 45 deg rectangular top can get.')
for th in (35, 40, 45, 50, 55):
    p, m = rect(th, TOPW, TOPD)
    print(f'    the same top re-aimed to {th} deg in the corner: mouth {m[0]:.3f} / {m[1]:.3f} m from side / front wall, reaches {p[:, 0].max():.3f} / {p[:, 1].max():.3f} m along the walls')

print('\n=== 2. 100 Hz hand-over, same-stack path difference (21-inch pair minus 12-inch pair), direct sound ===')
S = S_pool(8); F0 = 100.0; c0 = 343.0; k = 2 * np.pi * F0 / c0
def eff(P):
    r = np.linalg.norm(S[:, None, :] - P[None, :, :], axis=2); p = (np.exp(-1j * k * r) / r).sum(1); rm = r.mean(1)
    return rm - np.angle(p * np.exp(1j * k * rm)) / k
def stats(sub, lm):
    subR = np.array([geo.mirror(q) for q in sub]); lmR = np.array([geo.mirror(q) for q in lm])
    dp = np.concatenate([eff(sub) - eff(lm), eff(subR) - eff(lmR)])
    return float(np.median(dp)), float(np.percentile(dp, 10)), float(np.percentile(dp, 90)), float(np.abs(dp).max())
REC = {0: (0.04, -0.14, 0.26, 0.70), 45: (0.06, -0.14, 0.31, 0.85)}
for a, r in REC.items():
    d = geo.drivers(a); s = stats(np.array([d['sub21_a'], d['sub21_b']]), np.array([d['lm12_a'], d['lm12_b']]))
    ok = all(abs(x - y) < 0.006 for x, y in zip(s, r))
    print(f'  control, rigid stack {a:2d} deg: recorded {r[0]:+.2f} / {r[1]:+.2f}..{r[2]:+.2f} / {r[3]:.2f} m   reproduced {s[0]:+.3f} / {s[1]:+.3f}..{s[2]:+.3f} / {s[3]:.3f} m   {"OK" if ok else "MISMATCH"}')
    assert ok
d0 = geo.drivers(0); sub0 = np.array([d0['sub21_a'], d0['sub21_b']])
lm = np.array([list(mt + geo.SRC_OUT * f + s * 0.335 / 2 * u) + [geo.Z_LM] for s in (-1, 1)])
s = stats(sub0, lm)
print(f'  base flat on the front wall, top turned 45 deg in the corner: median {s[0]:+.3f} m, 10th-90th {s[1]:+.3f}..{s[2]:+.3f} m, worst {s[3]:.3f} m   (quarter wave at 100 Hz = 0.86 m)')
print(f'    12-inch pair at {np.round(lm, 3).tolist()}, 21-inch pair at {np.round(sub0, 3).tolist()}')
d90 = geo.drivers(90); sub90 = np.array([d90['sub21_a'], d90['sub21_b']]); s = stats(sub90, lm)
print(f'  base flat on the side wall,  top turned 45 deg in the corner: median {s[0]:+.3f} m, 10th-90th {s[1]:+.3f}..{s[2]:+.3f} m, worst {s[3]:.3f} m')
