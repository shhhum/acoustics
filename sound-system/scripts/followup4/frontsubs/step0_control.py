# Step 0: controls for the NEW harness (fs.py) before any new layout is run.
#  C1 (run with ROOM_LX=6.2 ROOM_LY=5.8 OPEN_C=2.8): evenness of study layouts a and c on the 8x8 and 16x16 grids
#      must give the published chart numbers (reports/15 table, reports/16 item 6), decay 0.48/0.26 s,
#      flat max 131.0 (b4) and 124.7 (c4) dB (part3_box_out.txt, P, 3 heights, V34/HPF27).
#  C2 (default env = exact geometry): must give report 17's exact-geometry column.
import numpy as np, json, os
from fs import *
Rm = room('new', 'P')
F4 = np.array([28., 40, 45, 50])
a = front_corners('new'); b = front_corners('new', 0.25) + front_corners('new', 0.90)
c = front_corners('new') + rear_corners('new', canc(0.75, 0.0175))
print(f"Lx {Lx} Ly {Ly} OPEN_C {OPEN_C}")
for nm, s in (('a front corners (2 drv)', a), ('b 2 drv/corner (4 drv)', b), ('c canceller -2.5 dB 17.5 ms', c)):
    e8 = evenness(Rm, s, 8, F4); e16 = evenness(Rm, s, 16, F4)
    print(f"{nm:30s} deficit 8x8 " + '/'.join(f"{x:.1f}" for x in e8['dec']) + "  16x16 " + '/'.join(f"{x:.1f}" for x in e16['dec'])
          + "  sd 8x8 " + '/'.join(f"{x:.1f}" for x in e8['sd']) + f"  T60 {decay(Rm, s):.2f} s"
          + "  leak@28/40/50 " + '/'.join(f"{x:+.1f}" for x in leak(Rm, s)))
for nm, s in (('b4', b), ('c4', c)):
    h = headroom(Rm, s); print(f"{nm} flat max (corr) {h['flatmax']:.1f} dB limited @ {h['limited_at']} Hz; PEQ {h['peq']}; p10@40/45/50 {h['p10'][40]:.1f}/{h['p10'][45]:.1f}/{h['p10'][50]:.1f}")
