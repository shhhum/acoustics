"""control.py - checks run BEFORE any new result (report 46).

1. Self-checks of the new code (inverse-square law, on-axis level, mirror symmetry, power budget = 100 %,
   image-source sanity: a perfectly reflecting floor under an omni source adds the expected energy).
2. Lobe check against the digitised B&C ME464 contour data.
3. CONTROL against report 35: reflections OFF, toe-in 45 deg, source at 0.76 m from each wall, 1.70 m high,
   tilt 10 deg down, report-35 floor (0.2 m grid, >= 0.3 m from walls, >= 1.0 m from a stack, ears
   0.3/0.9/1.6 m pooled). Recorded there (WITH its floor/ceiling/one-wall reflections):
   70x55 -> 2.14-2.16 dB sd, 80x60 -> 1.98 dB, 90x60 -> 1.87 dB; toe-in table for 70x55.
"""
import numpy as np
import model2 as m
import metrics as M

print("=== 1. self-checks ===")
horn = m.Horn()
s = m.Source([1.0, 1.0, 1.0], 0.0, "L", tilt_deg=0.0)
P = np.array([[1.0, 2.0, 1.0], [1.0, 3.0, 1.0], [1.0, 5.0, 1.0]])
f, r = m.source_field(s, horn, P, "none")
print("on-axis 1/2/4 m, 1 kHz, dB re 1 m: ", np.round(m.db(f[1000][0]), 3), "(expect 0, -6.02, -12.04 minus air 0.005 dB/m)")
# mirror symmetry
sL = m.whole_stack_source(30, "L"); sR = m.whole_stack_source(30, "R")
P = np.array([[1.3, 2.2, 0.9], [4.0, 4.4, 1.6]]); Pm = P.copy(); Pm[:, 0] = m.LX - Pm[:, 0]
fl, _ = m.source_field(sL, horn, P, "medium"); fr, _ = m.source_field(sR, horn, Pm, "medium")
print("mirror symmetry L vs R, max |diff| dB:", max(np.abs(m.db(fl[b][0] + fl[b][1]) - m.db(fr[b][0] + fr[b][1])).max() for b in m.BANDS))
pb = m.power_budget(sL, horn)
print("power budget sums to", round(sum(v for k, v in pb.items() if k != "DI_dB"), 6), " DI (A-wtd mean of bands) %.1f dB" % pb["DI_dB"])
# image sanity: omni-like check using a horn aimed straight down at the floor is awkward; instead check
# that the floor image of an on-axis horizontal horn equals 1/r_image^2 * pattern at the mirrored angle
s0 = m.Source([3.0, 1.0, 1.0], 0.0, "L", tilt_deg=0.0)
Pp = np.array([[3.0, 3.0, 1.0]])
m.ROOMS["_test"] = dict(wall=0.0, floor=1.0, ceil=0.0)
ft, _ = m.source_field(s0, horn, Pp, "_test")
rim = np.hypot(2.0, 2.0); ang = np.degrees(np.arctan2(2.0, 2.0))
exp = 10 ** (horn.gain_db(1000, np.array([ang]), np.array([0.0])) / 10) / rim ** 2 * 10 ** (-0.005 * rim / 10)
print("floor image, 1 kHz: model %.6f  hand %.6f" % (ft[1000][1][0], exp[0]))
del m.ROOMS["_test"]

print("\n=== 2. lobe vs digitised ME464 contours (half-angles, deg) ===")
print("band   H: -6   -12   -18   -24 |  V: -6   -12   -18   -24   (TABLE anchors; -12..-24 are the digitised data by construction)")
for b in m.BANDS:
    H, V = horn.anch[b]
    print("%5d  " % b + " ".join("%5.1f" % x for x in H) + " | " + " ".join("%5.1f" % x for x in V))
for lobe in ("COS", "P13"):
    hh = m.Horn(lobe=lobe)
    errs = []
    for b in m.BANDS:
        H, V = horn.anch[b]
        for k, lev in ((1, -12), (2, -18), (3, -24)):
            if H[k] < 169:
                errs.append(hh.gain_db(b, np.array([H[k]]), np.array([1.0]))[0] - lev)
            if V[k] < 169:
                errs.append(hh.gain_db(b, np.array([V[k]]), np.array([0.0]))[0] - lev)
    print("lobe %s (80x60): rms error at the digitised -12/-18/-24 dB contour angles = %.1f dB" % (lobe, np.sqrt(np.mean(np.square(errs)))))

print("\n=== 3. CONTROL vs report 35 (reflections off, 45 deg, source 0.76/0.76/1.70 m, tilt 10 deg, r35 floor) ===")
rec = {"70x55": "2.14-2.16", "80x60": "1.98", "90x60": "1.87"}
def ctrl(h6, v6, lobe, room, yaw=45.0):
    hn = m.Horn(h6, v6, lobe)
    sL = m.Source([0.76, 0.76, 1.70], yaw, "L"); sR = m.Source([m.LX - 0.76, 0.76, 1.70], yaw, "R")
    return M.evaluate(sL, sR, hn, room=room, floor="r35", step=0.2)
print("horn    lobe   | sd direct-only | sd r35-like refl. | sd dead | sd medium | q10 direct | recorded r35 sd (its own reflections)")
for name, h6, v6 in (("70x55", 35, 27.5), ("80x60", 40, 30), ("90x60", 45, 30)):
    for lobe in ("TABLE", "COS", "P13"):
        r0 = ctrl(h6, v6, lobe, "none"); r1 = ctrl(h6, v6, lobe, "dead"); r2 = ctrl(h6, v6, lobe, "medium")
        r3 = ctrl(h6, v6, lobe, "r35like")
        print("%-7s %-6s |     %5.2f      |       %5.2f       |  %5.2f  |   %5.2f   |   %6.1f   | %s" % (
            name, lobe, r0["a_sd_direct"], r3["a_sd_total"], r1["a_sd_total"], r2["a_sd_total"], r0["b_q10_direct"], rec[name]))
print("\nToe-in at the fixed control position, 70x55 (recorded r35 sd: 20:2.46 30:2.24 35:2.19 40:2.16 45:2.14 50:2.17 55:2.26 60:2.44;")
print("   recorded stereo overlap: 20:0.22 30:0.39 35:0.48 40:0.60 45:0.65 50:0.63 55:0.58 60:0.54)")
print("toe  | TABLE sd dir | P13 sd dir | P13 sd r35-like | P13 overlap(3 dB) | TABLE overlap(3 dB)")
for yaw in (20, 30, 35, 40, 45, 50, 55, 60):
    a = ctrl(35, 27.5, "TABLE", "none", yaw); b = ctrl(35, 27.5, "P13", "none", yaw); c = ctrl(35, 27.5, "P13", "r35like", yaw)
    print("%3d  |    %5.2f     |   %5.2f    |    %5.2f    |       %4.2f        |   %4.2f" % (
        yaw, a["a_sd_direct"], b["a_sd_direct"], c["a_sd_total"],
        b["c_area_3dB_only"] / b["floor_area_m2"], a["c_area_3dB_only"] / a["floor_area_m2"]))
