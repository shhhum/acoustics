"""Extra checks for report 35. python3 extras.py > extras_out.txt  (writes extras.json)
 0. regression: hmodel.metrics still returns the sweep value for 70x55 (the function gained two outputs after the sweep)
 1. alternative floor definition (central audience zone only) - does the ranking of horizontal angles survive?
 2. toe x tilt table for the current 70 x 55 horn
 3. mouth size at FIXED tilt -10: evenness, tonal consistency (500-1k minus 2-4k), per-band direct/(wall+ceiling)
 4. horn depth needed for each mouth / angle (straight-sided estimate) vs the 0.72 m deep box
 5. angles the floor actually subtends from a stack"""
import json, itertools, numpy as np, hmodel as Hm
R = json.load(open('sweep_results.json')); HS, VS, TOES, TILTS = (R['meta'][k] for k in ('HS', 'VS', 'TOES', 'TILTS')); out = {}
ref = [r for r in R['rows'] if r['set'] == 'factorial' and r['mouth'].startswith('0.575') and (r['ah'], r['av'], r['toe'], r['tilt']) == (70, 55, 45, -10)][0]
F = Hm.Field(Hm.Horn(70, 55), 45, -10); m = Hm.metrics(F)
print(f'0. regression 70x55 toe 45 tilt -10: sd now {m["sd"]:.6f}, in sweep {ref["sd"]:.6f}'); assert abs(m['sd'] - ref['sd']) < 1e-9

print('\n1. ALTERNATIVE FLOOR: central zone only (>= 1.5 m from the front wall, >= 0.8 m from the rear wall, >= 0.5 m from side walls, >= 1 m from a stack). Pooled sd, best tilt, toe 45')
zone = lambda F: (F.YY >= 1.5) & (F.YY <= Hm.ROOM.D - 0.8) & (F.XX >= 0.5) & (F.XX <= Hm.ROOM.W - 0.5) & (F.dF >= 1.0)
print('   H \\ V |' + ''.join(f'{v:>7d}' for v in VS) + '   | best toe at V=55 (sd)   | sd at toe 30..55, V=55'); out['central_zone_sd'] = {}; out['central_zone_p10_90'] = {}; out['central_zone_mean'] = {}
for ah in HS:
    row, row2, row3 = [], [], []
    for av in VS:
        c = min((Hm.metrics(Fx, mask2d=zone(Fx)) for Fx in (Hm.Field(Hm.Horn(ah, av), 45, t) for t in TILTS)), key=lambda q: q['sd'])
        row.append(c['sd']); row2.append(c['p10_90']); row3.append(c['mean'])
    toes = [min(Hm.metrics(Fx, mask2d=zone(Fx))['sd'] for Fx in (Hm.Field(Hm.Horn(ah, 55), toe, t) for t in TILTS)) for toe in TOES]
    out['central_zone_sd'][ah] = row; out['central_zone_p10_90'][ah] = row2; out['central_zone_mean'][ah] = row3
    print(f'   {ah:5d} |' + ''.join(f' {v:6.2f}' for v in row) + f'   | {TOES[int(np.argmin(toes))]} ({min(toes):.2f}) | ' + ' '.join(f'{v:.2f}' for v in toes))
print('   p10-90 spread, same zone:'); [print(f'   {ah:5d} |' + ''.join(f' {v:6.2f}' for v in out['central_zone_p10_90'][ah])) for ah in HS]
print('   mean level, same zone:'); [print(f'   {ah:5d} |' + ''.join(f' {v:6.2f}' for v in out['central_zone_mean'][ah])) for ah in HS]

print('\n2. CURRENT HORN 70 x 55 (ME464 mouth): toe x tilt. rows toe, columns tilt', TILTS)
fac = {(r['toe'], r['tilt']): r for r in R['rows'] if r['set'] == 'factorial' and r['mouth'].startswith('0.575') and (r['ah'], r['av']) == (70, 55)}
out['toe_tilt_70x55'] = {}
for k, lab in (('sd', 'pooled sd, dB'), ('p10_90', 'p10-90 spread, dB'), ('mean', 'mean level, dB re on-axis 1 m'), ('posture_gap_near_mean', 'posture gap 1-2 m from a stack, dB'),
               ('treble_p10_90', 'treble balance p10-90, dB'), ('stereo_overlap', 'stereo overlap (fraction)'), ('opening_re_mean', 'side-opening level re floor mean, dB'), ('D_over_wallceil_abs', 'direct/(wall+ceiling), dB')):
    print(f'   {lab}'); out['toe_tilt_70x55'][k] = {}
    for toe in TOES:
        v = [fac[(toe, t)][k] for t in TILTS]; out['toe_tilt_70x55'][k][toe] = v; print(f'     toe {toe}: ' + ' '.join(f'{x:6.2f}' for x in v))

