"""Report 44: coverage vs yaw of the whole corner stack. python3 run_all.py > run_all_out.txt
Writes results.json (everything) and chart_data.json (angle vs each metric). Run control7.py first.
Ladder (one variable at a time):
  A  aim only: horn rotated 0..90 deg at the study's fixed point (0.76, 0.76 m), study floor
  L  at 45 deg: move the mouth from the study point to where the 1.41 x 0.717 m base puts it; then change the floor mask
  B  whole stack: mouth follows the footprint pushed into the corner at each angle
  C  B for horn widths 66 / 73 / 80 deg and per posture (lying 0.3, seated 0.9, standing 1.6 m)
  D  B for the low-mid cone pair at 200 and 400 Hz
All levels dB re on-axis 1 m free field of one top; tilt -10 deg (design) unless stated."""
import json, sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hmodel as Hm, orient as O
from dataclasses import replace

ANG = list(range(0, 91, 5)); HB = O.HORN_BANDS; T = O.TILT
R = {'angles': ANG}
MCOMMON = O.mask_common(ANG)


def horn(ah, **kw): return replace(Hm.Horn(ah, 55.0), **kw)


def full(direc, pos, hs, toe, tilt, bands, mask, cov=None, rw=None):
    m, _ = O.evaluate(direc, pos, hs, toe, tilt, bands, mask, rw=rw)
    op, opL, opR = O.opening(direc, pos, hs, toe, tilt, bands)
    m['opening'] = op; m['opening_rel'] = op - m['mean']; m['opening_near_top'] = opL; m['opening_far_top'] = opR
    fs = O.first_surface(direc, pos, hs, toe, tilt, bands, cov=cov)
    m.update({'pw_' + k: v for k, v in fs.items()}); m['pw_near_plus_front'] = fs['side_near'] + fs['front']
    return m


def rng(vals, best_is, tol):
    """angles whose value is within tol of the best"""
    v = np.array(vals, float); b = v.min() if best_is == 'min' else v.max()
    ok = [a for a, x in zip(ANG, v) if abs(x - b) <= tol + 1e-12]
    return ANG[int(np.argmin(v) if best_is == 'min' else np.argmax(v))], float(b), ok


def span(ok):
    """compact text for a list of angles (shows gaps)"""
    if not ok: return '-'
    runs = []; s = p = ok[0]
    for a in ok[1:]:
        if a - p > 5: runs.append((s, p)); s = a
        p = a
    runs.append((s, p)); return ', '.join(f'{a}' if a == b else f'{a}-{b}' for a, b in runs)


def table(title, rows, cols):
    print('\n' + title); print('  yaw |' + ''.join(f'{c[1]:>{c[3]}s}' for c in cols))
    for a, r in zip(ANG, rows):
        print(f'  {a:3d} |' + ''.join(f'{c[2].format(c[0](r)):>{c[3]}s}' for c in cols))


def summarise(tag, rows, spec):
    print(f'\n  best angle and flat range - {tag}'); out = {}
    for key, name, best_is, tols in spec:
        vals = [r[key] for r in rows]; line = f'   {name:44s}'
        o = {}
        for tol in tols:
            b, bv, ok = rng(vals, best_is, tol); o[str(tol)] = ok
            line += f' | within {tol:g}: {span(ok)}'
        print(f'{line} | best {b} deg ({bv:.2f}); worst {min(vals) if best_is == "max" else max(vals):.2f}; at 45: {vals[ANG.index(45)]:.2f}')
        out[key] = dict(best=b, best_value=bv, within=o)
    return out


COLS = [(lambda r: r['sd'], 'sd dB', '{:.2f}', 8), (lambda r: r['p10_rel'], 'p10-mean', '{:.2f}', 10), (lambda r: r['p10_90'], 'p10-90', '{:.2f}', 8),
        (lambda r: r['mean'], 'mean', '{:.2f}', 8), (lambda r: r['shared_frac'], 'shared', '{:.2f}', 8), (lambda r: r['shared_area_m2'], 'shr m2', '{:.1f}', 8),
        (lambda r: 100 * r['pw_side_near'], 'nearW%', '{:.1f}', 8), (lambda r: 100 * r['pw_front'], 'front%', '{:.1f}', 8),
        (lambda r: 100 * r.get('pw_beam_side_near', 0), 'bmNear%', '{:.1f}', 9), (lambda r: 100 * r.get('pw_beam_front', 0), 'bmFrnt%', '{:.1f}', 9),
        (lambda r: 100 * r['pw_openings'], 'open%', '{:.1f}', 7), (lambda r: r['opening_rel'], 'openLv', '{:.2f}', 8),
        (lambda r: r['D_over_wallceil'], 'D/refl', '{:.2f}', 8), (lambda r: r['floor_area_m2'], 'floor m2', '{:.1f}', 9)]
