# 10th-percentile seat deficit at 35-45 Hz (power-mean minus p10), corners vs canceller, two geometries/seat sets.
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/orig/roomphys')
from room import Room, grid
R = Room(2.84); FQ = np.array([30, 35, 40, 45, 50.])
xs2 = np.linspace(1.8, 5.2, 5); ys2 = np.linspace(1.0, 4.8, 5)
CS = np.array([(x, y, z) for x in xs2 for y in ys2 for z in (0.3, 0.9, 1.2)]); SE = np.concatenate([grid(1.6), grid(0.9)])
for sname, S in [('cab seats', CS), ('rp seats', SE)]:
  for (xf, xr, z) in [(0.78, 5.42, 0.25), (0.5, 5.7, 0.5)]:
    Hf = R.H(FQ, [((xf, .5, z), 1), ((xf, 5.3, z), 1)], S); Hr = R.H(FQ, [((xr, .5, z), 1), ((xr, 5.3, z), 1)], S)
    for nm, h in [('A2', Hf), ('G4', Hf - 0.75 * np.exp(-2j * np.pi * FQ * 0.018)[:, None] * Hr)]:
        L = 20 * np.log10(np.abs(h)); m = 10 * np.log10(np.mean(10 ** (L / 10), 1)); p = np.percentile(L, 10, axis=1)
        print(f"{sname} {xf}/{xr} {nm}: mean-p10 " + ' '.join(f"{f:.0f}:{a-b:.1f}" for f, a, b in zip(FQ, m, p)) + " | mean rel A2 shown as absolute dB re 1 m3/s: " + ' '.join(f"{v:.0f}" for v in m))
