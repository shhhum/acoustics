"""Hand-over between the 2 x 12-inch cone pair and the horn: beamwidth match and vertical crossover lobe.
Models [C]: cones = rigid pistons in a large baffle (radius from Sd 531 cm2 [DS 12NW100]), pair side by side,
centre spacing 0.335 m (two 319 mm frames in the 664 mm internal width, report 24).  Horn beamwidths: ME464 from the
digitised B&C map (scripts/followup4/aiming); other horns from the Keele mouth-size rule used in tops/coverage/model.py.
Crossover lobe: Linkwitz-Riley 24 dB/oct (LR24 = LR4), sources time-aligned for a seated listener 3 m away.
Run: python3 handover.py
"""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import horn1d as H
from fit_validate import me464_bw
C = 343.0; A12 = np.sqrt(531e-4 / np.pi); SP = 0.335; HORN_H = 1.71
def piston(f, th):
    z = 2 * np.pi * f / C * A12 * np.sin(np.radians(th)); z = np.where(np.abs(z) < 1e-6, 1e-6, z); return np.abs(2 * H._j1(z) / z)
def pair_bw(f, plane):
    """-6 dB beamwidth (deg). plane 'across' = plane containing both cones (horizontal for side-by-side), 'along' = other."""
    th = np.linspace(0, 90, 901); d = piston(f, th)
    if plane == 'across': d = d * np.abs(np.cos(np.pi * f / C * SP * np.sin(np.radians(th))))
    i = np.nonzero(d < 0.5)[0]; return 180.0 if len(i) == 0 else 2 * th[i[0]]
HORNS = {'ME464 (digitised map)': None, 'XT1464-size 60x50, 0.38x0.30 m': (60, 50, 0.38, 0.30), 'ME90-size 80x60, 0.27x0.27 m': (80, 60, 0.27, 0.27),
         'custom 90x50, 0.70x0.56 m': (90, 50, 0.70, 0.56)}
def horn_bw(name, f):
    if HORNS[name] is None: bh, bv = me464_bw(np.array([float(f)])); return float(bh[0]), float(bv[0])
    nh, nv, w, h = HORNS[name]; return float(H.keele_bw(f, nh, w)), float(H.keele_bw(f, nv, h))
F = [315, 400, 500, 630, 800, 1000, 1250, 1600]; out = dict(beamwidth=dict(f_Hz=F), lobe={}, demand={})
print('BEAMWIDTH (-6 dB, degrees; 180 = no control)')
print('  f Hz | 12-in pair H (side by side) | 12-in pair V | ' + ' | '.join(f'{n} H/V' for n in HORNS))
ph = [pair_bw(f, 'across') for f in F]; pv = [pair_bw(f, 'along') for f in F]
out['beamwidth']['pair_H'] = ph; out['beamwidth']['pair_V'] = pv
for n in HORNS: out['beamwidth'][n] = dict(H=[round(horn_bw(n, f)[0], 1) for f in F], V=[round(horn_bw(n, f)[1], 1) for f in F])
for i, f in enumerate(F):
    print(f'  {f:5d} | {ph[i]:5.0f} | {pv[i]:5.0f} | ' + ' | '.join(f'{horn_bw(n, f)[0]:4.0f}/{horn_bw(n, f)[1]:4.0f}' for n in HORNS))