SPEC = [('sd', 'evenness sd (lower better)', 'min', (0.1, 0.3, 0.5)), ('p10_rel', 'quiet tenth re mean (higher better)', 'max', (0.5, 2.0)),
        ('shared_area_m2', 'shared zone area m2 (higher better)', 'max', (1.0, 3.0)), ('pw_near_plus_front', 'power to near side + front wall (lower)', 'min', (0.01, 0.03)),
        ('opening_rel', 'opening level re floor mean (lower better)', 'min', (0.5, 2.0)), ('D_over_wallceil', 'direct / (wall+ceiling) (higher better)', 'max', (0.5, 2.0)),
        ('mean', 'mean floor level re on-axis (higher better)', 'max', (0.5, 2.0))]

# ---------------------------------------------------------------- geometry
print('=== GEOMETRY: 1.41 x 0.717 m base pushed into the left-front corner, 20 mm gap. Mouth = centre of the front face.')
print('  yaw | mouth x (from side wall) | mouth y (from front wall) | from corner | void behind m2 | floor taken m2 | reach along front wall | reach down the room')
G = []
for a in ANG:
    s = O.stack(a); G.append(dict(yaw=a, mouth_x=float(s['mouth'][0]), mouth_y=float(s['mouth'][1]), void_m2=s['void'], taken_m2=s['taken'], reach_x=s['reach_x'], reach_y=s['reach_y']))
    print(f'  {a:3d} | {s["mouth"][0]:6.3f} | {s["mouth"][1]:6.3f} | {np.hypot(*s["mouth"]):5.3f} | {s["void"]:5.3f} | {s["taken"]:5.3f} | {s["reach_x"]:5.3f} | {s["reach_y"]:5.3f}')
R['geometry'] = G

# ---------------------------------------------------------------- A aim only
P0 = (O.ROOM.inset, O.ROOM.inset); h73 = horn(73)
A = [full(h73, P0, O.HS_HORN, a, T, HB, O.mask_study(P0), cov=(73, 55)) for a in ANG]
table('=== A. AIM ONLY: horn 73x55 rotated at the fixed study point (0.76, 0.76 m), tilt -10, study floor (>= 1 m from the mouth)', A, COLS)
R['A_aim_only'] = A; R['A_summary'] = summarise('A aim only', A, SPEC)
A70 = [full(horn(70), P0, O.HS_HORN, a, T, HB, O.mask_study(P0), cov=(70, 55)) for a in ANG]
print('\n  A with the 70x55 horn (ties to control 3; tilt -10 here, control used best tilt): sd ' + ' '.join(f'{r["sd"]:.2f}' for r in A70)); R['A_aim_only_70'] = A70

# ---------------------------------------------------------------- ladder at 45
s45 = O.stack(45); P45 = tuple(s45['mouth'])
L = {'1 study point (0.76,0.76), study floor': full(h73, P0, O.HS_HORN, 45, T, HB, O.mask_study(P0), cov=(73, 55)),
     '2 mouth moved to (1.03,1.03), study floor rule (>= 1 m from mouth)': full(h73, P45, O.HS_HORN, 45, T, HB, O.mask_study(P45), cov=(73, 55)),
     '3 as 2, floor also excludes cabinet + void (stack floor)': full(h73, P45, O.HS_HORN, 45, T, HB, O.mask_stack(45), cov=(73, 55)),
     '4 as 2, common floor (same cells at every angle)': full(h73, P45, O.HS_HORN, 45, T, HB, MCOMMON, cov=(73, 55)),
     '5 study point, common floor': full(h73, P0, O.HS_HORN, 45, T, HB, MCOMMON, cov=(73, 55))}
print('\n=== L. LADDER at 45 deg, horn 73x55, tilt -10: one change per row')
for k, m in L.items():
    print(f'   {k:68s} sd {m["sd"]:.2f}  p10-mean {m["p10_rel"]:.2f}  mean {m["mean"]:.2f}  shared {m["shared_frac"]:.2f} ({m["shared_area_m2"]:.1f} m2)  floor {m["floor_area_m2"]:.1f} m2  openLv {m["opening_rel"]:.2f}  D/refl {m["D_over_wallceil"]:.2f}')
