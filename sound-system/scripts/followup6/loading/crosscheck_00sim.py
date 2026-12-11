"""Independent cross-check against 00 Simulator (connector run cmxhdskcs000ljp06yimhj3mu, draft workspace
cmxhdrwfh003jlj069s18s4yl rev 4, engine 1.9.0/horn-6, half space, 1 m, 'input power' 2 W for the pair).
FINDING: at the same "2 W" setting the simulator's direct-radiator results correspond to V = sqrt(P x R_dc) = 2.258 V
per driver, but its horn results correspond to 2.83 V (= sqrt(P x Znom)): cone excursion at 1 kHz, where no horn can
matter, is 2.3 dB higher in its horn runs; and its own thermal fields imply 1.33 W real (direct) vs 2.12 W real (horn).
Its horn SPL is also a hemisphere-average (sound-power) level, not an on-axis level.  Both are allowed for below."""
import json, os, numpy as np
import model as M
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'sim00_run_cmxhdskcs000ljp06yimhj3mu.json')))
V = float(np.sqrt(M.DRV['Re'])); Sd = M.DRV['Sd']
cases = {'CTRL pair direct 110L Fb52': None,
         'HORN pair conical 0.15m mouth 0.264': dict(kind='conical', L=0.15, St=Sd, Sm=0.132, Vfc=0.0012),
         'HORN pair conical 0.30m mouth 0.84 (does not fit)': dict(kind='conical', L=0.30, St=Sd, Sm=0.42, Vfc=0.0012)}
res = {}; ref = {}
for r in d['results']:
    nm = r['enclosureName']; fr = r['result']['frequencyResponse']
    f = np.array([p['frequency'] for p in fr]); key = 'splPhysical' if 'splPhysical' in fr[0] else 'spl'
    spl = np.array([p[key] for p in fr]); x = np.array([p['excursion'] for p in fr])
    Vuse = V if cases[nm] is None else 2.83      # see header: the two simulator engines use different drive voltages
    m = M.solve(f, N=2, V=Vuse, QL=7.0, horn=cases[nm]); ref[nm] = (f, spl, x, m)
    if cases[nm] is not None: m['spl_onaxis'] = m['spl']; m['spl'] = m['spl_pow']   # the simulator's horn SPL is a power average
    sel = (f >= 80) & (f <= 800)
    dS = m['spl'] - spl; dX = 20 * np.log10(m['x_pk'] / x)
    print(f'   my model run at {Vuse:.3f} V' + ('' if cases[nm] is None else '; compared quantity = my POWER-AVERAGE level (on-axis minus DI)'))
    print(f'\n{nm}  (simulator curve used: {key})')
    print(f'   SPL mine - simulator, 80-800 Hz: mean {dS[sel].mean():+.2f} dB, max |d| {np.abs(dS[sel]).max():.2f} dB; excursion: mean {dX[sel].mean():+.2f} dB, max |d| {np.abs(dX[sel]).max():.2f} dB')
    print('   f Hz : SPL mine / sim | x_pk mm mine / sim')
    for ft in (80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000):
        i = int(np.argmin(np.abs(f - ft))); print(f'   {f[i]:6.1f}: {m["spl"][i]:6.2f} / {spl[i]:6.2f} | {m["x_pk"][i]*1e3:.4f} / {x[i]*1e3:.4f}')
    res[nm] = dict(mean_diff_dB=round(float(dS[sel].mean()), 2), max_abs_diff_dB=round(float(np.abs(dS[sel]).max()), 2),
                   exc_max_abs_diff_dB=round(float(np.abs(dX[sel]).max()), 2))
print('\nHORN GAIN over the direct radiator at equal voltage, mine vs simulator')
f, s0, x0, m0 = ref['CTRL pair direct 110L Fb52']
for nm in list(cases)[1:]:
    f, s, x, m = ref[nm]; print('  ' + nm)
    for ft in (80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800):
        i = int(np.argmin(np.abs(f - ft)))
        print(f'   {f[i]:6.1f}: power gain mine {m["spl"][i]-(m0["spl"][i]-m0["DI"][i])-1.96:+5.2f} | sim horn - sim direct, minus the 1.96 dB voltage offset and plus the direct pair DI {s[i]-s0[i]-1.96+m0["DI"][i]:+5.2f} | on-axis gain mine {m["spl_onaxis"][i]-m0["spl"][i]-1.96:+5.2f} dB')
json.dump(res, open(os.path.join(HERE, 'crosscheck_results.json'), 'w'), indent=1)
