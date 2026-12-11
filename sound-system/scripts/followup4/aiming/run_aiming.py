"""Runs the tilt sweep and writes results.json + a text log. uv run --with numpy python3 run_aiming.py"""
import json, numpy as np, aim_model as A
np.set_printoptions(precision=1, suppress=True, linewidth=200)
HS = 1.71; D = A.DIST
def f1(a): return [round(float(v), 1) for v in np.asarray(a).ravel()]
res = {}

print('=== 0. ME464 vertical pattern (digitised datasheet map), Gaussian-equivalent -6 dB beamwidth and level at angles')
print('   f     BW-6eq  -12dB@   att@20  att@35  att@50  att@65   | Keele 505 mm mouth, 55 nominal: BW')
for f in A.FREQS:
    a, l = A._curve('vertical', f); a12 = a[1] if len(a) > 1 else 180
    print(f'{f:6d} {min(2*a12/2**.5, 360):7.0f} {a12:7.0f}  ', ' '.join(f'{float(A.att(f, t)):6.1f}' for t in (20, 35, 50, 65)),
          f'  | {min(300, max(55, 25300/(0.505*f))):5.0f}')

def table(hs, tilts, tag, **kw):
    out = {}
    print(f'\n=== {tag}: horn centre {hs} m, ears {kw.get("ears", A.EARS)}; zone 1.5-6.0 m; broadband = A-wtd pink 500-16k, direct+floor+soffit+ceiling (energy)')
    print('tilt | spread all(1-6.5) zone  std_zone | posture diff max/mean | mean zone | per posture: mean, front-to-back, treble(8-16k re 1-2k, direct) mean [min..max], D/up, D/floor')
    for t in tilts:
        m = A.metrics(hs, t, **kw); out[t] = m
        s = f'{t:5.1f} | {m["spread_all"]:5.1f} {m["spread_zone"]:5.1f} {m["std_zone"]:5.2f} | {m["posture_diff_max"]:4.1f}/{m["posture_diff_mean"]:4.1f} | {m["mean_zone"]:6.1f} |'
        for p, q in m['post'].items():
            s += f' {p[:3]} {q["mean"]:6.1f} {q["ftb"]:4.1f} {q["treb_mean"]:5.1f}[{q["treb_min"]:5.1f}..{q["treb_max"]:5.1f}] {q["d_over_up"]:4.1f} {q["d_over_floor"]:4.1f} |'
        print(s + f' worst={m["worst_posture"]}')
    return out

FINE = [5, 0, -2.5, -5, -7.5, -10, -12.5, -15, -17.5, -20, -25, -30]
base = table(HS, FINE, '1. BASELINE (digitised, gauss lobe)')
res['baseline'] = {str(t): {k: v for k, v in m.items() if k != 'post'} | {'post': {p: {k: (f1(v) if isinstance(v, np.ndarray) else round(v, 2)) for k, v in q.items() if k not in ('bands_direct', 'bands_total')} for p, q in m['post'].items()}} for t, m in base.items()}

print('\n=== 2. Level vs distance, broadband total dB re on-axis 1 m; distances', D[[0, 2, 4, 8, 12, 16, 20, 22]])
for t in A.TILTS:
    for p in A.EARS:
        print(f'tilt {t:4d} {p:9s}', base[t]['post'][p]['L'][[0, 2, 4, 8, 12, 16, 20, 22]])
print('\n=== 3. Band levels, DIRECT only, dB re on-axis 1 m, at 1.5 / 3.0 / 4.5 / 6.0 m; bands', A.BL)
for t in A.TILTS:
    for p in A.EARS:
        d = base[t]['post'][p]['bands_direct']
        print(f'tilt {t:4d} {p:9s}', ' | '.join(str(d[:, i]) for i in (2, 8, 14, 20)))
print('\n=== 4. Off-axis angle of each listener from the horn axis (deg, negative = below axis) at tilt 0; subtract tilt')
for p, h in A.EARS.items():
    print(f'{p:9s}', np.degrees(np.arctan2(h - HS, D[[0, 2, 4, 8, 12, 16, 20, 22]])))

