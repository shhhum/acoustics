"""Why the port partition needs the mid-height shelf: stiffness check of the 18 mm partition between the port
and the box.  HAND-FORMULA ESTIMATE (beam strip spanning bottom-to-top), birch ply E 9 GPa (typical handbook value,
range 8-12), density 680 kg/m3.  Nothing measured.  2026-12-11."""
import math, numpy as np, json
import model_copy_of_envelope as m
E, RHO_P, T = 9e9, 680.0, 0.018
D = E * T**3 / 12; mu = RHO_P * T
ff = np.linspace(25, 60, 701)
o = m.solve(ff, 0.313, [m.port(0.1156, 0.49, d_in=0.12, d_out=0.28, kind='distributed')], QL=8.35, fb_for_QL=34.0)
pb = float(o['pb'].max())
out = [f"peak box pressure at true 90 V (primary design): {pb:.0f} Pa at {ff[np.argmax(o['pb'])]:.1f} Hz  (the partition sees this on the box side and about half of it, on average, on the port side)"]
for span, lab in ((0.921, 'no shelf: span 921 mm'), (0.4515, 'one shelf at mid height: span 451.5 mm')):
    f_ss = math.pi / (2 * span**2) * math.sqrt(D / mu); f_cl = 2.267 * f_ss
    w_ss = 5 * (pb / 2) * span**4 / (384 * D); w_cl = (pb / 2) * span**4 / (384 * D)
    out.append(f"{lab}: first bending resonance {f_ss:.0f} Hz (edges free to rotate) to {f_cl:.0f} Hz (edges rigidly glued); static bow under half the box pressure {w_ss*1e3:.2f} to {w_cl*1e3:.2f} mm peak")
out.append("-> without the shelf the partition's first resonance can fall inside the 28-100 Hz working band and it bows by millimetres; with the shelf it is above ~150 Hz and bows by a few tenths of a mm at most.")
print("\n".join(out)); open('results/04_partition.txt', 'w').write("\n".join(out) + "\n")
