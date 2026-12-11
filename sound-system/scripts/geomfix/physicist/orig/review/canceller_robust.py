# Robustness of the rear-corner canceller (G4) to geometry/seat set and to wall-absorption error.
# Uses roomphys/room.py unedited (imported); varies source positions (box front face, not 0.5 m), seat set
# (lying 0.3 / seated 0.9 / 1.2, 5x5), and scales wall Re(beta) by 0.7/1.3 by monkeypatching rb_wall.
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/orig/roomphys')
import room as RM
FQ = np.array([28, 30, 35, 40, 45, 50.])
xs2 = np.linspace(1.8, 5.2, 5); ys2 = np.linspace(1.0, 4.8, 5)
CS = np.array([(x, y, z) for x in xs2 for y in ys2 for z in (0.3, 0.9, 1.2)])
orig = RM.rb_wall
def run(scale, xf, xr, z, a, tau, label):
    RM.rb_wall = lambda f: scale * orig(f)
    R = RM.Room(2.84)
    cancel = lambda F: -a * np.exp(-2j * np.pi * F * tau)
    lays = {'A2 corners': [((xf, .5, z), 1), ((xf, 5.3, z), 1)],
            'G4 canceller': [((xf, .5, z), 1), ((xf, 5.3, z), 1), ((xr, .5, z), cancel), ((xr, 5.3, z), cancel)]}
    for k, s in lays.items():
        h = R.H(FQ, s, CS); L = 20 * np.log10(np.abs(h))
        print(f"{label:34s} {k:13s} seat sd " + ' '.join(f"{f:.0f}:{v:.1f}" for f, v in zip(FQ, L.std(1))) +
              " | range@40 %.0f" % (L[3].max() - L[3].min()))
    RM.rb_wall = orig
for sc in (1.0, 0.7, 1.3):
    run(sc, 0.78, 5.42, 0.25, 0.75, 0.018, f"face pos, beta x{sc}, tau 18")
run(1.0, 0.78, 5.42, 0.25, 0.75, 0.0155, "face pos, beta x1, tau 15.5 (5.0 m/c)")
