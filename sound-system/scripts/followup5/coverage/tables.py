"""Dose-response tables for report 35 from sweep_results.json. python3 tables.py > tables_out.txt (also writes chart_data.json)"""
import json, numpy as np, collections
R = json.load(open('sweep_results.json')); rows = R['rows']; meta = R['meta']; HS, VS, TOES, TILTS = meta['HS'], meta['VS'], meta['TOES'], meta['TILTS']
meta['SHORT'] = [tuple(x) for x in meta['SHORT']]
ME = '0.575x0.505 (ME464)'; SM = '0.27x0.27 (ME90 class)'


def sel(**kw):
    return [r for r in rows if all(r.get(k) == v for k, v in kw.items())]


def best(rs, key='sd'):
    return min(rs, key=lambda r: r[key])


def grid_table(title, fn, fmt='{:6.2f}'):
    print('\n' + title); print('   H \\ V |' + ''.join(f'{v:>7d}' for v in VS))
    out = {}
    for ah in HS:
        vals = [fn(ah, av) for av in VS]; out[ah] = vals
        print(f'   {ah:5d} |' + ''.join(' ' + fmt.format(v) for v in vals))
    return out


chart = {'note': 'Report 35 (horn coverage angles). All values computed by scripts/followup5/coverage; nothing measured. Levels in dB re on-axis 1 m free field of one top.', 'series': {}}
fac = {(r['mouth'], r['ah'], r['av'], r['toe'], r['tilt']): r for r in sel(set='factorial')}
def bt(mouth, ah, av, toe, key='sd'):
    return best([fac[(mouth, ah, av, toe, t)] for t in TILTS], key)

print('=== 1. FRONT PAIR, ME464-size mouth (0.575 x 0.505 m), toe 45, best tilt per cell. 70 x 55 is the current horn.')
metrics = [('sd', 'pooled sd of A-weighted level, dB (3 ear heights, floor >= 1 m from a stack)', '{:6.2f}'),
           ('p10_90', '10th-90th percentile spread of level, dB', '{:6.2f}'), ('tilt', 'best tilt, deg', '{:6.0f}'),
           ('mean', 'mean level on the floor, dB re on-axis 1 m (higher = less drive needed)', '{:6.2f}'),
           ('p10', '10th-percentile level, dB re on-axis 1 m (the quiet tenth)', '{:6.2f}'),
           ('posture_gap_near_mean', 'posture gap 1-2 m from a stack, mean of (max-min over lying/seated/standing), dB', '{:6.2f}'),
           ('posture_gap_near_max', 'posture gap 1-2 m from a stack, worst point, dB', '{:6.2f}'),
           ('treble_sd', 'treble balance (8-16k minus 1-2k) sd over the floor, dB', '{:6.2f}'),
           ('treble_p10_90', 'treble balance 10th-90th percentile spread, dB', '{:6.2f}'),
           ('treble_mean', 'treble balance mean, dB (0 = as on axis)', '{:6.2f}'),
           ('D_over_wallceil_abs', 'direct / (wall + ceiling reflections), absorptive walls, dB', '{:6.2f}'),
           ('D_over_wallceil_mod', 'direct / (wall + ceiling reflections), walls reflectance 0.5, dB', '{:6.2f}'),
           ('D_over_ceil', 'direct / ceiling-only reflections, dB', '{:6.2f}'),
           ('stereo_overlap', 'stereo overlap: share of floor where the two tops are within 3 dB (direct)', '{:6.2f}'),
           ('opening_re_mean', 'level in the side openings re mean floor level, dB', '{:6.2f}'),
           ('sd_modwalls', 'pooled sd with walls reflectance 0.5, dB', '{:6.2f}')]
chart['series']['grid_front_pair_ME464_mouth_toe45'] = {'x_H_deg': HS, 'y_V_deg': VS, 'note': 'rows = horizontal angle, columns = vertical angle; best tilt per cell', 'metrics': {}}
for k, title, fmt in metrics:
    g = grid_table(f'1.{k}: {title}', lambda ah, av: bt(ME, ah, av, 45)[k], fmt)
    chart['series']['grid_front_pair_ME464_mouth_toe45']['metrics'][k] = {'unit': 'deg' if k == 'tilt' else ('fraction' if 'overlap' in k else 'dB'), 'note': title, 'values_by_H': {str(a): [round(v, 3) for v in g[a]] for a in g}}
