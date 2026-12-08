# Part 4: lying listeners (z 0.3) and the 60.4 Hz vertical (0,0,1) mode, corrected vs old orientation.
# Same method as roomphys/part3.py (G re half-space, power mean over the 8x8 grid; (0,0,1) killed by d -> 1e6).
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist')
from geom import *
F = np.arange(50, 70.01, 0.25); pk = lambda f0: int(np.argmin(abs(F - f0)))
def run(Rm, g, srcs, z, kill=False):
    if kill:
        i = np.where((Rm.ML[:, 1] == 0) & (Rm.ML[:, 2] == 0) & (Rm.ML[:, 3] == 1))[0][0]; sv = Rm.d[i]; Rm.d[i] = 1e6
    h = Rm.H(F, norm(srcs), seats(g, z))
    if kill: Rm.d[i] = sv
    Ld = 20 * np.log10(np.abs(h) / p_half(F)[:, None]); return 10 * np.log10(np.mean(10 ** (Ld / 10), 1)), Ld.std(1)
for name, g, var, a, tau in [('old*', 'old', 'R', 0.75, 0.018), ('P', 'new', 'P', 0.75, 0.0175)]:
    Rm = room(g, var)
    L = {'a corners z.25': front_corners(g, .25), 'a corners z.90 (driver high in 1.2 m box)': front_corners(g, .9),
         'b 2/corner z.25+.90': front_corners(g, .25) + front_corners(g, .9),
         'c canceller z.25': front_corners(g) + rear_corners(g, canc(a, tau)),
         'c canceller z.90': front_corners(g, .9) + rear_corners(g, canc(a, tau), .9),
         'e quarter pts z.25': front_quarter(g)}
    print(f"\n=========== {name} ===========")
    for ln, srcs in L.items():
        print(f"## {ln}")
        for z in (1.6, 0.9, 0.3):
            G, sd = run(Rm, g, srcs, z); Gk, _ = run(Rm, g, srcs, z, True); sel = (F >= 55) & (F <= 66)
            print(f"  ear {z}: G@55/59/60.4/63/66 " + ' '.join(f"{G[pk(f)]:+5.1f}" for f in (55, 59, 60.4, 63, 66)) +
                  f" | peak 55-66 {G[sel].max():+.1f} @ {F[sel][np.argmax(G[sel])]:.2f} | sd@60.4 {sd[pk(60.4)]:.1f} | w/o (0,0,1): G@60.4 {Gk[pk(60.4)]:+.1f}, peak {Gk[sel].max():+.1f}")
