# Diagnostic: which modes limit the canceller in each orientation? Kill one mode at a time (d -> huge) and re-evaluate.
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist')
from geom import *
FQ = np.array([40., 45., 50.]); Z = [0.3, 0.9, 1.6]
def dec(h):
    L = 20*np.log10(np.abs(h)); return 10*np.log10(np.mean(10**(L/10),1)) - np.percentile(L,10,axis=1)
for g, var, a, tau in [('old','R',0.75,0.018), ('new','P',0.75,0.0175)]:
    Rm = room(g, var); S = np.concatenate([seats(g, z) for z in Z])
    src = front_corners(g) + rear_corners(g, canc(a, tau))
    base = dec(Rm.H(FQ, src, S)); print(f"{g}: canceller decile deficit 40/45/50 = " + '/'.join(f'{x:.1f}' for x in base))
    for i in np.argsort(Rm.ML[:,0])[:14]:
        sv = Rm.d[i]; Rm.d[i] = 1e7; v = dec(Rm.H(FQ, src, S)); Rm.d[i] = sv
        print(f"   kill {Rm.ML[i,0]:5.1f} Hz {tuple(int(x) for x in Rm.ML[i,1:])}: " + '/'.join(f'{x:.1f}' for x in v))