print('\n1.per-band sd (dB) and per-posture sd, toe 45, best tilt: bands', meta['bands'], '| lying seated standing | per-posture mean level')
for ah, av in meta['SHORT']:
    r = bt(ME, ah, av, 45); print(f'   {ah:3d}x{av:2d} tilt {r["tilt"]:4d} |', ' '.join(f'{v:5.2f}' for v in r['sd_band']), '|', ' '.join(f'{v:5.2f}' for v in r['sd_posture']), '|', ' '.join(f'{v:6.2f}' for v in r['mean_posture']))

for k in ('sd', 'p10_90', 'mean', 'posture_gap_near_mean'):
    grid_table(f'1x. FIXED tilt -10 (the current design tilt), toe 45: {k}', lambda ah, av: fac[(ME, ah, av, 45, -10)][k])
ref = bt(ME, 70, 55, 45)
print(f'\n=== 2. DIFFERENCE FROM 70 x 55 (toe 45, best tilt each; negative sd = more even). Reference: sd {ref["sd"]:.2f}, p10-90 {ref["p10_90"]:.2f}, mean {ref["mean"]:.2f}, tilt {ref["tilt"]}')
for k in ('sd', 'p10_90', 'mean', 'p10', 'posture_gap_near_mean', 'treble_p10_90', 'D_over_wallceil_abs', 'D_over_wallceil_mod'):
    grid_table(f'2.{k} minus 70x55', lambda ah, av: bt(ME, ah, av, 45)[k] - ref[k], '{:+6.2f}')

print('\n=== 3. TOE-IN (ME464 mouth, best tilt per cell): pooled sd | p10-90 | mean level | stereo overlap | opening re mean | D/(wall+ceil) abs')
chart['series']['toe_in'] = {'x_toe_deg': TOES, 'note': 'pooled sd of level (dB) vs toe-in, best tilt; toe = angle between horn axis and room depth direction', 'unit': 'dB', 'sd_by_pattern': {}, 'stereo_overlap_by_pattern': {}, 'mean_by_pattern': {}}
for ah, av in meta['SHORT']:
    if (ah, av) not in [(a, b) for a in HS for b in VS]: continue
    rs = [bt(ME, ah, av, toe) for toe in TOES]
    print(f'   {ah:3d}x{av:2d} toe {TOES}: sd', ' '.join(f'{r["sd"]:5.2f}' for r in rs), '| p10-90', ' '.join(f'{r["p10_90"]:5.2f}' for r in rs), '| mean', ' '.join(f'{r["mean"]:6.2f}' for r in rs),
          '| overlap', ' '.join(f'{r["stereo_overlap"]:4.2f}' for r in rs), '| opening', ' '.join(f'{r["opening_re_mean"]:5.1f}' for r in rs), '| D/R', ' '.join(f'{r["D_over_wallceil_abs"]:5.2f}' for r in rs), '| tilt', [r['tilt'] for r in rs])
    chart['series']['toe_in']['sd_by_pattern'][f'{ah}x{av}'] = [round(r['sd'], 3) for r in rs]
    chart['series']['toe_in']['stereo_overlap_by_pattern'][f'{ah}x{av}'] = [round(r['stereo_overlap'], 3) for r in rs]
    chart['series']['toe_in']['mean_by_pattern'][f'{ah}x{av}'] = [round(r['mean'], 3) for r in rs]
grid_table('3b. best toe (deg) per pattern, by pooled sd', lambda ah, av: min(TOES, key=lambda t: bt(ME, ah, av, t)['sd']), '{:6.0f}')
grid_table('3c. pooled sd at the best toe and tilt', lambda ah, av: min(bt(ME, ah, av, t)['sd'] for t in TOES))
grid_table('3d. sd range across toe 30-55 (max - min), dB', lambda ah, av: max(bt(ME, ah, av, t)['sd'] for t in TOES) - min(bt(ME, ah, av, t)['sd'] for t in TOES))
allbest = sorted(((bt(ME, ah, av, t)) for ah in HS for av in VS for t in TOES), key=lambda r: r['sd'])
print('3e. ten most even cases overall:', [(r['ah'], r['av'], r['toe'], r['tilt'], round(r['sd'], 2)) for r in allbest[:10]]); print('    ten least even:', [(r['ah'], r['av'], r['toe'], r['tilt'], round(r['sd'], 2)) for r in allbest[-10:]])

