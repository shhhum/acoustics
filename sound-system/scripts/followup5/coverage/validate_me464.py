"""Validate the parametric horn against the digitised ME464 + DCX464 datasheet map
(scripts/followup4/aiming/me464_directivity_digitised.json, from https://marketing.bcspeakers.com/ME464.pdf).
The map only shows contours at -12, -18, -24 ... dB, so the error is measured as: parametric attenuation (dB)
evaluated at each digitised contour angle, minus the contour level. python3 validate_me464.py > validate_out.txt"""
import json, os, itertools, numpy as np, hmodel as Hm
HERE = os.path.dirname(os.path.abspath(__file__))
DIG = json.load(open(os.path.join(HERE, '..', '..', 'followup4', 'aiming', 'me464_directivity_digitised.json')))['contours_deg_off_axis']
FREQS = [500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000]
LEV = (-12, -18, -24)


def resid(h, levels=LEV, freqs=FREQS):
    out = []
    for plane in ('horizontal', 'vertical'):
        for f in freqs:
            for L in levels:
                a = DIG[plane][str(f)][str(L)]['mean']
                if a >= 179: continue
                att = float(h.att(f, a, 0.0) if plane == 'horizontal' else h.att(f, 0.0, a))
                out.append((plane, f, L, a, att - L))
    return out


def rms(h, **kw):
    r = np.array([x[4] for x in resid(h, **kw)]); return float(np.sqrt(np.mean(r ** 2))), float(np.mean(r)), float(np.abs(r).max()), len(r)


cases = {
    'A nominal 70x55, Gaussian lobe (p=2), hard Keele max, no HF beaming, -20 dB floor [form used in reports 18-26]':
        Hm.Horn(70, 55, p=2.0, n=50, fbeam=0, floor_db=-20, K=25300),
    'B nominal 70x55, p=2, smooth widening, HF beaming': Hm.Horn(70, 55, p=2.0),
    'C nominal 70x55, p=1.3 (default of this study)': Hm.Horn(70, 55, p=1.3),
    'D web-page nominal 80x60, p=1.3': Hm.Horn(80, 60, p=1.3),
}
print('RMS / mean / worst error in dB at the digitised contour angles (-12, -18, -24 dB; 500 Hz-16 kHz; both planes)')
for k, h in cases.items():
    print(f'  {k}: rms {rms(h)[0]:.2f}  mean {rms(h)[1]:+.2f}  worst {rms(h)[2]:.1f}  (n={rms(h)[3]});  -12 dB contour only: rms {rms(h, levels=(-12,))[0]:.2f}')

best = None
for ah, av, p, K, n in itertools.product(np.arange(60, 91, 2), np.arange(46, 71, 2), np.arange(1.0, 2.05, 0.1), (20000, 22500, 25000, 27500, 30000), (2, 4, 8)):
    e = rms(Hm.Horn(float(ah), float(av), p=float(p), K=K, n=n))[0]
    if best is None or e < best[0]: best = (e, float(ah), float(av), float(p), K, n)
print(f'\nBest fit (grid search): -6 dB angles {best[1]:.0f} x {best[2]:.0f} deg, p {best[3]:.1f}, Keele K {best[4]}, n {best[5]}: rms {best[0]:.2f} dB')
hb = Hm.Horn(best[1], best[2], p=best[3], K=best[4], n=best[5])
print('  fit restricted to the -12 dB contour (the inner, most relevant part):')
b12 = None
for ah, av, p in itertools.product(np.arange(60, 91, 2), np.arange(46, 71, 2), np.arange(1.0, 2.05, 0.1)):
    e = rms(Hm.Horn(float(ah), float(av), p=float(p)), levels=(-12,))[0]
    if b12 is None or e < b12[0]: b12 = (e, float(ah), float(av), float(p))
print(f'  -12 dB only: many (angle, p) pairs tie because the map has no data inside -12 dB; best {b12}')
print('  p fixed, best angles (shows the trade-off between lobe shape and -6 dB angle):')
for p in (1.0, 1.3, 1.6, 2.0):
    bb_ = min(((rms(Hm.Horn(float(ah), float(av), p=p))[0], float(ah), float(av)) for ah in np.arange(56, 101, 2) for av in np.arange(40, 81, 2)))
    print(f'    p {p}: {bb_[1]:.0f} x {bb_[2]:.0f} deg, rms {bb_[0]:.2f} dB')

h = Hm.Horn(70, 55, p=1.3)
print('\nStudy default (70x55, p 1.3, K 25000, n 4, beaming above 8 kHz): contour angle predicted vs digitised (deg)')
print('     f | H -12 dig / model | H -18 | H -24 || V -12 dig / model | V -18 | V -24 | model -6 dB full angle H x V')
tab = []
for f in FREQS:
    row = [f]
    for plane, idx in (('horizontal', 0), ('vertical', 1)):
        for L in LEV:
            a = DIG[plane][str(f)][str(L)]['mean']; half = h.bw(f)[idx] / 2
            am = half * (-L / 6) ** (1 / h.p); row += [a, min(am, 180.0)]
    bw = h.bw(f); tab.append(row + [bw[0], bw[1]])
    print(f'{f:6d} | ' + ' | '.join(f'{row[i]:5.0f}/{row[i+1]:5.0f}' for i in (1, 3, 5)) + ' || ' + ' | '.join(f'{row[i]:5.0f}/{row[i+1]:5.0f}' for i in (7, 9, 11)) + f' | {bw[0]:4.0f} x {bw[1]:4.0f}')
print('\nerror by band (default form), rms dB:')
for lo, hi in ((500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 16000)):
    fs = [f for f in FREQS if lo <= f <= hi]
    print(f'  {lo}-{hi}: all contours {rms(h, freqs=fs)[0]:.2f}, -12 only {rms(h, levels=(-12,), freqs=fs)[0]:.2f}')
print('band DI (dB) of default form:', np.round(Hm.band_DI(h), 1), ' Keele frequencies H/V:', [round(v) for v in h.fk()])
json.dump(dict(freqs=FREQS, columns='f, then for H then V: digitised/model angle at -12, -18, -24 dB; model -6 dB full angle H, V', rows=tab,
               rms_default=rms(h)[0], rms_gaussian_old=rms(cases[list(cases)[0]])[0], best_fit=best), open('validate.json', 'w'), indent=1)