print('\n=== 5. Where the energy goes up: share of radiated power above horizontal / above +33 deg (soffit lip & beyond)')
res['up'] = {}
for t in A.TILTS:
    u = {b: A.up_fraction(t, b) for b in (500, 2000, 8000)}; res['up'][str(t)] = {str(b): [round(100 * v, 1) for v in u[b]] for b in u}
    print(f'tilt {t:4d}', '  '.join(f'{b}: up {100*u[b][0]:4.1f} %, >33deg {100*u[b][1]:4.1f} %' for b in u))
print('\n=== 5b. Level launched toward ceiling features, dB re on-axis (2 kHz band / 8 kHz band)')
feat = {'soffit lip (+33 deg)': 33.3, 'soffit bounce to lying ear @2 m (+48 deg)': np.degrees(np.arctan2(2*2.13-0.3-HS, 2.0)),
        'soffit bounce to seated ear @2 m': np.degrees(np.arctan2(2*2.13-0.9-HS, 2.0)),
        'slab bounce to standing ear @3 m': np.degrees(np.arctan2(2*2.84-1.6-HS, 3.0)),
        'slab bounce to standing ear @6 m': np.degrees(np.arctan2(2*2.84-1.6-HS, 6.0)),
        'cross-beam underside (4.0-4.4 m, +8 deg)': np.degrees(np.arctan2(2.28-HS, 4.0))}
for k, el in feat.items():
    print(f'{k:45s} el {el:5.1f} |', '  '.join(f'tilt {t}: {10*np.log10(float(A.band_gain(2000, el - t))):5.1f}/{10*np.log10(float(A.band_gain(8000, el - t))):5.1f}' for t in A.TILTS))
print('\n=== 5c. Reflection components at the ear, broadband dB re direct (zone mean)')
for t in A.TILTS:
    s = f'tilt {t:4d}'
    for p, h in A.EARS.items():
        E = A.field(HS, t, D, np.full(len(D), h)); z = (D >= 1.5) & (D <= 6.0); Ld = A.bb(E['direct'])
        s += f' | {p[:3]} floor {np.mean((A.bb(E["floor"]) - Ld)[z]):5.1f} soffit {np.mean((A.bb(E["soffit"] + 1e-9) - Ld)[z & (E["soffit"][0] > 0)]) if (z & (E["soffit"][0] > 0)).any() else float("nan"):5.1f} slab {np.mean((A.bb(E["ceiling"] + 1e-9) - Ld)[z & (E["ceiling"][0] > 0)]):5.1f}'
    print(s)
print('soffit bounce reaches (m from stack): ', {p: [float(D[E_ > 0].min()) if (E_ > 0).any() else None, float(D[E_ > 0].max()) if (E_ > 0).any() else None] for p, h in A.EARS.items() for E_ in [A.field(HS, 0, D, np.full(len(D), h))['soffit'][0]]})

print('\n=== 6. Floor bounce for low ears: path difference, first cancellation frequency c/(2*delta), level of bounce re direct (2 kHz, tilt -10)')
for h in (0.1, 0.2, 0.3, 0.9, 1.6):
    for d in (1.5, 3.0, 5.0):
        rd = np.hypot(d, h - HS); rf = np.hypot(d, h + HS); dl = rf - rd
        g = 10 * np.log10(float(A.band_gain(2000, np.degrees(np.arctan2(-h - HS, d)) + 10)) / float(A.band_gain(2000, np.degrees(np.arctan2(h - HS, d)) + 10)) * (rd / rf) ** 2 * A.R_FLOOR)
        print(f'ear {h:.1f} m, {d} m: delta {dl*100:5.1f} cm, first null {A.C/(2*dl):6.0f} Hz, nulls every {A.C/dl:6.0f} Hz, bounce {g:5.1f} dB re direct -> ripple +{20*np.log10(1+10**(g/20)):.1f}/{20*np.log10(abs(1-10**(g/20))+1e-9):.1f} dB')