R['ladder45'] = L

# ---------------------------------------------------------------- B whole stack
def sweepB(direc, hs, tilt, bands, maskf, cov=None, rw=None):
    return [full(direc, tuple(O.stack(a)['mouth']), hs, a, tilt, bands, maskf(a), cov=cov, rw=rw) for a in ANG]

B = sweepB(h73, O.HS_HORN, T, HB, O.mask_stack, cov=(73, 55))
table('=== B. WHOLE STACK: horn 73x55, mouth follows the footprint, tilt -10, stack floor (cabinet + void removed, >= 1 m from the mouth)', B, COLS)
R['B_stack'] = B; R['B_summary'] = summarise('B whole stack, stack floor', B, SPEC)
Bc = sweepB(h73, O.HS_HORN, T, HB, lambda a: MCOMMON, cov=(73, 55))
table(f'=== B2. as B on the COMMON floor (identical cells at every angle, {MCOMMON.sum() * O.CELL:.1f} m2)', Bc, COLS[:6] + COLS[11:])
R['B_common'] = Bc; R['B_common_summary'] = summarise('B whole stack, common floor', Bc, SPEC)
Bz = sweepB(h73, O.HS_HORN, T, HB, lambda a: O.CENTRAL & O.mask_stack(a), cov=(73, 55))
table('=== B3. as B on the CENTRAL zone (>= 1.5 m from the front wall, 0.8 m rear, 0.5 m sides)', Bz, COLS[:6] + COLS[11:])
R['B_central'] = Bz; R['B_central_summary'] = summarise('B whole stack, central zone', Bz, SPEC)
# A on the common floor: isolates "position moves" (B2 minus A2) on identical cells
Ac = [full(h73, P0, O.HS_HORN, a, T, HB, MCOMMON, cov=(73, 55)) for a in ANG]
print('\n=== A2 vs B2 on the common floor: effect of the position moving with the angle (B2 minus A2)')
print('  yaw | sd A2 | sd B2 | diff | p10-mean A2 | B2 | diff | shared A2 | B2 | openLv A2 | B2')
for a, x, y in zip(ANG, Ac, Bc):
    print(f'  {a:3d} | {x["sd"]:.2f} | {y["sd"]:.2f} | {y["sd"] - x["sd"]:+.2f} | {x["p10_rel"]:.2f} | {y["p10_rel"]:.2f} | {y["p10_rel"] - x["p10_rel"]:+.2f} | {x["shared_frac"]:.2f} | {y["shared_frac"]:.2f} | {x["opening_rel"]:.2f} | {y["opening_rel"]:.2f}')
R['A_common'] = Ac

# sensitivities of B (one change each)
SENS = {'baseline 73x55 p=1.3, absorptive walls, tilt -10': dict(),
        'lobe p=1.0 (pointed, wide skirts)': dict(horn=dict(p=1.0)), 'lobe p=2.0 (flat top, steep skirts)': dict(horn=dict(p=2.0)),
        'walls moderately reflective (0.5)': dict(rw=Hm.RW_MOD), 'tilt -15': dict(tilt=-15.0), 'keep-out 1.5 m from the mouth': dict(keep=1.5),
        'vertical 60 (73x60)': dict(horn=dict(av=60.0))}
print('\n=== B-SENS. whole-stack sweep, one assumption changed at a time (stack floor)'); R['B_sens'] = {}
print('  case | sd by yaw 0..90 step 5')
for k, sv in SENS.items():
    hh = replace(h73, **sv.get('horn', {})); kp = sv.get('keep', 1.0)
    rows = sweepB(hh, O.HS_HORN, sv.get('tilt', T), HB, lambda a: O.mask_stack(a, kp), cov=(73, hh.av), rw=sv.get('rw'))
    R['B_sens'][k] = rows
    b, bv, ok1 = rng([r['sd'] for r in rows], 'min', 0.1); _, _, ok3 = rng([r['sd'] for r in rows], 'min', 0.3)
    bp, bpv, okp = rng([r['p10_rel'] for r in rows], 'max', 0.5); bs, bsv, _ = rng([r['shared_area_m2'] for r in rows], 'max', 1.0)
    print(f'  {k:50s} | ' + ' '.join(f'{r["sd"]:.2f}' for r in rows))
    print(f'  {"":50s} |   best sd {b} deg ({bv:.2f}); within 0.1: {span(ok1)}; within 0.3: {span(ok3)}; best quiet-tenth {bp} deg ({bpv:.2f}), within 0.5: {span(okp)}; best shared area {bs} deg ({bsv:.1f} m2)')

