# Re-optimise canceller delay/gain for box-face source positions (front 0.78 m, rear 5.42 m, z 0.25) and two seat sets.
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/orig/roomphys')
from room import Room, grid
R = Room(2.84); FQ = np.arange(25, 56, 1.0)
xs2 = np.linspace(1.8, 5.2, 5); ys2 = np.linspace(1.0, 4.8, 5)
CS = np.array([(x, y, z) for x in xs2 for y in ys2 for z in (0.3, 0.9, 1.2)]); SE = np.concatenate([grid(1.6), grid(0.9)])
for sname, S in [('cab seats .3/.9/1.2', CS), ('rp seats 1.6/0.9', SE)]:
  for (xf, xr, z) in [(0.78, 5.42, 0.25), (0.5, 5.7, 0.5)]:
    Hf = R.H(FQ, [((xf, .5, z), 1), ((xf, 5.3, z), 1)], S); Hr = R.H(FQ, [((xr, .5, z), 1), ((xr, 5.3, z), 1)], S)
    best = None
    for tau in np.arange(0.012, 0.024, 0.0005):
        for a in (0.5, 0.6, 0.75, 0.9, 1.0):
            h = Hf - a * np.exp(-2j * np.pi * FQ * tau)[:, None] * Hr; L = 20 * np.log10(np.abs(h))
            J = L.std(1).mean()
            if best is None or J < best[0]: best = (J, tau, a, L)
    J, tau, a, L = best; i40 = np.argmin(abs(FQ - 40)); i28 = np.argmin(abs(FQ - 28))
    L0 = 20 * np.log10(np.abs(Hf))
    print(f"{sname:20s} src x {xf}/{xr} z {z}: best tau {tau*1e3:.1f} ms a {a}: mean sd 25-55 {J:.1f} (corners only {L0.std(1).mean():.1f}); sd@28/40 {L[i28].std():.1f}/{L[i40].std():.1f}; range@40 {np.ptp(L[i40]):.0f} (corners {np.ptp(L0[i40]):.0f})")
