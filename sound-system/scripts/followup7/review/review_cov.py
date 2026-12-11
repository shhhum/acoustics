"""Report 48: does the 45-50 deg recommendation survive COMBINED doubts (reports 44/46 changed one assumption at a time)?
python3 review_cov.py > review_cov_out.txt      (run with PYTHONDONTWRITEBYTECODE=1; imports report 44's model read-only)
Uses scripts/followup7/coverage/hmodel.py + orient.py unchanged (the report 35 coverage model). Control first.
Grid: horn width 66 / 73 / 80 deg  x  lobe exponent 1.0 / 1.3 / 2.0  x  wall reflectance 0.05 / project (0.12-0.16) / 0.5 / 0.8
= 36 combinations, each swept 0-90 deg, all scored on the SAME floor cells (report 44's common floor).
Two mouth positions: (R) rigid rectangular stack, mouth follows the footprint (1.03 m from the walls at 45 deg);
(F) mouth fixed 0.75 m from both walls, aim only - what a five-sided base or a top turned on a flat base gives.
Nothing is measured."""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'coverage'))
import hmodel as Hm, orient as O
from dataclasses import replace

ANG = list(range(0, 91, 5)); HB = O.HORN_BANDS; T = O.TILT
MC = O.mask_common(ANG)

# ---- control: report 44 table 5.1 (73x55, whole stack, stack floor) at 0 / 45 / 50 / 90 deg
print('=== control: report 44 table 5.1 values (sd / quiet tenth / shared zone) ===')
REC = {0: (3.31, -6.2, 4.9), 45: (2.35, -3.3, 17.3), 50: (2.30, -3.1, 15.6), 90: (4.14, -7.0, 12.5)}
h73 = Hm.Horn(73.0, 55.0); ok = True
for a, r in REC.items():
    m, _ = O.evaluate(h73, tuple(O.stack(a)['mouth']), O.HS_HORN, a, T, HB, O.mask_stack(a))
    good = abs(m['sd'] - r[0]) < 0.006 and abs(m['p10_rel'] - r[1]) < 0.06 and abs(m['shared_area_m2'] - r[2]) < 0.06; ok &= good
    print(f'  {a:2d} deg: recorded {r[0]:.2f} / {r[1]:.1f} / {r[2]:.1f}   reproduced {m["sd"]:.3f} / {m["p10_rel"]:.2f} / {m["shared_area_m2"]:.2f}   {"OK" if good else "MISMATCH"}')
assert ok, 'control failed - stop'

WALLS = {'0.05 (very dead)': np.full(5, 0.05), 'project 0.12-0.16': Hm.RW_ABS, '0.5': np.full(5, 0.5), '0.8 (live)': np.full(5, 0.8)}
OUT = {'angles': ANG, 'cases': []}
PF = (0.75, 0.75)
for geo in ('R', 'F'):
    for ah in (66.0, 73.0, 80.0):
        for p in (1.0, 1.3, 2.0):
            for wn, rw in WALLS.items():
                h = replace(Hm.Horn(ah, 55.0), p=p)
                rows = [O.evaluate(h, tuple(O.stack(a)['mouth']) if geo == 'R' else PF, O.HS_HORN, a, T, HB, MC, rw=rw)[0] for a in ANG]
                OUT['cases'].append(dict(geo=geo, width=ah, p=p, walls=wn, sd=[r['sd'] for r in rows], p10=[r['p10_rel'] for r in rows], shared=[r['shared_area_m2'] for r in rows]))

