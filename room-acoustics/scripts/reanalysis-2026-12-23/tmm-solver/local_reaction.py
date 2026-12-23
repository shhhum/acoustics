"""Error of freezing Z_s at normal incidence (as room FEM / coupled solver do) vs true Z_s(theta). Presented wall, 160 cap.
Run: cd sim && uv run python ../scripts/reanalysis-2026-12-23/tmm-solver/local_reaction.py"""
import sys; from pathlib import Path; import numpy as np
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parents[1])]
import compare_caps_presentation as cc
from soundroom import tmm; from soundroom.wall import build_layers
L, _ = build_layers(cc.stack(160,3,6)); f = np.geomspace(20,1000,200); th, w = tmm.paris_angles(256)
Z = tmm.surface_impedance(L, f, th, "air"); Z0 = np.repeat(tmm.surface_impedance(L, f, [0.], "air"), 256, 1)
R = abs(tmm.reflection(Z, th))**2@w; Rl = abs(tmm.reflection(Z0, th))**2@w
tn = 10**(-tmm.transmission_loss(L, f, [0.])[:,0]/10); tf = 10**(-tmm.field_transmission_loss(L, f, 256)/10)
for a, b in ((20,50),(50,100),(100,300),(300,1000)):
    m = (f>=a)&(f<b); print(f"{a}-{b} Hz: reflected true {R[m].mean():.3f}, locally reacting {Rl[m].mean():.3f} | TL field {-10*np.log10(tf[m].mean()):.1f}, normal-incidence 2-port {-10*np.log10(tn[m].mean()):.1f}")