def di(bh, bv): return float(H.molloy_di(min(bh, 180.0), min(bv, 180.0)))
print('\nDIRECTIVITY INDEX (Molloy, dB; 3.0 = half-space, no control): how much each source concentrates sound forward')
print('  f Hz | 12-in pair | ' + ' | '.join(n.split(',')[0] for n in HORNS)); out['di'] = dict(f_Hz=F, pair=[round(di(ph[i], pv[i]), 1) for i in range(len(F))])
for n in HORNS: out['di'][n] = [round(di(*horn_bw(n, f)), 1) for f in F]
for i, f in enumerate(F): print(f'  {f:5d} | {out["di"]["pair"][i]:5.1f} | ' + ' | '.join(f'{out["di"][n][i]:5.1f}' for n in HORNS))
print('\nMATCH at candidate crossovers: horn minus pair, beamwidth H / V (deg) and DI (dB)'); out['match'] = {}
fine = np.geomspace(350, 1600, 160)
for n in HORNS:
    out['match'][n] = {}
    for f in (400, 450, 500, 630, 800, 1000, 1200):
        bh, bv = horn_bw(n, f); p_h, p_v = pair_bw(f, 'across'), pair_bw(f, 'along')
        out['match'][n][str(f)] = dict(dH=round(bh - p_h), dV=round(bv - p_v), dDI=round(di(bh, bv) - di(p_h, p_v), 1))
    dd = np.array([abs(di(*horn_bw(n, f)) - di(pair_bw(f, 'across'), pair_bw(f, 'along'))) for f in fine]); ok = fine[dd <= 1.0]
    out['match'][n]['di_within_1dB_Hz'] = [round(float(ok.min())), round(float(ok.max()))] if len(ok) else None
    print(f'  {n}: ' + '; '.join(f'{f} Hz H {v["dH"]:+d} V {v["dV"]:+d} DI {v["dDI"]:+.1f}' for f, v in out['match'][n].items() if f != 'di_within_1dB_Hz')
          + f' | DI within 1 dB over {out["match"][n]["di_within_1dB_Hz"]} Hz')
print('  (stacked pair instead of side by side simply swaps the pair H and V columns: e.g. 500 Hz pair H 180 / V 82)')

# ---------------- vertical crossover lobe ----------------
def lr4_sum(f, fc, dpath):
    """|LP + HP| for LR4 (both in phase when dpath = 0). dpath = extra path of the cone pair relative to the aligned case (m)."""
    q = (f / fc) ** 4; return np.abs(1 / (1 + q) * np.exp(-2j * np.pi * f * dpath / C) + q / (1 + q))
def dpath(dist, ear, d, ref=(3.0, 0.9)):
    g = lambda D, h: np.hypot(D, HORN_H - d - h) - np.hypot(D, HORN_H - h); return g(dist, ear) - g(*ref)
LIST = [('lying 1.5 m', 1.5, 0.3), ('seated 1.5 m', 1.5, 0.9), ('standing 1.5 m', 1.5, 1.6), ('lying 3 m', 3.0, 0.3), ('seated 3 m (aligned)', 3.0, 0.9),
        ('standing 3 m', 3.0, 1.6), ('lying 5 m', 5.0, 0.3), ('standing 5 m', 5.0, 1.6)]
# control: report 24 item 9 (aligned at room centre; lying 1.5 m; d 0.41 m): -2.0 dB at 400 Hz, -2.7 dB at 500 Hz (fc 400)
print('\nCONTROL vs report 24 item 9 (fc 400 Hz, d 0.41 m, lying 1.5 m): report -2.0 dB @400, -2.7 dB @500, -3.0/-4.0 for d 0.49')
for ref in ((3.0, 0.9), (3.6, 0.9), (4.26, 0.9), (4.26, 1.6)):
    print(f'   aligned at {ref}: d0.41 {20*np.log10(lr4_sum(400,400,dpath(1.5,0.3,0.41,ref))):+.1f} @400, {20*np.log10(lr4_sum(500,400,dpath(1.5,0.3,0.41,ref))):+.1f} @500;'
          f'  d0.49 {20*np.log10(lr4_sum(400,400,dpath(1.5,0.3,0.49,ref))):+.1f} @400, {20*np.log10(lr4_sum(500,400,dpath(1.5,0.3,0.49,ref))):+.1f} @500')
