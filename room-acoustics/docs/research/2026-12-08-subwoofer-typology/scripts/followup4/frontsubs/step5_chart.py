# Step 5: assemble chart_data.json from the step 1-4 outputs (+ a depth profile showing WHERE the weak positions are).
import numpy as np, json, os
from fs import *
o = lambda n: json.load(open(os.path.join(HERE, 'out', n)))
S1 = o('step1_layouts.json'); S2 = o('step2_dsp.json'); S3 = o('step3_robust.json'); S4 = o('step4_crossover.json')
LAY = LAYOUTS(); Rm = room('new', 'P')
FREQ = [int(f) for f in FT]
TOPS = {'REF-A': 'on the corner subs', 'REF-B': 'on the corner subs', 'REF-C': 'on the front corner subs (rear pair stands alone in the rear corners)',
        'A1': 'on the corner (outer) subs, as now', 'A2': 'on separate 1.0 m stands inboard of the sub stacks (2-high stack is 1.95 m, no room above)',
        'B1': 'on the outer subs (0.78 m from the side walls)', 'B2': 'on the corner subs', 'C1': 'on the plinth ends with a 0.26 m riser, or in the corners on 1.0 m stands',
        'C2': 'on the outer plinth boxes with a 0.26 m riser', 'D1': 'on the corner subs', 'D2': 'on 1.0 m stands flanking the block or in the corners',
        'G1': 'on the wall-side corner subs'}
EXTRA = {'A2': 0.7, 'D2': 0.7}   # [E] two top stands ~0.6 x 0.6 m each
def lohi(a, b): return [dict(lo=round(min(x, y), 1), hi=round(max(x, y), 1)) for x, y in zip(a, b)]
def entry(name, key, r, pos, foot, note='', dsp=None):
    k = key.split()[0]
    xo = S4.get(key, [{}])[0]
    return dict(name=name, id=k + ('' if dsp is None else '+dsp'), all_front=all(p[1] < 2.0 for p in pos),
                sub_positions_xy_m=[[round(p[0], 2), round(p[1], 2)] for p in pos], sub_heights_m=[round(p[2], 2) for p in pos],
                footprint_m2=foot, extra_top_stand_footprint_m2_E=EXTRA.get(k, 0.0), tops_stand=TOPS.get(k, ''),
                freqs_hz=FREQ, deficit_db=lohi(r['dec8'], r['dec16']), std_db=lohi(r['sd8'], r['sd16']),
                decay_s=round(r['decay_s'], 2), flat_max_db=round(r['flatmax'], 1), headroom_db=round(r['headroom'], 1),
                leak_db_re_positions={'28': round(r['leak_28_40_50'][0], 1), '40': round(r['leak_28_40_50'][1], 1), '50': round(r['leak_28_40_50'][2], 1)},
                worst_tenth_level_at_flat_max_db={str(q): round(v, 1) for q, v in r['p10'].items()},
                crossover_110hz=dict(tops=xo.get('tops'), sum_err_worst_tenth_db=round(xo['sum_err_worst_tenth_db'], 1), positions_worse_than_3db_pct=round(100 * xo['frac_worse_than_3dB']),
                                     residual_spread_ms=round(xo['spread_ms'], 1)) if xo else None,
                dsp=dsp, note=note, labels='all [S] simulated (modal model, exact geometry, nothing measured); footprint [D] box drawing; top-stand footprint [E]')
OUT = []
for key, r in S1.items():
    OUT.append(entry(key, key, r, r['positions'], r['footprint_m2'], note='all boxes in phase, equal level' if not key.startswith('REF-C') else 'rear pair inverted, -2.5 dB, 17.5 ms late'))
A1 = 'A1 two per front corner, side by side (upright)'; D1 = 'D1 two corners + two at the front-wall centre'; RC = 'REF-C front corners + rear inverted delayed pair (current recommendation)'
for key, nm in ((A1, 'A1 + best per-box DSP (asymmetric, front only)'), (D1, 'D1 + best per-box DSP (asymmetric, front only)'), (RC, 'Four corners + best per-box DSP (asymmetric) - lead for follow-up, not reviewed')):
    f = S2[key]['free']; pos = [(q['x'], q['y'], q['z']) for q in f['params']]
    OUT.append(entry(nm, key, f['metrics'], pos, S1[key]['footprint_m2'], note='per-box gain/delay/polarity from step2_dsp.py (ii); fragile, see report',
                     dsp=[dict(x=round(q['x'], 2), y=round(q['y'], 2), gain_db=round(q['gain_db'], 1), delay_ms=round(q['delay_ms'], 1), polarity='inverted' if q['pol'] < 0 else 'normal') for q in f['params']]))
# depth profile: level re position average vs distance from the front wall (mean over the width, 3 heights pooled)
prof = {}; ys = np.linspace(1.5, Ly - 0.8, 8); xs = np.linspace(1.0, Lx - 1.0, 8); Fp = np.array([28., 35, 40, 45, 50])
for key in (A1, RC):
    s = LAY[key]['src']; rows = []
    S = np.array([(x, y, z) for y in ys for x in xs for z in ZH]); L = 20 * np.log10(np.abs(Rm.H(Fp, s, S)))
    avg = 10 * np.log10(np.mean(10 ** (L / 10), 1))
    for i, y in enumerate(ys):
        sl = L[:, i * 24:(i + 1) * 24]; rows.append([round(float(v), 1) for v in 10 * np.log10(np.mean(10 ** (sl / 10), 1)) - avg])
    prof[key.split()[0]] = dict(distance_from_front_wall_m=[round(float(y), 2) for y in ys], freqs_hz=[int(f) for f in Fp], level_re_average_db_rows=rows)
    print(key.split()[0], 'depth profile (rows = distance from front wall; cols = 28/35/40/45/50 Hz):')
    for y, r in zip(ys, rows): print(f"   y {y:.2f} m: " + ' / '.join(f"{v:+5.1f}" for v in r))
bound = {k.split()[0]: v['ideal_bound'] for k, v in S2.items()}
json.dump(dict(generated='2026-12-09', model='scripts/venue-exact modal model (copy in control/), exact geometry 6.24 x 5.81 x 2.84 m, two side openings centred 3.39 m from the front wall',
               coordinates='x from the left side wall, y from the front wall, metres (acoustic centre of each box, 0.78 m out from the wall it stands against)',
               metric='deficit = position-average level minus the 10th-percentile position, pooled over ear heights 0.3/0.9/1.6 m; lo/hi = 8x8 and 16x16 position grids. headroom = flat-max (EQ to +-3 dB 28-80 Hz, 90 V or 15 mm limit, -0.9 dB simulator correction) minus 119 dB. leak = level at the two side openings re position average.',
               target_db=119, layouts=OUT, depth_profile=prof, ideal_dsp_bound_deficit_db=dict(freqs_hz=FREQ, by_layout=bound),
               robustness_wall_impedance=S3), open(os.path.join(HERE, 'chart_data.json'), 'w'), indent=1)
print('layouts written:', len(OUT))
