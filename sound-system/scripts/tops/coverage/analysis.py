"""Part 1 / 3 analysis: 2-point vs 4-point (signal options), comb filtering, delays, stereo zones,
spill, hot spots, notch table, kick-region coherent response, maps.json.  All values COMPUTED."""
import json, sys, numpy as np, model as m

PAT = sys.argv[1] if len(sys.argv) > 1 else '90x60'
HS = float(sys.argv[2]) if len(sys.argv) > 2 else 1.6
TILT = float(sys.argv[3]) if len(sys.argv) > 3 else -10.0
TARGET = 118.0
OUT = {}

# --------------- helpers ---------------
def direct_info(src, rec):
    """per-stack direct arrival time (ms) and broadband-A direct level (dB) incl. gain"""
    T = []; L = []
    for s in src:
        E = m.band_energy([s], rec, direct_only=True)
        L.append(m.bbA(E)); T.append(np.linalg.norm(rec - s.pos, axis=1) / m.C * 1000 + s.tau * 1000)
    return np.array(T), np.array(L)


def delay_spread(T, L, win=10.0):
    ok = L >= L.max(axis=0) - win
    Tm = np.where(ok, T, np.nan)
    return np.nanmax(Tm, axis=0) - np.nanmin(Tm, axis=0)


def echo_metrics(T, L, src):
    """precedence winner = earliest stack within 10 dB of loudest; echo risk = later stack with dt>20ms & dL>-6 dB
    re the winner, or dt>30ms & dL>-10 dB"""
    ok = L >= L.max(axis=0) - 10
    Tw = np.where(ok, T, np.inf); iw = np.argmin(Tw, axis=0)
    n = T.shape[1]; t0 = T[iw, np.arange(n)]; l0 = L[iw, np.arange(n)]
    dt = T - t0; dL = L - l0
    risk20 = np.any((dt > 20) & (dL > -6), axis=0); risk30 = np.any((dt > 30) & (dL > -10), axis=0)
    risk10 = np.any((dt > 10) & (dL > -6), axis=0)
    front = np.array([src[i].name[0] == 'F' for i in iw])
    return risk10, risk20, risk30, front


def stereo_zone(T, L, chans):
    """chans: dict 'L': [idx], 'R': [idx]; zone where first arrivals within 1 ms and levels within 3 dB"""
    res = {}
    for c, idx in chans.items():
        Lc = 10 * np.log10(np.sum(10 ** (L[idx] / 10), axis=0))
        ok = L[idx] >= Lc - 10
        tc = np.min(np.where(ok, T[idx], np.inf), axis=0)
        # smear: a second same-channel arrival within 6 dB and > 5 ms later
        if len(idx) > 1:
            tt = np.sort(np.where(L[idx] >= Lc - 6, T[idx], np.inf), axis=0)
            smear = np.isfinite(tt[1]) & (tt[1] - tt[0] > 5)
        else:
            smear = np.zeros_like(tc, bool)
        res[c] = (Lc, tc, smear)
    zone = (np.abs(res['L'][1] - res['R'][1]) <= 1.0) & (np.abs(res['L'][0] - res['R'][0]) <= 3.0)
    clean = zone & ~res['L'][2] & ~res['R'][2]
    return zone, clean


def fine_LA(z, step=0.05):
    xs = np.arange(0.5, 5.7 + 1e-9, step); ys = np.arange(1.5, 5.0 + 1e-9, step)
    X, Y = np.meshgrid(xs, ys)
    return np.column_stack([X.ravel(), Y.ravel(), np.full(X.size, z)]), step * step


def comb_period(src, f, z=1.6, y=3.0):
    xs = np.arange(0.5, 5.7, 0.005); rec = np.column_stack([xs, np.full_like(xs, y), np.full_like(xs, z)])
    b = int(np.argmin(np.abs(np.log(m.BANDS / f))))
    pc = np.abs(m.coherent_p(src, rec, f)) ** 2
    Ei = np.zeros(len(rec))
    for s in src:
        for r, az, el, re in m.path_set(s, rec):
            Ei += 10 ** ((m.att_db(s.pat, f, az, el) + s.g - m.AIR[b] * r) / 10) / r ** 2 * re[b]
    d = 10 * np.log10(pc / Ei)
    mins = [i for i in range(1, len(d) - 1) if d[i] < d[i - 1] and d[i] <= d[i + 1] and d[i] < -6]
    per = float(np.mean(np.diff(xs[mins]))) if len(mins) > 1 else None
    return per, len(mins), float(d.min()), float(np.percentile(d, 5))