def summary(cases, title):
    sd = np.array([c['sd'] for c in cases]); sh = np.array([c['shared'] for c in cases]); p10 = np.array([c['p10'] for c in cases])
    rsd = sd - sd.min(axis=1, keepdims=True); rsh = sh.max(axis=1, keepdims=True) - sh; rp = p10.max(axis=1, keepdims=True) - p10
    print(f'\n=== {title}: {len(cases)} combinations ===')
    print(' yaw | spread worse than that combination\'s best: median / worst (dB) | combos within 0.3 dB | quiet tenth worse: worst (dB) | shared zone lost vs best: median / worst (m2) | combos within 3 m2 | combos passing BOTH')
    res = []
    for i, a in enumerate(ANG):
        both = int(np.sum((rsd[:, i] <= 0.3) & (rsh[:, i] <= 3.0)))
        res.append(dict(yaw=a, sd_regret_med=float(np.median(rsd[:, i])), sd_regret_max=float(rsd[:, i].max()), n_sd_ok=int(np.sum(rsd[:, i] <= 0.3)), p10_regret_max=float(rp[:, i].max()),
                        shared_loss_med=float(np.median(rsh[:, i])), shared_loss_max=float(rsh[:, i].max()), n_shared_ok=int(np.sum(rsh[:, i] <= 3.0)), n_both=both))
        print(f' {a:3d} | {np.median(rsd[:, i]):.2f} / {rsd[:, i].max():.2f} | {np.sum(rsd[:, i] <= 0.3):2d}/{len(cases)} | {rp[:, i].max():.2f} | {np.median(rsh[:, i]):.1f} / {rsh[:, i].max():.1f} | {np.sum(rsh[:, i] <= 3.0):2d}/{len(cases)} | {both:2d}/{len(cases)}')
    best = [ANG[int(np.argmin(r))] for r in sd]
    print('  best-evenness angle over the combinations: ' + ', '.join(f'{a} deg x{best.count(a)}' for a in sorted(set(best))))
    bs = [ANG[int(np.argmax(r))] for r in sh]
    print('  best-shared-zone angle over the combinations: ' + ', '.join(f'{a} deg x{bs.count(a)}' for a in sorted(set(bs))))
    return res

R = [c for c in OUT['cases'] if c['geo'] == 'R']; F = [c for c in OUT['cases'] if c['geo'] == 'F']
OUT['summary_R'] = summary(R, 'RIGID RECTANGULAR STACK (mouth follows the footprint), all 36')
OUT['summary_R_no_p1'] = summary([c for c in R if c['p'] != 1.0], 'RIGID RECTANGULAR STACK, without the slow-roll-off lobe (p = 1.0)')
OUT['summary_F'] = summary(F, 'MOUTH FIXED 0.75 m FROM BOTH WALLS (five-sided base or turned top), all 36')

print('\n=== the two cases the brief asks about, rigid stack: spread (dB) by yaw 30..65 ===')
idx = [ANG.index(a) for a in range(30, 66, 5)]
print('  case                                        | ' + ' | '.join(f'{a:5d}' for a in range(30, 66, 5)) + ' | best | 45 off best | 50 off best')
for c in R:
    if c['p'] == 1.3 and (c['width'] in (66.0, 80.0)):
        s = np.array(c['sd'])
        print(f'  width {c["width"]:.0f}, exponent 1.3, walls {c["walls"]:18s} | ' + ' | '.join(f'{s[i]:.2f}' for i in idx) + f' | {ANG[int(s.argmin())]:3d} | {s[ANG.index(45)] - s.min():.2f} | {s[ANG.index(50)] - s.min():.2f}')
print('\n=== worst corner of the grid for 45 deg: 66 deg horn, exponent 2.0 ===')
for c in R:
    if c['p'] == 2.0 and c['width'] == 66.0:
        s = np.array(c['sd']); sh = np.array(c['shared'])
        print(f'  walls {c["walls"]:18s} spread | ' + ' | '.join(f'{s[i]:.2f}' for i in idx) + f' | best {ANG[int(s.argmin())]} | 45 off best {s[ANG.index(45)] - s.min():.2f} | shared zone at 45 / 50 / 55: {sh[ANG.index(45)]:.1f} / {sh[ANG.index(50)]:.1f} / {sh[ANG.index(55)]:.1f} m2')

print('\n=== what the mouth position is worth against what the angle is worth (same cells) ===')
for ah, p, wn in ((73.0, 1.3, 'project 0.12-0.16'), (66.0, 1.3, 'project 0.12-0.16'), (66.0, 2.0, 'project 0.12-0.16'), (73.0, 1.3, '0.5'), (80.0, 1.0, 'project 0.12-0.16')):
    r = next(c for c in R if c['width'] == ah and c['p'] == p and c['walls'] == wn); f = next(c for c in F if c['width'] == ah and c['p'] == p and c['walls'] == wn)
    i45, i50 = ANG.index(45), ANG.index(50)
    print(f'  width {ah:.0f}, exponent {p}, walls {wn:18s}: rigid stack 45 / 50 deg: {r["sd"][i45]:.2f} / {r["sd"][i50]:.2f} dB;  mouth at 0.75 m, 45 / 50 deg: {f["sd"][i45]:.2f} / {f["sd"][i50]:.2f} dB;  position gain at 45: {r["sd"][i45] - f["sd"][i45]:+.2f} dB; angle 45->50 on the rigid stack: {r["sd"][i45] - r["sd"][i50]:+.2f} dB')
json.dump(OUT, open(os.path.join(HERE, 'review_cov.json'), 'w'), indent=1)