# ---------------------------------------------------------------- C widths x postures
print('\n=== C. WHOLE STACK for horn widths 66 / 73 / 80 deg (vertical 55) and per posture. Stack floor, tilt -10.'); R['C'] = {}
PN = ['lying 0.3 m', 'seated 0.9 m', 'standing 1.6 m']
for ah in (66, 73, 80):
    rows = B if ah == 73 else sweepB(horn(ah), O.HS_HORN, T, HB, O.mask_stack, cov=(ah, 55)); R['C'][str(ah)] = rows
    print(f'\n  width {ah} deg, all three postures pooled')
    print('   yaw   ' + ' '.join(f'{a:5d}' for a in ANG))
    for key, nm, f in (('sd', 'sd', '{:5.2f}'), ('p10_rel', 'p10-mean', '{:5.1f}'), ('shared_area_m2', 'shared m2', '{:5.1f}'), ('opening_rel', 'openLv', '{:5.1f}'), ('pw_near_plus_front', 'near+front', '{:5.3f}'), ('mean', 'mean', '{:5.1f}')):
        print(f'   {nm:10s}' + ' '.join(f.format(r[key]) for r in rows)[0:0] + ' '.join(f.format(r[key]) for r in rows))
    R['C'][f'{ah}_summary'] = summarise(f'C width {ah}', rows, SPEC)
    for i, pn in enumerate(PN):
        sd = [r['sd_posture'][i] for r in rows]; p10 = [r['p10_rel_posture'][i] for r in rows]; sh = [r['shared_frac_posture'][i] for r in rows]
        b, bv, ok1 = rng(sd, 'min', 0.1); _, _, ok3 = rng(sd, 'min', 0.3); bp, bpv, okp = rng(p10, 'max', 0.5); bs, bsv, oks = rng(sh, 'max', 0.05)
        print(f'   {pn:15s} sd      ' + ' '.join(f'{v:5.2f}' for v in sd) + f'  | best {b} ({bv:.2f}); within 0.1: {span(ok1)}; within 0.3: {span(ok3)}')
        print(f'   {pn:15s} p10-mean' + ' '.join(f'{v:5.1f}' for v in p10) + f'  | best {bp} ({bpv:.1f}); within 0.5: {span(okp)}')
        print(f'   {pn:15s} shared  ' + ' '.join(f'{v:5.2f}' for v in sh) + f'  | best {bs} ({bsv:.2f}); within 0.05: {span(oks)}')
        R['C'][f'{ah}_{pn}'] = dict(sd=sd, p10_rel=p10, shared_frac=sh)

# ---------------------------------------------------------------- D low-mid
print('\n=== D. LOW-MID (two 12-inch cones side by side, centre 1.185 m high, no tilt), whole-stack sweep, stack floor.')
print('    Energy sum as for the horn; wall reflectance 0.11 (project wall model at 250-500 Hz) and 0.5 what-if; box term on / off.')
R['D'] = {}
LSPEC = [('sd', 'evenness sd (lower better)', 'min', (0.1, 0.3, 0.5)), ('p10_rel', 'quiet tenth re mean (higher better)', 'max', (0.5, 2.0)),
         ('shared_area_m2', 'shared zone area m2 (higher better)', 'max', (1.0, 3.0)), ('pw_near_plus_front', 'power to near side + front wall (lower)', 'min', (0.01, 0.03)),
         ('opening_rel', 'opening level re floor mean (lower better)', 'min', (0.5, 2.0)), ('mean', 'mean floor level re on-axis (higher better)', 'max', (0.5, 2.0))]