print('\nCROSSOVER LOBE: summed level at the crossover frequency, dB re perfect sum.  Null angle = degrees below horizontal (far field).')
for d in (0.31, 0.41, 0.44):
    print(f' centre-to-centre {d} m ' + ('(small horn directly above the cones)' if d == 0.31 else '(ME464, cones mounted high)' if d == 0.41 else '(0.56 m tall custom horn)'))
    out['lobe'][str(d)] = {}
    for fc in (400, 450, 500, 630, 800, 1000, 1200):
        lam = C / fc; s0 = np.sin(np.arctan2(HORN_H - 0.9, 3.0)); nulls = []
        for sgn in (1, -1):
            for m in (1, 3):
                s = s0 + sgn * m * lam / (2 * d)
                if abs(s) <= 1: nulls.append(round(float(np.degrees(np.arcsin(s))), 1))
        lv = {n: float(20 * np.log10(max(1e-3, lr4_sum(fc, fc, dpath(D, h, d))))) for n, D, h in LIST}
        fw = np.geomspace(fc / 1.26, fc * 1.26, 41); worst = {n: float(min(20 * np.log10(np.maximum(1e-3, lr4_sum(fw, fc, dpath(D, h, d)))))) for n, D, h in LIST}
        inside = [a for a in nulls if 2 <= a <= 44]
        print(f'   fc {fc:5d} Hz: nulls at {nulls if nulls else "none"} deg ({"INSIDE 2-44 deg listener window: " + str(inside) if inside else "none inside the 2-44 deg listener window"}) | '
              + ', '.join(f'{n.split(" (")[0]} {lv[n]:+.1f}' for n, _, _ in LIST if 'aligned' not in n))
        out['lobe'][str(d)][str(fc)] = dict(null_deg_below_horizontal=nulls, nulls_in_listener_window=inside, level_dB={k: round(v, 1) for k, v in lv.items()},
                                           worst_within_third_octave_dB={k: round(v, 1) for k, v in worst.items()})
# ---------------- what a higher crossover does to the 12-inch pair ----------------
print('\n12NW100 PAIR IF THE CROSSOVER MOVES UP')
BANDS = [125, 250, 500, 1000, 2000]; REQ = [124.8, 126.6, 124.3, 124.7, 122.7]       # report 23, 2-point club, peak dB at 1 m per octave [C there]
f = np.geomspace(88, 2830, 2000); psd = np.zeros_like(f)
for b, r in zip(BANDS, REQ):
    m = (f >= b / np.sqrt(2)) & (f < b * np.sqrt(2)); psd[m] = 10 ** (r / 10) / (f[m] * np.log(2))      # pink inside each octave
def cone_demand(fc): hp = (f / 100) ** 4 / (1 + (f / 100) ** 4); lp = 1 / (1 + (f / fc) ** 4); return 10 * np.log10(np.trapezoid(psd * (hp * lp) ** 2, f))
base = cone_demand(400)
for fc in (400, 450, 500, 630, 800, 1000, 1200):
    ka = 2 * np.pi * fc / C * A12; dd = cone_demand(fc) - base
    print(f'   fc {fc:5d} Hz: ka of one cone {ka:.2f}; pair beamwidth H {pair_bw(fc,"across"):.0f} / V {pair_bw(fc,"along"):.0f} deg; extra acoustic demand on the pair {dd:+.1f} dB '
          f'-> report-23 margin +1.4 dB becomes {1.4-dd:+.1f} dB (flat-sensitivity assumption)')
    out['demand'][str(fc)] = dict(ka=round(ka, 2), pair_bw_H=pair_bw(fc, 'across'), pair_bw_V=pair_bw(fc, 'along'), extra_demand_dB=round(float(dd), 2), margin_dB=round(float(1.4 - dd), 2))
print(f'   12NW100 voice-coil inductance corner Re/(2 pi Le) = {5.1/(2*np.pi*1.9e-3):.0f} Hz [C from DS Re 5.1 ohm, Le 1.9 mH]; B&C rated range 45-1500 Hz [DS]')
json.dump(out, open(os.path.join(HERE, 'handover_results.json'), 'w'), indent=1)