print('\n3. MOUTH SIZE at fixed toe 45, tilt -10. sd | p10-90 | mean | mid balance (500-1k minus 2-4k) sd, p10-90 | direct/(wall+ceiling) per band 500-1k,1-2k,2-4k,4-8k,8-16k | broadband | DI per band')
MO = R['meta']['MOUTHS']; out['mouth_fixed_tilt'] = []
for ah, av in ((70, 55), (90, 60), (60, 40), (90, 40)):
    print(f'  pattern {ah} x {av}')
    for mk, (mw, mh) in MO.items():
        h = Hm.Horn(ah, av, mw, mh); m = Hm.metrics(Hm.Field(h, 45, -10)); di = Hm.band_DI(h)
        print(f'   {mk:36s} | {m["sd"]:5.2f} | {m["p10_90"]:5.2f} | {m["mean"]:6.2f} | {m["midbal_sd"]:5.2f} {m["midbal_p10_90"]:5.2f} | ' + ' '.join(f'{v:5.1f}' for v in m['D_over_wallceil_band_abs']) + f' | {m["D_over_wallceil_abs"]:5.2f} | ' + ' '.join(f'{v:5.1f}' for v in di))
        out['mouth_fixed_tilt'].append(dict(pattern=f'{ah}x{av}', mouth=mk, sd=m['sd'], p10_90=m['p10_90'], mean=m['mean'], midbal_sd=m['midbal_sd'], midbal_p10_90=m['midbal_p10_90'],
                                            D_over_wallceil_band=m['D_over_wallceil_band_abs'], D_over_wallceil=m['D_over_wallceil_abs'], D_over_wallceil_mod=m['D_over_wallceil_mod'], DI=[float(v) for v in di], keele=[float(v) for v in h.fk()]))

print('\n4. HORN DEPTH needed, straight-sided estimate [E]: depth = (mouth - 36 mm throat) / 2 / tan(angle/2), larger of the two planes; + ~80 mm driver. Box inside depth ~0.68 m.')
print('   mouth (W x H)        | ' + ' | '.join(f'{a}x{b}' for a, b in ((60, 40), (70, 55), (80, 60), (90, 40), (90, 60), (100, 50), (120, 60))))
for mk, (mw, mh) in MO.items():
    ds = [max((mw - 0.036) / 2 / np.tan(np.radians(a / 2)), (mh - 0.036) / 2 / np.tan(np.radians(b / 2))) for a, b in ((60, 40), (70, 55), (80, 60), (90, 40), (90, 60), (100, 50), (120, 60))]
    print(f'   {mk:36s} | ' + ' | '.join(f'{d:5.2f}' for d in ds))
print('   (ME464 actual: 0.46 m deep for 70 x 55 at 0.575 x 0.505 -> estimate gives %.2f m)' % max((0.575 - 0.036) / 2 / np.tan(np.radians(35)), (0.505 - 0.036) / 2 / np.tan(np.radians(27.5))))

print('\n5. ANGLES the listening floor subtends from the front-left horn (toe 45, mouth 0.76 m from each wall, horn 1.70 m), floor >= 1 m from a stack')
F = Hm.Field(Hm.Horn(), 45, 0); msk = F.mask(); pos = Hm.src_pos(Hm.ROOM, 'FL')
az = np.degrees(np.arctan2(F.YY - pos[1], F.XX - pos[0])) - 45
for z in (0.3, 0.9, 1.6):
    el = np.degrees(np.arctan2(z - pos[2], np.hypot(F.XX - pos[0], F.YY - pos[1])))[msk]
    print(f'   ear {z} m: elevation min {el.min():.0f}, 10th pct {np.percentile(el, 10):.0f}, median {np.median(el):.0f}, max {el.max():.0f} deg')
a = az[msk]; print(f'   azimuth off axis: {a.min():.0f} .. {a.max():.0f} deg; share of floor within +-35 deg: {np.mean(np.abs(a) <= 35):.2f}, +-45: {np.mean(np.abs(a) <= 45):.2f}, +-50: {np.mean(np.abs(a) <= 50):.2f}')
near = np.minimum(np.abs(az), 999)[msk]; d1 = np.hypot(F.XX - pos[0], F.YY - pos[1])[msk]; d2 = np.hypot(F.XX - (Hm.ROOM.W - pos[0]), F.YY - pos[1])[msk]
own = d1 <= d2; print(f'   for the half of the floor nearer this stack: share within +-35 deg {np.mean(np.abs(a[own]) <= 35):.2f}, +-45 {np.mean(np.abs(a[own]) <= 45):.2f}; max {np.abs(a[own]).max():.0f} deg')
out['angles'] = dict(az_min=float(a.min()), az_max=float(a.max()))
print('\n6. TOE-IN EXTENDED (10-60 deg), ME464 mouth, best tilt: whole floor sd | central zone sd | stereo overlap whole / central | mean level central | D/(wall+ceil)')
out['toe_extended'] = {}
for ah, av in ((70, 55), (90, 60), (60, 40)):
    print(f'  pattern {ah} x {av}'); out['toe_extended'][f'{ah}x{av}'] = []
    for toe in (10, 20, 25, 30, 35, 40, 45, 50, 55, 60):
        Fs = [Hm.Field(Hm.Horn(ah, av), toe, t) for t in TILTS]
        w = min((Hm.metrics(Fx) for Fx in Fs), key=lambda q: q['sd']); c = min((Hm.metrics(Fx, mask2d=zone(Fx)) for Fx in Fs), key=lambda q: q['sd'])
        print(f'   toe {toe:2d}: {w["sd"]:5.2f} | {c["sd"]:5.2f} | {w["stereo_overlap"]:4.2f} / {c["stereo_overlap"]:4.2f} | {c["mean"]:6.2f} | {w["D_over_wallceil_abs"]:5.2f}')
        out['toe_extended'][f'{ah}x{av}'].append(dict(toe=toe, sd_whole=w['sd'], sd_central=c['sd'], overlap_whole=w['stereo_overlap'], overlap_central=c['stereo_overlap'], mean_central=c['mean']))
json.dump(out, open('extras.json', 'w'), indent=1)
