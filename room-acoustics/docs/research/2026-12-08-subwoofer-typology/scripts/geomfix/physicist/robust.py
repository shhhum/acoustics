# Canceller robustness in physical units (pooled 3-height seats): seat sd and worst-decile deficit at 28/40/45/50 Hz
# for delay offsets and wall-admittance scaling, at the re-optimised setting (a 0.75, 17.5 ms) for P and R; old* for reference.
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist')
from geom import *
FQ = np.array([28., 40., 45., 50.])
def st(h):
    L = 20*np.log10(np.abs(h)); m = 10*np.log10(np.mean(10**(L/10),1)); return L.std(1), m-np.percentile(L,10,axis=1)
for name, g, var, tau0 in [('old*','old','R',0.018), ('P','new','P',0.0175), ('R','new','R',0.0175)]:
    print(f"== {name}")
    for bs in (1.0, 0.7, 1.3):
        Rm = RoomG(2.84, n_ap=room(g,var).n_ap, beta_scale=bs); S = np.concatenate([seats(g,z) for z in (0.3,0.9,1.6)])
        Hf = Rm.H(FQ, front_corners(g), S); Hr = Rm.H(FQ, rear_corners(g), S)
        sd, dc = st(Hf); print(f"  beta x{bs}: corners only          sd {'/'.join(f'{x:.1f}' for x in sd)}  dec {'/'.join(f'{x:.1f}' for x in dc)}")
        for dt in ((-3,-1,0,1,3) if bs==1.0 else (0,)):
            t = tau0 + dt*1e-3; sd, dc = st(Hf - 0.75*np.exp(-2j*np.pi*FQ*t)[:,None]*Hr)
            print(f"  beta x{bs}: canceller tau {t*1e3:4.1f} ms   sd {'/'.join(f'{x:.1f}' for x in sd)}  dec {'/'.join(f'{x:.1f}' for x in dc)}")
print("(sd and decile deficit at 28/40/45/50 Hz, dB)")