print('\n=== 4. TILT (ME464 mouth, toe 45): pooled sd | lying mean | standing mean | posture gap near mean | treble sd  for tilts', TILTS)
chart['series']['tilt'] = {'x_tilt_deg': TILTS, 'note': 'toe 45, ME464-size mouth; negative tilt = aimed down', 'unit': 'dB', 'sd_by_pattern': {}, 'posture_gap_near_by_pattern': {}}
for ah, av in meta['SHORT']:
    if (ME, ah, av, 45, 0) not in fac: continue
    rs = [fac[(ME, ah, av, 45, t)] for t in TILTS]
    print(f'   {ah:3d}x{av:2d}: sd', ' '.join(f'{r["sd"]:5.2f}' for r in rs), '| lying', ' '.join(f'{r["mean_posture"][0]:6.2f}' for r in rs), '| standing', ' '.join(f'{r["mean_posture"][2]:6.2f}' for r in rs),
          '| gap', ' '.join(f'{r["posture_gap_near_mean"]:5.2f}' for r in rs), '| treble sd', ' '.join(f'{r["treble_sd"]:5.2f}' for r in rs))
    chart['series']['tilt']['sd_by_pattern'][f'{ah}x{av}'] = [round(r['sd'], 3) for r in rs]
    chart['series']['tilt']['posture_gap_near_by_pattern'][f'{ah}x{av}'] = [round(r['posture_gap_near_mean'], 3) for r in rs]

print('\n=== 5. MOUTH SIZE (toe 45, best tilt). Columns: pooled sd | p10-90 | mean | sd of 500-1k band | sd 1-2k | D/(wall+ceil) abs | mod | D/ceil | opening re mean | posture gap near | treble sd | tilt')
mo = {(r['mouth'], r['ah'], r['av'], r['tilt']): r for r in sel(set='mouth')}
pw = {(p['mouth'], p['ah'], p['av']): p for p in R['power'] if p.get('set') == 'mouth'}
chart['series']['mouth'] = {'note': 'toe 45, best tilt; one entry per mouth (width x height, m) and pattern', 'unit': 'dB unless stated', 'rows': []}
for ah, av in meta['SHORT']:
    print(f' pattern {ah} x {av}')
    for mk in meta['MOUTHS']:
        r = best([mo[(mk, ah, av, t)] for t in TILTS]); p = pw[(mk, ah, av)]
        b = p['budget']['through_listening_zone_first']; b1 = p['budget']['first_surface_empty_room']
        print(f'   {mk:36s} Keele H/V {p["fk"][0]:5d}/{p["fk"][1]:5d} Hz | {r["sd"]:5.2f} | {r["p10_90"]:5.2f} | {r["mean"]:6.2f} | {r["sd_band"][0]:5.2f} | {r["sd_band"][1]:5.2f} | {r["D_over_wallceil_abs"]:5.2f} | {r["D_over_wallceil_mod"]:5.2f} | {r["D_over_ceil"]:5.2f} | {r["opening_re_mean"]:6.2f} | {r["posture_gap_near_mean"]:5.2f} | {r["treble_sd"]:5.2f} | {r["tilt"]:4d}'
              f' || DI {p["DI"]} | power to listening zone bands {[round(100*v) for v in b["audience"]["bands"]]} % | to soffit+ceiling {[round(100*v) for v in b["soffit_ceiling"]["bands"]]} %')
        chart['series']['mouth']['rows'].append(dict(pattern=f'{ah}x{av}', mouth=mk, keele_H_Hz=p['fk'][0], keele_V_Hz=p['fk'][1], sd_dB=round(r['sd'], 3), mean_dB=round(r['mean'], 3),
                                                     D_over_wallceil_abs_dB=round(r['D_over_wallceil_abs'], 2), D_over_wallceil_mod_dB=round(r['D_over_wallceil_mod'], 2), DI_dB_by_band=p['DI'],
                                                     power_to_listening_zone_pct_by_band=[round(100 * v, 1) for v in b['audience']['bands']], power_to_soffit_ceiling_pct_by_band=[round(100 * v, 1) for v in b['soffit_ceiling']['bands']]))
