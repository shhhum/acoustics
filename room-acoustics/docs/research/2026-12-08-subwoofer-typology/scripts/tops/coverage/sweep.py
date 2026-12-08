"""Part 2 sweep: pattern x source height x tilt x layout. Incoherent band energies, LA statistics."""
import json, itertools, numpy as np, model as m

TARGET_PEAK = 118.0   # dBA peak at every listener (103 dBA Leq + 15 dB crest)
rows = []
recs = {z: m.grid(z) for z in m.EARS}
for pat, hs, tilt, lay in itertools.product(m.PATTERNS, [1.4, 1.6, 1.8], [0, -5, -10, -15], ['2pt', '4pt']):
    src = m.layout(lay, hs, pat, tilt)
    Ls = {}; L4k = {}
    for z in m.EARS:
        E = m.band_energy(src, recs[z]); Ls[z] = m.bbA(E); L4k[z] = m.db(E[5])
    pooled = np.concatenate([Ls[z][m.LA] for z in m.EARS])
    pooled4 = np.concatenate([L4k[z][m.LA] for z in m.EARS])
    stand_seat = np.concatenate([Ls[z][m.LA] for z in (0.9, 1.6)])
    d_lie = (L4k[1.6] - L4k[0.3])[m.LA]
    rows.append(dict(pattern=pat, hs=hs, tilt=tilt, layout=lay,
                     std_bbA_all=float(np.std(pooled)), range_bbA_all=float(np.ptp(pooled)),
                     p95_p5_bbA_all=float(np.percentile(pooled, 95) - np.percentile(pooled, 5)),
                     std_4k_all=float(np.std(pooled4)), p95_p5_4k_all=float(np.percentile(pooled4, 95) - np.percentile(pooled4, 5)),
                     std_bbA_16=float(np.std(Ls[1.6][m.LA])), std_bbA_09=float(np.std(Ls[0.9][m.LA])), std_bbA_03=float(np.std(Ls[0.3][m.LA])),
                     mean_4k_stand_minus_lie=float(np.mean(d_lie)), max_4k_stand_minus_lie=float(np.max(d_lie)),
                     req_spl1m_stand_seat=float(TARGET_PEAK - stand_seat.min()),
                     req_spl1m_all_incl_lying=float(TARGET_PEAK - pooled.min()),
                     req_spl1m_p5_all=float(TARGET_PEAK - np.percentile(pooled, 5))))
json.dump(rows, open('sweep.json', 'w'), indent=1)
import collections
print('pattern hs tilt layout | std_all range_all p95-5  | std4k p95-5_4k | 4k stand-lie mean/max | reqSPL stand/seat, all, p5')
for r in sorted(rows, key=lambda r: r['std_bbA_all'])[:25]:
    print(f"{r['pattern']:8s} {r['hs']} {r['tilt']:4d} {r['layout']} | {r['std_bbA_all']:.2f} {r['range_bbA_all']:.1f} {r['p95_p5_bbA_all']:.1f} | {r['std_4k_all']:.2f} {r['p95_p5_4k_all']:.1f} | {r['mean_4k_stand_minus_lie']:.1f}/{r['max_4k_stand_minus_lie']:.1f} | {r['req_spl1m_stand_seat']:.1f} {r['req_spl1m_all_incl_lying']:.1f} {r['req_spl1m_p5_all']:.1f}")
print()
# best per pattern & layout
for lay in ['2pt', '4pt']:
    for pat in m.PATTERNS:
        best = min([r for r in rows if r['layout'] == lay and r['pattern'] == pat], key=lambda r: r['std_bbA_all'] + 0.5 * r['std_4k_all'])
        print(f"BEST {lay} {pat:8s} hs={best['hs']} tilt={best['tilt']:4d} std_all={best['std_bbA_all']:.2f} p95-5={best['p95_p5_bbA_all']:.1f} std4k={best['std_4k_all']:.2f} p95-5_4k={best['p95_p5_4k_all']:.1f} stand-lie4k={best['mean_4k_stand_minus_lie']:.1f} req={best['req_spl1m_stand_seat']:.1f}/{best['req_spl1m_all_incl_lying']:.1f}")
