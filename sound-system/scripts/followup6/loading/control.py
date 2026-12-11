"""CONTROL: reproduce the recorded direct-radiator numbers before any horn result.
Recorded = 00 Simulator run cmxeifh39000nkt06tyhqts2y (scripts/tops/lowmid/run1_lowmid_curves.json), enclosure
LM8 '2x12NW100 vented 110L Fb52', half space, 1 m, 2.83 V, pair in parallel; and report 19 / 23 derived numbers."""
import json, os, numpy as np
import model as M
HERE = os.path.dirname(os.path.abspath(__file__))
rec = json.load(open(os.path.join(HERE, '..', '..', 'tops', 'lowmid', 'run1_lowmid_curves.json')))
out = {}
for tag, N, Vb, Fb in (('LM8 2x12NW100 vented 110L Fb52', 2, 0.055, 52.0), ('LM2 1x12NW100 vented 60L Fb55', 1, 0.060, 55.0)):
    r = [x for x in rec['results'] if x['enclosureName'] == tag][0]['result']['frequencyResponse']
    fr = np.array([p['frequency'] for p in r]); spl = np.array([p['spl'] for p in r]); xr = np.array([p['excursion'] for p in r])
    zr = np.array([p['electricalImpedanceMag'] for p in r])
    best = None
    V1W = float(np.sqrt(1.0 * M.DRV['Re']))      # 1 W into Re = 2.258 V: what the simulator's 'input power' setting means (its docs: V = sqrt(P x R_dc))
    for name, kw in (('2.83 V, lossless box, baffled-piston front load', {}),
                     ('2.258 V (=1 W into Re 5.1), lossless box, baffled-piston front load', dict(V=V1W)),
                     ('2.258 V, lossless box, front mass only', dict(V=V1W, front_mass_only=True)),
                     ('2.258 V, QL=7 leak, baffled-piston front load', dict(V=V1W, QL=7.0)),
                     ('2.258 V, QL=7 leak + Qp=30 port loss', dict(V=V1W, QL=7.0, Qp=30.0))):
        m = M.solve(fr, Vb=Vb, Fb=Fb, N=N, **kw)
        sel = (fr >= 80) & (fr <= 800); band = (fr >= 100) & (fr <= 500)
        dS = m['spl'] - spl; dX = 20 * np.log10(m['x_pk'] / xr); dZ = 20 * np.log10(np.abs(m['Zin']) / zr)
        print(f'{tag} | {name}')
        print(f'   SPL  mine-recorded, 80-800 Hz: mean {dS[sel].mean():+.2f} dB, max |d| {np.abs(dS[sel]).max():.2f} dB;  30-80 Hz max |d| {np.abs(dS[fr<80]).max():.2f} dB')
        print(f'   excursion mine/recorded, 80-800 Hz: mean {dX[sel].mean():+.2f} dB, max |d| {np.abs(dX[sel]).max():.2f} dB')
        print(f'   |Z| per driver mine/recorded, 80-800 Hz: max |d| {np.abs(dZ[sel]).max():.2f} dB')
        print(f'   mean SPL 100-500 Hz: mine {m["spl"][band].mean():.2f}  recorded {spl[band].mean():.2f}')
        if name.startswith('2.258 V (=1 W'):
            best = m
            out[tag] = dict(mean_100_500_mine=round(float(m['spl'][band].mean()), 2), mean_100_500_recorded=round(float(spl[band].mean()), 2),
                            max_abs_spl_diff_80_800=round(float(np.abs(dS[sel]).max()), 2), max_abs_x_diff_dB_80_800=round(float(np.abs(dX[sel]).max()), 2))
    print('   point table for: 2.258 V, lossless box')
    print('   f Hz : SPL mine / recorded | x_pk mm mine / recorded | |Z| mine / recorded')
    for ft in (50, 60, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800):
        i = int(np.argmin(np.abs(fr - ft)))
        print(f'   {fr[i]:6.1f}: {best["spl"][i]:6.2f} / {spl[i]:6.2f} | {best["x_pk"][i]*1e3:.4f} / {xr[i]*1e3:.4f} | {abs(best["Zin"][i]):6.2f} / {zr[i]:6.2f}')
json.dump(out, open(os.path.join(HERE, 'control_results.json'), 'w'), indent=1)
