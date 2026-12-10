"""Report 40, questions 1-4: directivity of the low-mid section with and without a small waveguide, pattern match to the
ME464 at the hand-over, path-length alignment, and level change for lying / seated / standing listeners.
Run after control.py:  python3 analysis.py > analysis_out.txt   (also writes analysis_results.json)
All numbers COMPUTED [C] from the models in lmsrc.py; ME464 widths from the digitised B&C map [DS, digitised in report 26]."""
import os, json, numpy as np, lmsrc as S
from align import lr4_sum, dpath, HORN_H
HERE = os.path.dirname(os.path.abspath(__file__)); C = S.C
OPT = S.options(0.35); F = [100, 125, 160, 200, 250, 315, 400, 450, 500, 630, 800]; out = {}
DIG = json.load(open(os.path.join(HERE, 'me464_directivity_digitised.json')))['contours_deg_off_axis']


def me464_bw(f):
    """-6 dB width from the digitised -12 dB contour, bell-shaped lobe (report 26 / 36 convention)"""
    r = []
    for pl in ('horizontal', 'vertical'):
        ff = np.array(sorted(float(k) for k in DIG[pl])); a = np.array([DIG[pl][str(int(k))]['-12']['mean'] for k in ff])
        r.append(float(min(180.0, np.sqrt(2) * np.interp(np.log(f), np.log(ff), a))))
    return r


print('GEOMETRY of the proposed straight-sided waveguides (throat = effective cone diameter %.3f m)' % S.CONE)
print('  wavelength / half wavelength (m): ' + ', '.join(f'{f} Hz {C/f:.2f}/{C/f/2:.2f}' for f in (100, 200, 315, 400, 500, 800)))
for L in (0.10, 0.20, 0.30):
    ah = 2 * np.degrees(np.arctan((0.33 - S.CONE) / 2 / L)); av = 2 * np.degrees(np.arctan((0.40 - S.CONE) / 2 / L))
    vol = L / 3 * (S.CONE ** 2 + 0.33 * 0.40 + np.sqrt(S.CONE ** 2 * 0.33 * 0.40)) * 1000
    print(f'  depth {L:.2f} m: wall angle (included) H {ah:.0f} deg, V {av:.0f} deg; mouth could hold that angle only above '
          f'H {25000/(ah*0.33):.0f} Hz, V {25000/(av*0.40):.0f} Hz (Keele rule, K = 25000) [E]; air volume of one waveguide {vol:.0f} L')
print('  mouth needed to HOLD a pattern at the bottom of a band (Keele): 90 deg at 400 / 200 / 100 Hz -> %.2f / %.2f / %.2f m wide;'
      ' 60 deg vertical at 400 Hz -> %.2f m tall' % (25000 / 90 / 400, 25000 / 90 / 200, 25000 / 90 / 100, 25000 / 60 / 400))
print('  first cross-mode of the mouth (above it the mouth field need not be uniform): 0.33 m -> %.0f Hz, 0.40 m -> %.0f Hz, '
      '0.68 m shared (symmetric drive) -> %.0f Hz' % (C / 2 / 0.33, C / 2 / 0.40, C / 0.68))

print('\nQ1. -6 dB BEAMWIDTH, degrees (180 = no -6 dB point in front of the baffle).  H = horizontal, V = vertical')
print('  %-66s' % 'option' + ''.join(f'{f:>9d}' for f in F))
out['beamwidth'] = dict(f_Hz=F)
for n, o in OPT.items():
    h = [o.bw(f, 'H') for f in F]; v = [o.bw(f, 'V') for f in F]; out['beamwidth'][n] = dict(H=h, V=v)
    print('  %-64s H' % n + ''.join(f'{x:9.0f}' for x in h)); print('  %-64s V' % '' + ''.join(f'{x:9.0f}' for x in v))
print('\n  LEVEL AT 45 deg OFF AXIS, dB re on-axis (horizontal / vertical)')
print('  %-66s' % 'option' + ''.join(f'{f:>12d}' for f in F))
out['off45'] = dict(f_Hz=F)
for n, o in OPT.items():
    h = [float(o.off(f, 45.0, 'H')) for f in F]; v = [float(o.off(f, 45.0, 'V')) for f in F]; out['off45'][n] = dict(H=h, V=v)
    print('  %-66s' % n + ''.join(f'{a:6.1f}/{b:5.1f}' for a, b in zip(h, v)))