def opening_spill(src):
    ys = np.arange(2.35, 3.3, 0.1); zs = np.arange(0.05, 2.1, 0.1)
    Y, Z = np.meshgrid(ys, zs)
    Es = []
    for xw in (0.02, m.W - 0.02):
        rec = np.column_stack([np.full(Y.size, xw), Y.ravel(), Z.ravel()])
        E = np.zeros((7, len(rec)))
        for s in src:
            # direct + floor + ceiling only (no wall image at the opening itself)
            for vert in m.VERT[:3]:
                mr = m.mirror(rec, None, vert); v = mr - s.pos; r = np.linalg.norm(v, axis=1)
                ca, sa = np.cos(-s.az0), np.sin(-s.az0); ct, st = np.cos(np.radians(-s.tilt)), np.sin(np.radians(-s.tilt))
                x1 = ca * v[:, 0] - sa * v[:, 1]; y1 = sa * v[:, 0] + ca * v[:, 1]; z1 = v[:, 2]
                x2 = ct * x1 - st * z1; z2 = st * x1 + ct * z1
                az = np.degrees(np.arctan2(y1, x2)); el = np.degrees(np.arctan2(z2, np.hypot(x2, y1)))
                rf = (m.R_FLOOR ** vert[0]) * (m.R_CEIL ** vert[1])
                for b, f in enumerate(m.BANDS):
                    E[b] += 10 ** ((m.att_db(s.pat, f, az, el) + s.g - m.AIR[b] * r) / 10) / r ** 2 * rf
        Es.append(E)
    E = np.concatenate(Es, axis=1)
    return 10 * np.log10(np.mean(np.tensordot(m.WBB, E, axes=1))), [float(10 * np.log10(np.mean(E[b]))) for b in range(7)]


FOOT = lambda occ: np.zeros(m.XX.size, bool) | np.any([((np.abs(m.XX - cx) < 0.75) & (np.abs(m.YY - cy) < 0.75)).ravel()
                                                        for cx, cy in occ], axis=0)


def evaluate(name, src, chans_sets):
    R = {}
    occ = [(0, 0), (m.W, 0)] + ([(0, m.D), (m.W, m.D)] if len(src) == 4 else [])
    foot = FOOT(occ)
    res_e = {}
    for z in m.EARS:
        rec = m.grid(z); E = m.band_energy(src, rec)
        res_e[z] = E
        Lb = m.bbA(E)
        R[f'bbA_{z}'] = m.stats(Lb)
        R[f'band_std_{z}'] = [float(np.std(m.db(E[b])[m.LA])) for b in range(7)]
        R[f'band_p95p5_{z}'] = [float(np.percentile(m.db(E[b])[m.LA], 95) - np.percentile(m.db(E[b])[m.LA], 5)) for b in range(7)]
    L16 = m.bbA(res_e[1.6]); L09 = m.bbA(res_e[0.9]); L03 = m.bbA(res_e[0.3])
    la_mean = R['bbA_1.6']['mean_energy_db']
    worst = min(L16[m.LA].min(), L09[m.LA].min())
    R['req_spl1m_front'] = TARGET - worst
    R['req_spl1m_front_incl_lying'] = TARGET - min(worst, L03[m.LA].min())
    R['req_spl1m_rear'] = R['req_spl1m_front'] + (src[2].g if len(src) == 4 else np.nan)
    iw = np.argmin(np.where(m.LA, L16, np.inf)); R['worst_point_1.6'] = [float(m.XX.ravel()[iw]), float(m.YY.ravel()[iw])]
    # named points
    s0 = src[0]
    hot = np.array([[s0.pos[0] + np.cos(s0.az0), s0.pos[1] + np.sin(s0.az0), z] for z in m.EARS])
    cen = np.array([[m.W / 2, m.D / 2, z] for z in m.EARS])
    far = np.array([[m.W / 2, 5.0, z] for z in m.EARS])
    for nm, P in (('hot_1m_FL', hot), ('centre', cen), ('rear_centre_y5', far)):
        R[nm] = [float(v - la_mean) for v in m.bbA(m.band_energy(src, P))]   # re LA mean at 1.6 m, ears 0.3/0.9/1.6
    allowed = m.LA | (~foot)
    R['area_gt_mean+6dB_m2'] = float(np.sum((L16 > la_mean + 6) & ~foot) * 0.04)
    R['max_floor_re_mean'] = float(np.max(L16[~foot]) - la_mean)
    R['LA_area_gt_mean+3dB_m2'] = float(np.sum((L16 > la_mean + 3) & m.LA) * 0.04)
    R['LA_area_gt_mean+6dB_m2'] = float(np.sum((L16 > la_mean + 6) & m.LA) * 0.04)
    R['LA_max_re_mean'] = float(np.max(L16[m.LA]) - la_mean)
    R['LA_min_re_mean'] = float(np.min(L16[m.LA]) - la_mean)
    R['LA_mean_abs_1.6'] = la_mean
    # delays / precedence
    rec = m.grid(1.6); T, Ld = direct_info(src, rec)
    ds = delay_spread(T, Ld)
    R['delay_spread_LA'] = dict(max=float(ds[m.LA].max()), mean=float(ds[m.LA].mean()),
                                area_gt10=float(np.sum(ds[m.LA] > 10) * 0.04), area_gt20=float(np.sum(ds[m.LA] > 20) * 0.04),
                                area_gt30=float(np.sum(ds[m.LA] > 30) * 0.04))
    r10, r20, r30, front = echo_metrics(T, Ld, src)
    R['echo_area_dt10_dL-6_m2'] = float(np.sum(r10[m.LA]) * 0.04)
    R['echo_area_dt20_dL-6_m2'] = float(np.sum(r20[m.LA]) * 0.04)
    R['echo_area_dt30_dL-10_m2'] = float(np.sum(r30[m.LA]) * 0.04)
    R['front_localised_frac'] = float(np.mean(front[m.LA]))
    ef = np.array([10 ** (Ld[i] / 10) for i in range(len(src))])
    behind = np.array([src[i].pos[1] > rec[:, 1] for i in range(len(src))])
    R['rear_energy_frac_mean'] = float(np.mean((np.sum(ef * behind, 0) / np.sum(ef, 0))[m.LA]))
    # stereo zones on a 5 cm grid
    recf, dA = fine_LA(1.6); Tf, Lf = direct_info(src, recf)
    for cname, ch in chans_sets.items():
        zone, clean = stereo_zone(Tf, Lf, ch)
        R[f'stereo_{cname}'] = dict(zone_m2=float(zone.sum() * dA), clean_zone_m2=float(clean.sum() * dA))
    R['LA_area_m2'] = float(len(recf) * dA)
    # comb filtering for correlated content (coherent narrowband vs incoherent)
    for f in (250, 1000, 4000):
        b = int(np.argmin(np.abs(np.log(m.BANDS / f))))
        for z in (0.9, 1.6):
            rec = m.grid(z); pc = np.abs(m.coherent_p(src, rec, f)) ** 2
            pd = np.abs(m.coherent_p(src, rec, f, direct_only=True)) ** 2
            Ei = res_e[z][b]; Edi = m.band_energy(src, rec, direct_only=True)[b]
            d = 10 * np.log10(pc / Ei)[m.LA]; dd = 10 * np.log10(pd / Edi)[m.LA]
            R[f'comb_{f}_{z}'] = dict(p5=float(np.percentile(d, 5)), min=float(d.min()), frac_lt_m6=float(np.mean(d < -6)),
                                     std_coh=float(np.std(10 * np.log10(pc)[m.LA])),
                                     direct_only_p5=float(np.percentile(dd, 5)), direct_only_frac_lt_m6=float(np.mean(dd < -6)))
        R[f'comb_period_{f}_y3'] = comb_period(src, f)
    # band-averaged coherent (correlated programme) uniformity, 125 & 250 Hz
    for b in (0, 1):
        for z in m.EARS:
            Ec = m.band_coherent_energy(src, m.grid(z), b)
            R[f'bandcoh_std_{int(m.BANDS[b])}_{z}'] = float(np.std(m.db(Ec)[m.LA]))
    R['spill_bbA_re_LA'], bands = opening_spill(src)
    R['spill_bands_re_LA_band'] = [float(bands[b] - 10 * np.log10(np.mean(res_e[1.6][b][m.LA]))) for b in range(7)]
    R['spill_bbA_re_LA'] = float(R['spill_bbA_re_LA'] - la_mean)
    return R


