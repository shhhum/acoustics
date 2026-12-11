"""extra_position.py - one-variable test for report 46: aim fixed at 45 deg, horn mouth moved along the room
diagonal (distance d from BOTH walls), floor held fixed (the 45-deg rectangular-stack floor), medium room.
Answers: does a box shape that lets the horn sit deeper in the corner change mid/high coverage?"""
import json, os
import numpy as np
import model2 as m, metrics as M
horn = m.Horn()
P2 = m.floor_grid(0.1)
ok, near = m.stack_floor_mask(P2, [m.stack_geometry(45, "L"), m.stack_geometry(45, "R")], 0.3)
out = {}
print("d from each wall | sd tot | q10 | stereo m2 | D/R | near side+front wall % | openings % | centre sd")
for d in (0.40, 0.55, 0.76, 0.90, 1.03, 1.20):
    for room in ("medium",):
        sL = m.Source([d, d, m.MOUTH_Z], 45, "L"); sR = m.Source([m.LX - d, d, m.MOUTH_Z], 45, "R")
        r = M.evaluate(sL, sR, horn, room, fixed_mask=(ok, near)); b = M.budget(sL, sR, horn)
        out[d] = dict(r, **b)
        print("      %.2f       |  %.2f  | %.1f |   %4.1f    | %.1f |        %4.1f            |   %.2f     | %.2f" % (
            d, r["a_sd_total"], r["b_q10_total"], r["c_area_3dB_5ms"], r["d_DR_mean"],
            b["e_pct_near_side_wall"] + b["e_pct_front_wall"], b["e_pct_openings"], r["f_centre_sd"]))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "extra_position.json"), "w"), indent=1)
