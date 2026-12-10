"""How much do the base-case conclusions move with the things the model cannot know?  One change at a time.
Base = conical 0.15 m, 1:1, mouth 0.33 x 0.40 m per driver, pair, 55 L each, Fb 52 Hz."""
import json, os, numpy as np
import model as M, headroom as H
Sd = M.DRV['Sd']; BASE = dict(kind='conical', L=0.15, St=Sd, Sm=0.132, Vfc=0.0012)
FT = np.array([100., 125, 160, 200, 250, 315, 400, 500])
def run(label, horn, drv=M.DRV, QL=7.0, zdirect=None):
    d = M.solve(FT, N=2, QL=QL, drv=drv); r = M.solve(FT, N=2, QL=QL, horn=horn, drv=drv)
    hd = H.headroom(lambda f, V: M.solve(f, N=2, V=V, QL=QL, drv=drv), 'study'); hh = H.headroom(lambda f, V: M.solve(f, N=2, V=V, QL=QL, horn=horn, drv=drv), 'study')
    g = r['spl'] - d['spl']
    print(f'  {label:58s} gain ' + ' '.join(f'{x:+5.1f}' for x in g) + f' | thermal {hd["thermal_fine"]:+.2f} -> {hh["thermal_fine"]:+.2f} (d {hh["thermal_fine"]-hd["thermal_fine"]:+.2f}) | excursion {hd["x_margin"]:+.2f} -> {hh["x_margin"]:+.2f} (d {hh["x_margin"]-hd["x_margin"]:+.2f})')
    return dict(gain=[round(float(x), 2) for x in g], d_thermal=round(hh['thermal_fine'] - hd['thermal_fine'], 2), d_x=round(hh['x_margin'] - hd['x_margin'], 2))
print('  case' + ' ' * 56 + 'gain at  ' + ' '.join(f'{int(f):5d}' for f in FT) + ' Hz')
out = {}
out['base'] = run('base', BASE)
out['mouth unflanged-like (R x0.5, mass x0.72)'] = run('mouth load as at a box edge (resistance x0.5, mass x0.72)', dict(BASE, zm_scale=(0.5, 0.72)))
out['mouth R x0.7, mass x0.85'] = run('mouth load in between (resistance x0.7, mass x0.85)', dict(BASE, zm_scale=(0.7, 0.85)))
out['own mouth, no mutual coupling'] = run('each mouth alone (no help from the neighbour)', dict(BASE, own_mouth=True))
out['mouth 0.33 x 0.36 (inside the 18 mm walls, ports elsewhere)'] = run('mouth 0.33 x 0.36 m (inside the box walls)', dict(BASE, Sm=0.33 * 0.36))
out['mouth 0.33 x 0.28 (leaves a 0.10 m strip for ports)'] = run('mouth 0.33 x 0.28 m (0.10 m strip left for front ports)', dict(BASE, Sm=0.33 * 0.28))
out['mouth 0.33 x 0.28, depth 0.10'] = run('mouth 0.33 x 0.28 m, depth 0.10 m', dict(BASE, Sm=0.33 * 0.28, L=0.10))
out['front air 0.6 L'] = run('front air 0.6 L', dict(BASE, Vfc=0.0006)); out['front air 2.4 L'] = run('front air 2.4 L', dict(BASE, Vfc=0.0024))
for k, fac in (('Mms', 1.1), ('Bl', 0.9), ('Le', 2.0), ('Cms', 0.7)):
    out[f'{k} x{fac}'] = run(f'driver {k} x {fac}', BASE, drv=dict(M.DRV, **{k: M.DRV[k] * fac}))
out['no box leak'] = run('box without leak loss', BASE, QL=None)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sensitivity_results.json'), 'w'), indent=1)