print('\n5b. small mouth (0.27 m) factorial vs ME464 mouth, toe 45, best tilt:')
for k in ('sd', 'mean', 'D_over_wallceil_abs', 'D_over_wallceil_mod', 'posture_gap_near_mean', 'treble_sd', 'opening_re_mean'):
    grid_table(f'5b.{k}: small mouth minus ME464 mouth', lambda ah, av: bt(SM, ah, av, 45)[k] - bt(ME, ah, av, 45)[k], '{:+6.2f}')

print('\n=== 6. POWER BUDGET of one top (toe 45, tilt -10, ME464 mouth), % of radiated power, A-weighted mean of bands')
pg = {(p['mouth'], p['ah'], p['av']): p for p in R['power'] if p.get('toe') == 45 and p.get('tilt') == -10 and p['DI'] is not None and p.get('set') != 'mouth'}
names = ['audience', 'floor_near', 'side_near', 'side_far', 'front', 'rear', 'soffit_ceiling', 'openings']
print('   pattern | through listening zone | floor <1 m | own side wall | far side wall | front wall | rear wall | soffit+ceiling | openings   (a ray counts as "listening zone" if it passes ear heights 0.3-1.6 m more than 1 m from the stack before hitting a wall above/below)')
chart['series']['power_budget'] = {'note': 'share of one top\'s radiated power by first destination, %, toe 45, tilt -10, ME464-size mouth; A-weighted mean over the five bands', 'unit': '%', 'categories': names, 'by_pattern': {}}
for mk in (ME, SM):
    print('  mouth', mk)
    for ah in HS:
        for av in VS:
            b = pg[(mk, ah, av)]['budget']['through_listening_zone_first']
            if av in (40, 55, 80) or (ah, av) in meta['SHORT']:
                print(f'   {ah:3d}x{av:2d} |', ' | '.join(f'{100*b[n]["bbA"]:5.1f}' for n in names), '| DI', pg[(mk, ah, av)]['DI'])
            if mk == ME: chart['series']['power_budget']['by_pattern'][f'{ah}x{av}'] = [round(100 * b[n]['bbA'], 1) for n in names]
print('  first surface in an EMPTY room (no audience test): floor | floor <1 m | own side | far side | front | rear | soffit+ceiling | openings')
n1 = ['floor', 'floor_near', 'side_near', 'side_far', 'front', 'rear', 'soffit_ceiling', 'openings']
for ah, av in meta['SHORT']:
    if (ME, ah, av) in pg:
        b = pg[(ME, ah, av)]['budget']['first_surface_empty_room']; print(f'   {ah:3d}x{av:2d} |', ' | '.join(f'{100*b[n]["bbA"]:5.1f}' for n in n1))
grid_table('6b. power through the listening zone, % (ME464 mouth)', lambda ah, av: 100 * pg[(ME, ah, av)]['budget']['through_listening_zone_first']['audience']['bbA'], '{:6.1f}')
grid_table('6c. power to soffit + ceiling, %', lambda ah, av: 100 * pg[(ME, ah, av)]['budget']['through_listening_zone_first']['soffit_ceiling']['bbA'], '{:6.1f}')
grid_table('6d. power into both side openings from one top, %', lambda ah, av: 100 * pg[(ME, ah, av)]['budget']['through_listening_zone_first']['openings']['bbA'], '{:6.2f}')
grid_table('6e. DI in the 2-4 kHz band, dB', lambda ah, av: pg[(ME, ah, av)]['DI'][2], '{:6.1f}')
grid_table('6f. mean floor level per unit radiated power = mean level + DI(2-4k), dB (higher = more of the power reaches people directly)', lambda ah, av: bt(ME, ah, av, 45)['mean'] + pg[(ME, ah, av)]['DI'][2], '{:6.2f}')
print('  toe and tilt effect on the budget (ME464 mouth): pattern toe tilt | listening zone | soffit+ceiling | own side | far side | rear | openings')
for p in R['power']:
    if p['DI'] is None:
        b = p['budget']['through_listening_zone_first']; print(f'   {p["ah"]}x{p["av"]} toe {p["toe"]} tilt {p["tilt"]:4d} |', ' | '.join(f'{100*b[n]["bbA"]:5.1f}' for n in ('audience', 'soffit_ceiling', 'side_near', 'side_far', 'rear', 'openings')))

