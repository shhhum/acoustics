"""Review check 2 (report 37): independent re-derivation of the hand-over numbers in reports 34 and 36, and the
places where the three reports use different inputs for the same quantity.  Own code (numpy + math only); nothing
imported from followup5 except, at the end, loading/horn1d.molloy_di to show an internal inconsistency.
[C] computed, nothing measured.   python3 handover_check.py > handover_check_out.txt"""
import os, sys, json, math, numpy as np
C = 343.0; out = {}
def j1(z):  # Bessel J1 by its integral
    t = (np.arange(4000) + 0.5) * math.pi / 4000; return float(np.mean(np.cos(t - z * np.sin(t))))
def pair_pattern(f, th_deg, d, a=None):
    s = math.sin(math.radians(th_deg)); v = abs(math.cos(math.pi * f * d * s / C))
    if a:
        z = 2 * math.pi * f / C * a * s; v *= 1.0 if z < 1e-6 else abs(2 * j1(z) / z)
    return v
def bw6(f, d, a=None, single=False):
    for th in np.arange(0, 90.01, 0.1):
        v = pair_pattern(f, th, 0.0 if single else d, a)
        if v < 0.5: return 2 * th
    return 180.0
def null(f, d):
    s = C / f / (2 * d); return None if s > 1 else math.degrees(math.asin(s))
FS = [400, 500, 600, 630, 700, 800, 1000]; a12 = math.sqrt(531e-4 / math.pi)
print('1. HORIZONTAL BEAM OF THE SIDE-BY-SIDE 12-INCH PAIR (-6 dB full width, deg) and first null (deg off axis)')
print('   f Hz | point sources 0.33 m (report 34: 120/88/71/-/59/51/41) | pistons 0.335 m in a wall (report 36: 109/82/-/62/-/48/38) | ONE piston only | null 0.33 m')
out['pair'] = []
for f in FS:
    r = dict(f=f, points=round(bw6(f, 0.33), 0), pistons=round(bw6(f, 0.335, a12), 0), single=round(bw6(f, 0, a12, single=True), 0), null=null(f, 0.33))
    out['pair'].append(r); print(f'   {f:5d} | {r["points"]:5.0f} | {r["pistons"]:5.0f} | {r["single"]:5.0f} | ' + ('none' if r['null'] is None else f'{r["null"]:.0f}'))
print('   -> both reports reproduce; they differ by 6-11 deg only because one uses point sources and the other pistons.')
print('   -> at 500 Hz the pair is 82-88 deg wide = the same as the horn\'s nominal 80 deg.  The pair is NOT narrower than the horn until above ~500 Hz.')

print('\n2. VERTICAL CROSSOVER LOBE, LR24, aligned for a seated listener at 3 m (level at the crossover frequency re perfect sum, dB)')
def lobe(fc, dist, ear, d, hh=1.71, ref=(3.0, 0.9)):
    g = lambda D, h: math.hypot(D, hh - d - h) - math.hypot(D, hh - h)
    dp = g(dist, ear) - g(*ref); return 20 * math.log10(max(abs(math.cos(math.pi * fc * dp / C)), 1e-3))
print('   crossover | lying 1.5 m, d 0.41 (report 36: -1.9/-2.5/-3.2/-5.5/-10.9/-30) | d 0.45 (spacing used in reports 20 and 34) | d 0.31 small horn')
out['lobe'] = []
for fc in (400, 450, 500, 630, 800, 1000):
    r = dict(fc=fc, d041=round(lobe(fc, 1.5, 0.3, 0.41), 1), d045=round(lobe(fc, 1.5, 0.3, 0.45), 1), d031=round(lobe(fc, 1.5, 0.3, 0.31), 1))
    out['lobe'].append(r); print(f'   {fc:5d} | {r["d041"]:6.1f} | {r["d045"]:6.1f} | {r["d031"]:6.1f}')
print('   far-field first null at 400 Hz: d 0.41 m ->', null(400, 0.41), '(none: lambda/2d > 1);  d 0.45 m ->', round(null(400, 0.45), 1), 'deg (report 20: 72.3)')
print('   -> report 34\'s "cancellation at 71 deg with the ME464" and report 36\'s "no cancellation angle" are the same physics with 0.45 vs 0.41 m spacing.')

print('\n3. "PATTERN CONTROL DOWN TO" FOR THE ME464: one rule, three answers in three reports')
for lab, K, ang, w in (('report 34: 80 deg, flange 0.575 m, K 25000', 25000, 80, 0.575), ('report 35 / 20: 70 deg, flange 0.575 m, K 25000', 25000, 70, 0.575),
                       ('report 36: 80 deg, aperture 0.538 m, K 25300', 25300, 80, 0.538)):
    print(f'   {lab}: horizontal {K/(ang*w):.0f} Hz')
for lab, K, ang, h in (('report 34: 60 deg, 0.505 m', 25000, 60, 0.505), ('report 35: 55 deg, 0.505 m', 25000, 55, 0.505), ('report 36: 60 deg, 0.470 m', 25300, 60, 0.470)):
    print(f'   {lab}: vertical {K/(ang*h):.0f} Hz')
print('   -> say "about 550-620 Hz horizontally and 800-900 Hz vertically"; the spread is the uncertainty of the rule\'s inputs.')
print('   custom horn 90 deg: 0.66 m mouth ->', round(25000 / (90 * 0.66)), 'Hz (report 34: 421);  0.70 m ->', round(25300 / (90 * 0.70)), 'Hz (report 36: ~400)')

print('\n4. ME464 DIRECTIVITY INDEX AT THE CROSSOVER: report 36 uses two different values in its own two calculations')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'loading'))
import horn1d as H
for f in (400, 450, 500, 630):
    rh, rv = max(80, 25300 / (0.538 * f)), max(60, 25300 / (0.470 * f)); di_load = float(H.molloy_di(min(rh, 180), min(rv, 180)))
    print(f'   {f} Hz: loading.py (excursion margins) assumes beam {min(rh,180):.0f} x {min(rv,180):.0f} deg -> DI {di_load:.1f} dB;  handover table (digitised map) gives DI ' + {400: '3.0', 450: '~3.5', 500: '5.3', 630: '7.5'}[f] + ' dB')
print('   -> the excursion margins at 400-450 Hz assume the horn is about 2 dB more directional than the same report\'s hand-over table says.')
print('      Consequence is quantified in loading_check.py (b): against the B&C response curve the 400 Hz margin is about 3.5 dB lower than printed.')
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'handover_check.json'), 'w'), indent=1)
