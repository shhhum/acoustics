"""followup7/footprint: the 100 Hz sub-to-low-mid hand-over versus stack yaw. GEOMETRY ONLY (direct sound, no room),
same method as followup4/frontsubs/step4_crossover.py (control: reproduce its A1 line at 110 Hz first).
 (a) same-stack path difference: distance to the 21-inch pair minus distance to the 12-inch pair of the SAME stack,
     at every listening position (8x8 x 3 ear heights). This is the part the stack geometry controls.
 (b) whole-system check as in step 4: phase of the summed four subs minus phase of each stack's 12-inch pair; one common
     delay removed; what is left cannot be fixed by a delay. Dominated by the OTHER stack's subs, which every
     front-corner layout has.
"""
import numpy as np, json, os
from fs import *
import geo
c0 = 343.; S = S_pool(8)

def step4(subs, tops_lr, f0):
    """subs: (n,3) all sub sources. tops_lr: list (left, right) of arrays (m,3) of low-mid sources per stack."""
    k = 2 * np.pi * f0 / c0
    r = np.linalg.norm(S[:, None, :] - subs[None, :, :], axis=2); ps = (np.exp(-1j * k * r) / r).sum(1)
    out = []
    for T in tops_lr:
        rt = np.linalg.norm(S[:, None, :] - T[None, :, :], axis=2); pt = (np.exp(-1j * k * rt) / rt).sum(1)
        out.append(np.angle(ps * np.conj(pt)))
    dphi = np.concatenate(out); m = np.angle(np.mean(np.exp(1j * dphi))); res = np.angle(np.exp(1j * (dphi - m)))
    err = 20 * np.log10(np.abs(1 + np.exp(1j * res)) / 2 + 1e-9); p10, p90 = np.percentile(np.degrees(res), [10, 90])
    return dict(common_offset_ms=float(-m / (2 * np.pi * f0) * 1e3), p10=float(p10), p90=float(p90),
                err_median=float(np.median(err)), err_worst_tenth=float(np.percentile(err, 10)), frac_worse_3dB=float(np.mean(err < -3)))

# ---- control: step4 A1 'tops on the corner (outer) sub' at 110 Hz, single top source at z 1.21 ----
xs = [0.5, 0.5 + BOXW + 0.005]; subs = np.array([p for p, _ in sym(xs)])
ctl = step4(subs, [np.array([[0.5, DF, 1.21]]), np.array([[W - 0.5, DF, 1.21]])], 110.)
print("CONTROL step4 A1 / tops on the corner sub @110 Hz. recorded: offset -0.2 ms, spread -80..+82 deg, median -0.5 dB, worst tenth -5.7 dB, 18 % worse than -3 dB")
print(f"   reproduced: offset {ctl['common_offset_ms']:+.1f} ms, spread {ctl['p10']:+.0f}..{ctl['p90']:+.0f} deg, median {ctl['err_median']:+.1f} dB, worst tenth {ctl['err_worst_tenth']:+.1f} dB, {100*ctl['frac_worse_3dB']:.0f} %\n")

RES = dict(control=ctl, angles={})
F0 = 100.; lam = c0 / F0
print(f"hand-over at {F0:.0f} Hz: wavelength {lam:.2f} m, quarter wave {lam/4:.2f} m ({1e3/F0/4:.1f} ms). Positions: 8x8 x 3 heights")
print(" yaw | (a) same stack, 21 pair minus 12 pair path: median  p10..p90  max|.| (m) -> worst phase (deg), summation loss at worst position (dB) | per ear height median (lying/seated/standing) | (b) all four subs vs each 12 pair: offset ms, spread deg, median dB, worst tenth dB, % worse than -3 dB")
for zs in (geo.Z_SUB, 0.49):
    print(f"--- 21-inch cone centre height {zs} m ---")
    for a in range(0, 91, 5):
        d = geo.drivers(a, z_sub=zs)
        sub = np.array([d['sub21_a'], d['sub21_b']]); lm = np.array([d['lm12_a'], d['lm12_b']])
        subR = np.array([geo.mirror(p) for p in sub]); lmR = np.array([geo.mirror(p) for p in lm])
        # (a) effective path of a pair = phase delay of the summed pair at F0 (direct sound)
        k = 2 * np.pi * F0 / c0
        def eff(Pts):
            r = np.linalg.norm(S[:, None, :] - Pts[None, :, :], axis=2); p = (np.exp(-1j * k * r) / r).sum(1)
            rm = r.mean(1); return rm - np.angle(p * np.exp(1j * k * rm)) / k      # unwrapped around the mean distance
        dp = np.concatenate([eff(sub) - eff(lm), eff(subR) - eff(lmR)])            # both stacks, own drivers only
        nz = len(S) // 3; byh = [float(np.median(np.concatenate([dp[i * nz:(i + 1) * nz], dp[len(S) + i * nz:len(S) + (i + 1) * nz]]))) for i in range(3)]
        med = float(np.median(dp)); p10, p90 = np.percentile(dp, [10, 90]); mx = float(np.abs(dp).max())
        # after one common delay (median removed): worst residual
        resid = dp - med; wphase = float(np.abs(resid).max() / lam * 360); wloss = float(20 * np.log10(abs(1 + np.exp(1j * np.radians(wphase))) / 2))
        b = step4(np.vstack([sub, subR]), [lm, lmR], F0)
        if zs == geo.Z_SUB:
            RES['angles'][str(a)] = dict(same_stack_path_m=dict(median=med, p10=float(p10), p90=float(p90), max_abs=mx, by_height_median=byh,
                                         worst_residual_phase_deg=wphase, worst_residual_sum_loss_db=wloss), all_subs_vs_lowmid=b)
        print(f" {a:3d} | {med:+.3f}  {p10:+.3f}..{p90:+.3f}  {mx:.3f} -> {wphase:4.1f} deg, {wloss:+.2f} dB | {byh[0]:+.3f}/{byh[1]:+.3f}/{byh[2]:+.3f} |"
              f" {b['common_offset_ms']:+.1f} ms, {b['p10']:+.0f}..{b['p90']:+.0f} deg, {b['err_median']:+.1f} dB, {b['err_worst_tenth']:+.1f} dB, {100*b['frac_worse_3dB']:.0f} %")
json.dump(RES, open(os.path.join(HERE, 'out', 'handover_by_angle.json'), 'w'), indent=1)
