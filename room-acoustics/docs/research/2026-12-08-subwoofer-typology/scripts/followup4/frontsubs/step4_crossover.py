# Step 4: what each layout does to the sub-to-top hand-over at 100-120 Hz. GEOMETRY ONLY (direct sound, no room):
# a deliberately simple check of how far apart the sub signal and the top signal arrive across the listening area.
#  - top low-mid source (2x12 box) at z 1.21 m; sub sources as in the layouts (front boxes only; a rear canceller pair is
#    assumed low-passed below the hand-over and is ignored here).
#  - at every position (8x8 x 3 heights) and for each top (left, right): phase of the summed sub arrivals minus phase of the
#    top arrival at 110 Hz. One common sub/top delay is then chosen (what a DSP can do). What is left is the spread that no
#    delay can remove; summation error = 20 log10(|1 + e^{j dphi}| / 2) for equal levels at the crossover point.
import numpy as np, json, os
from fs import *
c0 = 343.; f0 = 110.; k = 2 * np.pi * f0 / c0
S = S_pool(8); LAY = LAYOUTS(); ZT = 1.21
TOPS = {  # layout -> (x of left top, y, note)
 'REF-A front corners only, 2 boxes': [(0.5, DF, 'on the corner sub')],
 'REF-C front corners + rear inverted delayed pair (current recommendation)': [(0.5, DF, 'on the corner sub')],
 'A1 two per front corner, side by side (upright)': [(0.5, DF, 'on the corner (outer) sub'), (0.5 + BOXW + 0.005, DF, 'on the inner sub')],
 'A2 two per front corner, stacked 2 high (1.95 m)': [(0.5 + BOXW + 0.005, 0.60, 'on a 1.0 m stand inboard of the sub stack')],
 'B1 spread at 1/8, 3/8, 5/8, 7/8 of the width': [(W / 8, DF, 'on the outer subs')],
 'B2 corners + quarter points': [(0.5, DF, 'on the corner subs'), (W / 4, DF, 'on the quarter-point subs')],
 'C1 lying plinth, centred (3.9 m long, 0.71 m high)': [(W / 2 - 1.5 * BOXH, DF, 'on the plinth ends + 0.26 m riser'), (0.5, DF, 'in the corners on 1.0 m stands')],
 'C2 lying plinth in two wings from the corners (centre 2.3 m free)': [(0.02 + 0.5 * BOXH, DF, 'on the outer plinth box + 0.26 m riser')],
 'D1 two corners + two at the front-wall centre': [(0.5, DF, 'on the corner subs')],
 'D2 all four as one centre block (2 wide x 2 high)': [(0.5, DF, 'in the corners on 1.0 m stands'), (W / 2 - 1.3, 0.60, 'flanking the block on 1.0 m stands')],
}
RES = {}
print(f"hand-over check at {f0:.0f} Hz (wavelength {c0/f0:.2f} m, quarter wave {c0/f0/4:.2f} m = {1e3/f0/4:.1f} ms)")
for nm, tl in TOPS.items():
    subs = np.array([p for p, _ in LAY[nm]['src'] if p[1] < 2.0])
    r = np.linalg.norm(S[:, None, :] - subs[None, :, :], axis=2)                 # (nS, nSub)
    ps = (np.exp(-1j * k * r) / r).sum(1)
    for (xt, yt, note) in tl:
        out = []
        for X in (xt, W - xt):
            rt = np.linalg.norm(S - np.array([X, yt, ZT]), axis=1); out.append(np.angle(ps * np.exp(1j * k * rt)))   # sub phase re top
        dphi = np.concatenate(out)
        # best common delay = circular mean
        m = np.angle(np.mean(np.exp(1j * dphi))); res = np.angle(np.exp(1j * (dphi - m)))
        err = 20 * np.log10(np.abs(1 + np.exp(1j * res)) / 2 + 1e-9)
        dly = -m / (2 * np.pi * f0) * 1e3     # >0: sub arrives later than the top on average -> delay the tops by this much
        p10, p90 = np.percentile(np.degrees(res), [10, 90])
        d = dict(tops=note, top_xy=(round(xt, 2), round(yt, 2)), mean_offset_ms=float(dly), spread_deg_p10_p90=(float(p10), float(p90)),
                 spread_ms=float((p90 - p10) / 360 / f0 * 1e3), sum_err_worst_tenth_db=float(np.percentile(err, 10)), sum_err_median_db=float(np.median(err)),
                 frac_worse_than_3dB=float(np.mean(err < -3)))
        RES.setdefault(nm, []).append(d)
        print(f"{nm[:52]:52s} | tops {note:42s} | common offset {dly:+5.1f} ms | residual spread p10..p90 {p10:+5.0f}..{p90:+4.0f} deg ({d['spread_ms']:.1f} ms) | "
              f"summation error median {d['sum_err_median_db']:+.1f} dB, worst tenth {d['sum_err_worst_tenth_db']:+.1f} dB, positions worse than -3 dB: {100*d['frac_worse_than_3dB']:.0f} %")
json.dump(RES, open(os.path.join(HERE, 'out', 'step4_crossover.json'), 'w'), indent=1)