for fc in (200, 400):
    for tag, bs, rw in (('box term on, walls 0.11', 1.0, 0.11), ('box term off (omni box), walls 0.11', 0.0, 0.11), ('box term on, walls 0.5', 1.0, 0.5)):
        cp = O.ConePair(bs); bands = O.lm_bands(fc, rw)
        rows = sweepB(cp, O.HS_LM, 0.0, bands, O.mask_stack)
        key = f'{fc} Hz, {tag}'; R['D'][key] = rows
        print(f'\n  {key}')
        print('   yaw       ' + ' '.join(f'{a:5d}' for a in ANG))
        for k, nm, f in (('sd', 'sd', '{:5.2f}'), ('p10_rel', 'p10-mean', '{:5.1f}'), ('shared_area_m2', 'shared m2', '{:5.1f}'), ('opening_rel', 'openLv', '{:5.1f}'), ('pw_near_plus_front', 'near+front', '{:5.2f}'), ('mean', 'mean', '{:5.1f}'), ('D_over_wall', 'D/wall', '{:5.1f}')):
            print(f'   {nm:10s}' + ' '.join(f.format(r[k]) for r in rows))
        R['D'][key + ' summary'] = summarise(key, rows, LSPEC)
    # coherent check
    cp = O.ConePair(1.0); coh = {}
    for rw in (0.11, 0.5):
        sds, p10s, means = [], [], []
        for a in ANG:
            Lc = O.coherent_level(cp, tuple(O.stack(a)['mouth']), O.HS_LM, a, 0.0, fc, rw); m = np.broadcast_to(O.mask_stack(a), O.SHAPE); v = Lc[m]
            mean = 10 * np.log10(np.mean(10 ** (v / 10))); sds.append(float(np.std(v))); p10s.append(float(np.percentile(v, 10) - mean)); means.append(float(mean))
        coh[str(rw)] = dict(sd=sds, p10_rel=p10s, mean=means)
        b, bv, ok3 = rng(sds, 'min', 0.3)
        print(f'\n  {fc} Hz COHERENT check (each top + its own wall/floor/ceiling images added with phase, 1/3-octave average), walls {rw}')
        print('   sd        ' + ' '.join(f'{v:5.2f}' for v in sds) + f'  | best {b} ({bv:.2f}); within 0.3: {span(ok3)}')
        print('   p10-mean  ' + ' '.join(f'{v:5.1f}' for v in p10s)); print('   mean      ' + ' '.join(f'{v:5.1f}' for v in means))
    R['D'][f'{fc} Hz coherent'] = coh
    print(f'  pair -6 dB horizontal width at {fc} Hz (this model, incl. box term): ', end='')
    th = np.arange(0, 181); d = O.ConePair(1.0).amp(fc, th, 0 * th); i = np.nonzero(d < 0.5)[0]; print('none (>180)' if len(i) == 0 else f'{2 * th[i[0]]} deg', f'; rear level {20 * np.log10(d[-1]):.1f} dB')

json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results.json'), 'w'))

# ---------------------------------------------------------------- chart data
def ser(rows, keys): return {k: [round(r[k], 3) for r in rows] for k in keys}
KEYS = ['sd', 'p10_rel', 'p10_90', 'mean', 'shared_frac', 'shared_area_m2', 'pw_side_near', 'pw_front', 'pw_near_plus_front', 'pw_openings', 'opening_rel', 'D_over_wallceil', 'floor_area_m2']
chart = dict(note='Report 44 (2026-12-10): coverage vs yaw of the whole corner stack. All values COMPUTED by scripts/followup7/coverage; nothing measured. '
                  'Yaw 0 = facing straight down the room, 90 = facing along the front wall. Levels dB re on-axis 1 m free field of one top. '
                  'sd = spread of level over the floor (dB); p10_rel = quietest tenth re floor mean (dB); shared = floor share/area where the two tops are within 3 dB; '
                  'pw_* = share of one top\'s radiated power landing first on that surface; opening_rel = level at a side opening re floor mean (dB).',
             angles=ANG, geometry=G,
             A_aim_only_73=ser(A, KEYS), B_whole_stack_73=ser(B, KEYS), B_common_floor_73=ser(Bc, KEYS), B_central_zone_73=ser(Bz, KEYS),
             B_width_66=ser(R['C']['66'], KEYS), B_width_80=ser(R['C']['80'], KEYS),
             B_posture_73={pn: R['C'][f'73_{pn}'] for pn in PN},
             B_sens_sd={k: [round(r['sd'], 3) for r in v] for k, v in R['B_sens'].items()},
             lowmid={k: ser(v, ['sd', 'p10_rel', 'shared_area_m2', 'pw_near_plus_front', 'opening_rel', 'mean']) for k, v in R['D'].items() if isinstance(v, list)},
             lowmid_coherent={k: v for k, v in R['D'].items() if 'coherent' in k})
json.dump(chart, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chart_data.json'), 'w'), indent=1)
print('\nwrote results.json, chart_data.json')