print('\n=== 7. SENSITIVITY (toe 45, ME464 mouth, best tilt): pooled sd for each assumption; then rank of 70x55 among the 35 patterns and the best pattern')
se = collections.defaultdict(dict)
for r in sel(set='sens'):
    k = (r['ah'], r['av']); d = se[r['sens']]
    if k not in d or r['sd'] < d[k]['sd']: d[k] = r
chart['series']['sensitivity'] = {'note': 'pooled sd (dB) of shortlist patterns under each one-at-a-time model change; toe 45, best tilt', 'unit': 'dB', 'patterns': [f'{a}x{b}' for a, b in meta['SHORT'] if (a, b) in se['baseline']], 'by_assumption': {}}
print('   assumption'.ljust(44) + ''.join(f'{a}x{b}'.rjust(8) for a, b in meta['SHORT'] if (a, b) in se['baseline']) + '   | best pattern (sd) | 70x55 rank | spread of sd over all 35')
for sk, d in se.items():
    order = sorted(d, key=lambda k: d[k]['sd']); sds = [d[k]['sd'] for k in d]
    print(f'   {sk:41s}' + ''.join(f'{d[k]["sd"]:8.2f}' for k in meta['SHORT'] if k in d) + f'   | {order[0]} ({d[order[0]]["sd"]:.2f}) | {order.index((70, 55)) + 1:2d} | {min(sds):.2f}-{max(sds):.2f}')
    chart['series']['sensitivity']['by_assumption'][sk] = [round(d[k]['sd'], 3) for k in meta['SHORT'] if k in d]
print('   walls reflectance 0.5 (from factorial)'.ljust(44) + ''.join(f'{bt(ME, a, b, 45, "sd_modwalls")["sd_modwalls"]:8.2f}' for a, b in meta['SHORT'] if (a, b) in se['baseline']))
for k2 in ('mean', 'posture_gap_near_mean', 'treble_p10_90', 'D_over_wallceil_abs'):
    print(f'  {k2}:')
    for sk, d in se.items():
        print(f'   {sk:41s}' + ''.join(f'{d[k][k2]:8.2f}' for k in meta['SHORT'] if k in d))
print('  difference (pattern minus 70x55) in pooled sd under each assumption: min / max over assumptions -> a difference whose sign flips is a tie')
for k in meta['SHORT']:
    if k in se['baseline']:
        dd = [se[sk][k]['sd'] - se[sk][(70, 55)]['sd'] for sk in se]; dm = [se[sk][k]['mean'] - se[sk][(70, 55)]['mean'] for sk in se]
        print(f'   {k[0]:3d}x{k[1]:2d}: sd diff {min(dd):+.2f} .. {max(dd):+.2f} dB;  mean-level diff {min(dm):+.2f} .. {max(dm):+.2f} dB')

print('\n=== 8. FOUR TOPS (rear pair added in the rear corners, same horn/toe/tilt). Floor mask: >= 1 m from all four stacks. Best tilt.')
fp = collections.defaultdict(dict)
for r in rows:
    if r['set'] in ('4pt', '2pt_4mask') and r['mouth'] == ME:
        k = (r['set'], r['rear'], r['toe'], r['ah'], r['av'])
        if k not in fp or r['sd'] < fp[k]['sd']: fp[k] = r
for rear, lab in ((-6.0, 'rear pair at -6 dB'), (0.0, 'rear pair at 0 dB')):
    for k, t in (('sd', 'pooled sd, dB'), ('p10_90', 'p10-90 spread, dB'), ('mean', 'mean level dB re one top on-axis 1 m'), ('posture_gap_near_mean', 'posture gap near front stacks'), ('D_over_wallceil_abs', 'direct/(wall+ceiling)'), ('tilt', 'best tilt')):
        g = grid_table(f'8. {lab}, toe 45: {t}', lambda ah, av: fp[('4pt', rear, 45, ah, av)][k])
        if k == 'sd': chart['series'][f'grid_four_tops_rear_{int(rear)}dB_sd'] = {'x_H_deg': HS, 'y_V_deg': VS, 'unit': 'dB', 'note': f'pooled sd of level, four tops, {lab}, toe 45, best tilt, floor >= 1 m from all four stacks', 'values_by_H': {str(a): [round(v, 3) for v in g[a]] for a in g}}