print('\n=== 7. SENSITIVITY (one variable at a time vs baseline). Columns as table 1')
var = {}
var['flat-top lobe (55 deg at -6 dB)'] = table(HS, A.TILTS, '7a. lobe shape = flat (narrower -6 dB)', shape='flat')
var['Keele 55 deg parametric'] = table(HS, A.TILTS, '7b. Keele parametric 55 deg, 505 mm mouth (no datasheet map)', mode='keele')
var['ears 0.2/0.85/1.65'] = table(HS, A.TILTS, '7c. ear heights 0.2 / 0.85 / 1.65', ears={'lying': 0.2, 'seated': 0.85, 'standing': 1.65})
var['direct only'] = None
print('\n=== 7d. direct sound only (no floor/soffit/ceiling)')
for t in FINE:
    Ls = np.array([A.bb(A.field(HS, t, D, np.full(len(D), h))['direct']) for h in A.EARS.values()]); z = (D >= 1.5) & (D <= 6.0)
    print(f'tilt {t:5.1f}: spread all {Ls.max()-Ls.min():5.1f}  zone {Ls[:, z].max()-Ls[:, z].min():5.1f}  std zone {Ls[:, z].std():5.2f}  posture diff max {np.max(Ls[:, z].max(0)-Ls[:, z].min(0)):4.1f}  means', 10*np.log10(np.mean(10**(Ls[:, z]/10), axis=1)))
import aim_model
old = aim_model.R_SOFFIT; aim_model.R_SOFFIT = 0.2
var['soffit absorbent (R=0.2)'] = table(HS, A.TILTS, '7e. soffit underside absorbent R=0.2 (instead of 0.8)')
aim_model.R_SOFFIT = old
var['ambient only (lying+seated)'] = table(HS, FINE, '7f. AMBIENT ONLY: lying + seated', ears={'lying': 0.3, 'seated': 0.9})
var['club only (standing)'] = table(HS, FINE, '7g. CLUB ONLY: standing 1.6 (+1.75 tall)', ears={'standing': 1.6, 'tall': 1.75})
sw = table(1.29, FINE, '8. SWAPPED ORDER: horn box below the low-mid box, horn centre 1.29 m')
res['swapped'] = {str(t): {k: v for k, v in m.items() if k != 'post'} | {'post': {p: {k: round(v, 2) for k, v in q.items() if not isinstance(v, np.ndarray)} for p, q in m['post'].items()}} for t, m in sw.items()}
res['sensitivity'] = {k: {str(t): {kk: vv for kk, vv in m.items() if kk != 'post'} | {'post_mean': {p: round(q['mean'], 2) for p, q in m['post'].items()}, 'treble_mean': {p: round(q['treb_mean'], 2) for p, q in m['post'].items()}} for t, m in v.items()} for k, v in var.items() if v}

print('\n=== 9. Line of sight over a standing crowd (GEOMETRY ONLY, not an acoustic model). Heads 1.75 m tall, rows every 0.6 m.')
for hs, lab in ((2.00, 'horn top lip'), (1.71, 'horn centre, normal order'), (1.42, 'horn bottom lip'), (1.29, 'horn centre, swapped order')):
    s = f'{lab:28s} {hs:.2f} m:'
    for d in (2.0, 3.0, 4.0, 5.0, 6.0):
        z = 1.6 + (hs - 1.6) * 0.6 / d                           # ray height 0.6 m in front of a 1.6 m ear at distance d
        s += f'  {d:.0f} m: ray {z:.2f} m ({"clear" if z > 1.75 else "blocked by %.0f cm" % ((1.75 - z) * 100)})'
    print(s)

print('\n=== 10. Getting the tilt mechanically (box 0.58 H x 0.72 D; horn 505 H x 460 deep + driver ~0.15 [E])')
for t in (5, 7.5, 10, 12.5, 15, 20):
    r = np.radians(t); wedge = 0.72 * np.sin(r); top = 0.58 * np.cos(r) + 0.72 * np.sin(r) - 0.58
    inbox = 0.61 * np.sin(r) + 0.09; lip = 0.505 * np.sin(r)
    print(f'tilt {t:4.1f}: (a) wedge under whole box: rear lifts {wedge*1000:4.0f} mm, stack top goes to {2.0+top:.3f} m (limit 2.00, soffit 2.13); '
          f'(b) horn tilted inside a square box: driver end rises {0.61*np.sin(r)*1000:4.0f} mm, needs {inbox*1000:4.0f} mm above horn centre (have ~270), mouth top/bottom offset {lip*1000:4.0f} mm; aim: axis reaches ear 0.9 m at {(HS-0.9)/np.tan(r):4.1f} m, floor at {HS/np.tan(r):4.1f} m')
json.dump(res, open('results.json', 'w'), indent=0)