print('\n  DIRECTIVITY INDEX, dB (baffled half-space; 3.0 = no control) and change vs as built')
out['DI'] = dict(f_Hz=F); base = None
for n, o in OPT.items():
    di = [o.DI(f) for f in F]; out['DI'][n] = di
    if base is None: base = di
    print('  %-66s' % n + ''.join(f'{d:5.1f}({d-b:+4.1f})' for d, b in zip(di, base)))

print('\nQ2. PATTERN MATCH AT THE HAND-OVER.  ME464 -6 dB width from the digitised map (nominal 80 x 60 [DS], held only above ~700-900 Hz)')
out['match'] = {}
for f in (400, 450, 500, 630):
    mh, mv = me464_bw(f); print(f'  {f} Hz: ME464 H {mh:.0f} / V {mv:.0f} deg')
    out['match'][str(f)] = dict(ME464=dict(H=mh, V=mv))
    for n, o in OPT.items():
        h, v = o.bw(f, 'H'), o.bw(f, 'V'); out['match'][str(f)][n] = dict(H=h, V=v, dH=mh - h, dV=mv - v)
        print(f'      {n:64s} H {h:4.0f} / V {v:4.0f}   horn minus low-mid: H {mh-h:+5.0f}, V {mv-v:+5.0f}')
print('  frequency at which each option\'s horizontal width has fallen to 90 / 80 deg:')
fine = np.geomspace(250, 1000, 600)
for n, o in OPT.items():
    hh = np.array([o.bw(f, 'H') for f in fine]); f90 = fine[np.nonzero(hh <= 90)[0][0]]; f80 = fine[np.nonzero(hh <= 80)[0][0]]
    out['match'].setdefault('f_at_width', {})[n] = dict(f90=float(f90), f80=float(f80)); print(f'      {n:64s} {f90:4.0f} / {f80:4.0f} Hz')

print('\nQ3. PATH-LENGTH ALIGNMENT (per-way DSP delay).  Horn diaphragms 0.46-0.60 m behind the horn mouth plane [given];')
print('    cone origin taken at the baffle plane, same plane as the horn mouth [E +/-0.05 m].  Delay goes on the LOW-MID way.')
out['align'] = []
for back in (0.46, 0.60):
    for rec in (0.0, 0.10, 0.20, 0.30):
        off = back - rec; ms = off / C * 1e3
        row = dict(horn_path_m=back, recess_m=rec, offset_m=off, delay_ms=ms, samples_48k=ms * 48, samples_96k=ms * 96,
                   phase_400_deg=360 * 400 * rec / C, loss_if_not_retuned_dB_400=float(20 * np.log10(max(1e-6, abs(np.cos(np.pi * 400 * rec / C))))),
                   loss_if_not_retuned_dB_100=float(20 * np.log10(abs(np.cos(np.pi * 100 * rec / C)))))
        out['align'].append(row)
        print(f'    horn path {back:.2f} m, cones recessed {rec:.2f} m: offset {off:.2f} m = {ms:.2f} ms ({ms*48:.0f} samples at 48 kHz); '
              f'recess alone = {360*400*rec/C:5.1f} deg at 400 Hz; if the old delay were left in: {row["loss_if_not_retuned_dB_400"]:+.1f} dB at 400 Hz, '
              f'{row["loss_if_not_retuned_dB_100"]:+.2f} dB at the 100 Hz sub hand-over')
print('    one sample of delay = %.1f mm at 48 kHz, %.1f mm at 96 kHz -> resolution is not a limit' % (C / 48, C / 96))
print('\n    CROSSOVER LOBE (LR4, level at the crossover frequency re perfect sum, aligned for a seated listener at 3 m, on the diagonal)')
print('    d = height of horn centre above the low-mid centre; dx = how far the low-mid phase centre sits behind the horn\'s after the delay is set')
LIS = [('lying 1.5 m', 1.5, 0.3), ('seated 1.5 m', 1.5, 0.9), ('standing 1.5 m', 1.5, 1.6), ('lying mid-room 3.19 m', 3.19, 0.3),
       ('seated mid-room', 3.19, 0.9), ('standing mid-room', 3.19, 1.6)]