g = grid_table('8. front pair alone on the same 4-corner mask, toe 45: pooled sd', lambda ah, av: fp[('2pt_4mask', None, 45, ah, av)]['sd'])
grid_table('8. benefit of adding the rear pair at -6 dB (sd four tops minus sd front pair, same mask)', lambda ah, av: fp[('4pt', -6.0, 45, ah, av)]['sd'] - fp[('2pt_4mask', None, 45, ah, av)]['sd'], '{:+6.2f}')
grid_table('8. mean level gain from the rear pair at -6 dB, dB', lambda ah, av: fp[('4pt', -6.0, 45, ah, av)]['mean'] - fp[('2pt_4mask', None, 45, ah, av)]['mean'], '{:+6.2f}')
for toe in (35, 55):
    grid_table(f'8. rear pair at -6 dB, toe {toe}: pooled sd', lambda ah, av: fp[('4pt', -6.0, toe, ah, av)]['sd'])
o4 = sorted(((k, v['sd']) for k, v in fp.items() if k[0] == '4pt' and k[1] == -6.0), key=lambda x: x[1])
print('  five most even four-top cases (rear -6):', [(k[3], k[4], 'toe', k[2], round(s, 2)) for k, s in o4[:5]])
print('  small (0.27 m) horns in all four corners, rear -6 dB, toe 45, best tilt:')
s4 = {}
for r in rows:
    if r['set'] == '4pt' and r['mouth'] == SM:
        k = (r['ah'], r['av'])
        if k not in s4 or r['sd'] < s4[k]['sd']: s4[k] = r
for k, r in s4.items(): print(f'   {k[0]}x{k[1]}: sd {r["sd"]:.2f}, mean {r["mean"]:.2f}, D/R {r["D_over_wallceil_abs"]:.2f}  (large mouth: sd {fp[("4pt", -6.0, 45, k[0], k[1])]["sd"]:.2f}, D/R {fp[("4pt", -6.0, 45, k[0], k[1])]["D_over_wallceil_abs"]:.2f})' if k in [(a, b) for a in HS for b in VS] else f'   {k}: sd {r["sd"]:.2f}')
import os
if os.path.exists('validate.json'):
    v = json.load(open('validate.json')); rws = v['rows']
    chart['series']['validation_ME464'] = {'note': 'off-axis angle (deg) of the -12 dB contour vs frequency: digitised B&C ME464+DCX464 datasheet map against the parametric horn used here (70 x 55, shape exponent 1.3). Error of the parametric form: %.1f dB rms over all contours (old Gaussian form: %.1f dB)' % (v['rms_default'], v['rms_gaussian_old']),
        'unit': 'deg', 'x_freq_Hz': [r[0] for r in rws], 'H_digitised': [r[1] for r in rws], 'H_model': [round(r[2], 1) for r in rws], 'V_digitised': [r[7] for r in rws], 'V_model': [round(r[8], 1) for r in rws],
        'model_minus6dB_full_angle_H': [round(r[13], 1) for r in rws], 'model_minus6dB_full_angle_V': [round(r[14], 1) for r in rws]}
if os.path.exists('extras.json'):
    e = json.load(open('extras.json'))
    chart['series']['toe_in_extended'] = {'note': 'toe-in 10-60 deg, ME464-size mouth, best tilt: pooled sd over the whole floor and over the central zone, and stereo overlap (fraction of floor where both tops are within 3 dB)', 'unit': 'dB / fraction', 'by_pattern': e['toe_extended']}
    chart['series']['mouth_fixed_tilt'] = {'note': 'mouth size at toe 45, tilt -10: level sd, tonal-balance spread (500-1k minus 2-4k, p10-90), direct/(wall+ceiling) per band, DI per band; bands ' + ', '.join(meta['bands']), 'unit': 'dB', 'rows': e['mouth_fixed_tilt']}
    chart['series']['grid_central_zone_sd'] = {'x_H_deg': HS, 'y_V_deg': VS, 'unit': 'dB', 'note': 'pooled sd of level over the central audience zone only, toe 45, best tilt', 'values_by_H': {k: [round(x, 3) for x in v] for k, v in e['central_zone_sd'].items()}}
    chart['series']['toe_tilt_70x55'] = {'note': 'current horn 70 x 55: metric by toe (keys) and tilt (list order)', 'x_tilt_deg': TILTS, 'unit': 'dB (stereo_overlap: fraction)', 'metrics': e['toe_tilt_70x55']}
json.dump(chart, open('chart_data.json', 'w'), indent=1)
assert 'NaN' not in open('chart_data.json').read()