def lay(kind, g=0.0, d=0.0, pat=PAT):
    return m.layout(kind, HS, pat, TILT, g, d)

ch2 = {'LR': {'L': [0], 'R': [1]}}
ch4 = {'sameside': {'L': [0, 2], 'R': [1, 3]}, 'diagonal': {'L': [0, 3], 'R': [1, 2]}}
cfgs = {'2pt': (lay('2pt'), ch2), '4pt_equal': (lay('4pt'), ch4)}
for g in (-3, -6, -10):
    for d in (0, 5, 10, 15):
        cfgs[f'4pt_fill_g{g}_d{d}'] = (lay('4pt', g, d), ch4)
for k, (s, ch) in cfgs.items():
    OUT[k] = evaluate(k, s, ch)
    r = OUT[k]
    print(f"{k:20s} bbA1.6 std {r['bbA_1.6']['std']:.2f} rng {r['bbA_1.6']['range']:.1f} | req F {r['req_spl1m_front']:.1f} | hot {r['hot_1m_FL'][2]:+.1f} cen {r['centre'][2]:+.1f} rear {r['rear_centre_y5'][2]:+.1f} | dly max {r['delay_spread_LA']['max']:.1f} >10 {r['delay_spread_LA']['area_gt10']:.1f}m2 | echo10/20/30 {r['echo_area_dt10_dL-6_m2']:.1f}/{r['echo_area_dt20_dL-6_m2']:.1f}/{r['echo_area_dt30_dL-10_m2']:.1f} | frontloc {r['front_localised_frac']:.2f} rearE {r['rear_energy_frac_mean']:.2f} | spill {r['spill_bbA_re_LA']:+.1f}")
json.dump(OUT, open(f'results_{PAT}_{HS}_{int(TILT)}.json', 'w'), indent=1, default=float)