out['lobe'] = []
CASES = [('as built, cones high', 0.41, 0.0), ('cones centred in the box (report 24)', 0.49, 0.0),
         ('0.40 m mouth fills the 0.42 m box: centre at box centre', 0.525, 0.0),
         ('as built d, phase centre 0.15 m back', 0.41, 0.15), ('as built d, phase centre 0.30 m back', 0.41, 0.30),
         ('mouth-centred d, phase centre 0.30 m back', 0.525, 0.30)]
for fc in (400, 450, 500):
    print(f'    crossover {fc} Hz:  ' + ' | '.join(n for n, _, _ in LIS))
    for cn, d, dx in CASES:
        lv = [float(20 * np.log10(lr4_sum(fc, fc, dpath(D, h, d, dx=dx)))) for _, D, h in LIS]
        out['lobe'].append(dict(fc=fc, case=cn, d=d, dx=dx, level_dB=dict(zip([n for n, _, _ in LIS], lv))))
        print(f'      {cn:58s} d {d:.3f} dx {dx:.2f}: ' + ' | '.join(f'{v:+5.1f}' for v in lv))

print('\nQ4. LEVEL CHANGE FOR LISTENERS FROM THE WAVEGUIDE PATTERN, dB re as built (direct sound, each option equalised flat on its own axis)')
print('    low-mid axis horizontal, centre 1.30 m (as built). Listener on the stack axis (room diagonal) unless marked 45 deg (along a side wall).')
ZC = HORN_H - 0.41; FQ = [200, 250, 315, 400]
POS = [('lying 1.5 m', 1.5, 0.3, 0), ('seated 1.5 m', 1.5, 0.9, 0), ('standing 1.5 m', 1.5, 1.6, 0), ('lying mid-room 3.19 m', 3.19, 0.3, 0),
       ('seated mid-room', 3.19, 0.9, 0), ('standing mid-room', 3.19, 1.6, 0), ('lying 1.5 m, 45 deg to the side', 1.5, 0.3, 45),
       ('standing 3 m, 45 deg to the side', 3.0, 1.6, 45)]
built = OPT['as built: two 12-inch pistons, flat baffle']; out['listeners'] = dict(f_Hz=FQ, positions=[p[0] for p in POS], rows={})
print('    angles below the low-mid axis: ' + ', '.join(f'{n} {np.degrees(np.arctan2(ZC-h, D)):.0f} deg' for n, D, h, a in POS[:6]))
print('    as built, level re its own axis at ' + '/'.join(map(str, FQ)) + ' Hz:')
for n, D, h, az in POS:
    el = np.degrees(np.arctan2(h - ZC, D)); print(f'      {n:34s} ' + ' / '.join(f'{float(built.att(f, az, el)):+5.2f}' for f in FQ))
for n, o in OPT.items():
    if o is built: continue
    print(f'    {n}')
    out['listeners']['rows'][n] = {}
    for pn, D, h, az in POS:
        el = np.degrees(np.arctan2(h - ZC, D)); dl = [float(o.att(f, az, el) - built.att(f, az, el)) for f in FQ]
        out['listeners']['rows'][n][pn] = dl; print(f'      {pn:34s} ' + ' / '.join(f'{v:+5.2f}' for v in dl))
print('    same, but with the waveguide mouth centre dropped to the box centre 1.185 m (0.40 m mouth in a 0.42 m box) - second variable, shown separately:')
o = OPT['waveguide per driver 0.33x0.40, flat wavefront (most directive)']; out['listeners']['mouth_at_box_centre'] = {}
for pn, D, h, az in POS[:6]:
    dl = [float(o.att(f, az, np.degrees(np.arctan2(h - 1.185, D))) - built.att(f, az, np.degrees(np.arctan2(h - ZC, D)))) for f in FQ]
    out['listeners']['mouth_at_box_centre'][pn] = dl; print(f'      {pn:34s} ' + ' / '.join(f'{v:+5.2f}' for v in dl))
json.dump(out, open(os.path.join(HERE, 'analysis_results.json'), 'w'), indent=1)
