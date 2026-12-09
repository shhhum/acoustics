"""Independent re-derivation for the adversarial review of report 26 (tops vertical aiming). 2026-12-09.
Own code; shares only the digitised contour table (me464_directivity_digitised.json) and, for one cross-check,
the datasheet image itself. Everything printed is COMPUTED [S]; nothing is measured.
Run:  uv run --with numpy --with pillow python3 review_calc.py > review_calc_out.txt
"""
import json, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, '..')
DIG = json.load(open(os.path.join(UP, 'me464_directivity_digitised.json')))['contours_deg_off_axis']['vertical']
CH = json.load(open(os.path.join(UP, 'chart_data.json')))
c = 343.0

# ---------- A. own spot-check of the digitisation (dark-red edge = -12 dB contour) ----------
print('A. Own pixel read of the -12 dB edge (dark red -> orange) in the vertical map; specialist value in brackets')
try:
    from PIL import Image
    a = np.asarray(Image.open(os.path.join(UP, 'source', 'me464_vertical_map_from_datasheet.png')).convert('RGB')).astype(int)
    def edge(f):
        x = int(round(101.25 + 211.25 * math.log10(f / 1000))); res = []
        for dx in (-1, 0, 1):
            col = a[:, x + dx]; dark = (col[:, 0] < 200) & (col[:, 0] > 90) & (col[:, 1] < 40) & (col[:, 2] < 40)
            yc = int(round(14.5 + 89)); y1 = yc
            while dark[y1 - 1]: y1 -= 1
            y2 = yc
            while dark[y2 + 1]: y2 += 1
            res.append((y2 - y1 + 1) * 360 / 178 / 2)
        return float(np.median(res))
    for f in (630, 1000, 2000, 4000, 8000, 12500, 16000):
        print(f'   {f:6d} Hz: half-width {edge(f):5.1f} deg  [{DIG[str(f)]["-12"]["mean"]}]')
except Exception as e:
    print('   image check skipped:', e)

# ---------- B. geometry numbers ----------
print('\nB. Geometry')
HS = 1.71
for p, h in (('lying', 0.3), ('seated', 0.9), ('standing', 1.6)):
    print(f'   {p:8s} angle below horizontal at 1.5/3/6 m:', [round(math.degrees(math.atan((HS - h) / d)), 1) for d in (1.5, 3, 6)])
for t in (7.5, 10, 12.5, 13.1, 15):
    print(f'   tilt {t:4.1f}: axis meets 0.9 m at {(HS-0.9)/math.tan(math.radians(t)):.2f} m, 0.3 m at {(HS-0.3)/math.tan(math.radians(t)):.2f} m, floor at {HS/math.tan(math.radians(t)):.2f} m')
W, D = 6.24, 5.81
for inset, lab in ((0.55, 'acoustic centre assumed by model (0.55 m from both walls)'), (0.76, 'mouth plane centre if a 0.705 x 0.72 m box is pushed into the corner at 45 deg')):
    dc = math.hypot(W / 2 - inset, D / 2 - inset); dfar = math.hypot(W - 0.55 - inset, D - 0.55 - inset); dcorner = math.hypot(W - inset, D - inset)
    print(f'   {lab}: room centre {dc:.2f} m, opposite rear stack {dfar:.2f} m, far corner {dcorner:.2f} m, soffit lip {max(0,(1.0-inset))*2**.5:.2f} m ahead')
print('   box in corner at 45 deg: back face (0.705 wide) touches walls with its centre %.2f m up the diagonal; front face %.2f m up the diagonal = %.2f m from each wall' % (0.705/2, 0.705/2+0.72, (0.705/2+0.72)/2**.5))
print('   aim "0.9 m at room centre" (README Addendum 4) from 1.71 m needs %.1f deg down' % math.degrees(math.atan((HS-0.9)/math.hypot(W/2-0.55, D/2-0.55))))
print('   true stack height 0.975 + 0.42 + 0.58 = %.3f m (report uses 2.00)' % (0.975+0.42+0.58))
for t in (5, 10, 15):
    r = math.radians(t); rise = 0.58 * math.cos(r) + 0.72 * math.sin(r) - 0.58
    print(f'   wedge {t:2d} deg under 0.58 x 0.72 box: top-rear edge rises {rise*1000:4.0f} mm -> {2.0+rise:.3f} m (from 2.00) / {1.975+rise:.3f} m (from 1.975); soffit 2.13')
print('   raked-baffle fit with DATASHEET driver size (DCX464 152 dia x 78 deep), horn 460 deep, box inner half-height (580-36)/2 = 272 mm:')
for t in (10, 15, 20):
    r = math.radians(t); need = (0.46 + 0.078) * math.sin(r) + 0.076 * math.cos(r)
    print(f'      {t} deg: driver top corner {need*1000:4.0f} mm above horn centre line (have 272); mouth top/bottom offset {505*math.sin(r):.0f} mm; mouth vertical extent {505*math.cos(r):.0f} mm')

# ---------- C. own side-section model ----------
FR = {500: [400, 500, 630], 1000: [800, 1000, 1250], 2000: [1600, 2000, 2500], 4000: [3150, 4000, 5000], 8000: [6300, 8000, 10000], 16000: [12500, 16000, 19000]}
B = list(FR); AWT = np.array([-3.2, 0.0, 1.2, 1.0, -1.1, -6.6]); Wt = 10 ** (AWT / 10); Wt /= Wt.sum()
AIRDB = np.array([0.002, 0.005, 0.01, 0.03, 0.10, 0.30])

def lobe(f, th, kind='gauss', scale=1.0, a6=None):
    """dB at th deg off axis. Outer contours from the digitised table (optionally scaled), inner shape assumed."""
    row = DIG[str(f)]; pts = [(0.0, 0.0)]
    for L in (-12, -18, -24, -30, -36):
        v = row[str(L)]['mean'] * scale
        if row[str(L)]['mean'] >= 179 or v <= pts[-1][0]: break
        pts.append((v, float(L)))
    th = np.abs(np.asarray(th, float))
    if len(pts) == 1: return np.zeros_like(th)
    xs, ys = zip(*pts); out = np.interp(th, xs, ys); a12 = xs[1]; inside = th < a12
    if kind == 'gauss': return np.where(inside, -12 * (th / a12) ** 2, out)
    # 'nominal': -6 dB at +/-a6 (published nominal half angle) but never wider than the digitised lobe; straight line -6 -> -12
    h6 = min(a6, a12 / 2 ** .5)
    return np.where(th < h6, -6 * (th / h6) ** 2, np.where(inside, -6 - 6 * (th - h6) / (a12 - h6), out))

def gain(b, th, **kw):
    return np.mean([10 ** (lobe(f, th, **kw) / 10) for f in FR[b]], axis=0)

def run(tilt, ears, dist, hs=HS, xlip=0.636, Rf=0.9, Rs=0.8, Rc=0.5, Hs=2.13, Hc=2.84, **kw):
    """returns dict posture -> dict(parts energy [band, n])  tilt in deg DOWN (positive = down)"""
    out = {}
    for p, h in ears.items():
        parts = {}
        for name, zi, R in (('direct', h, 1.0), ('floor', -h, Rf), ('soffit', 2 * Hs - h, Rs), ('slab', 2 * Hc - h, Rc)):
            r = np.maximum(np.hypot(dist, zi - hs), 0.35); ang = np.degrees(np.arctan2(zi - hs, dist)) + tilt
            ok = np.ones(len(dist), bool)
            if name == 'soffit': ok = dist * (Hs - hs) / ((Hs - hs) + (Hs - h)) <= xlip
            if name == 'slab': ok = dist * (Hc - hs) / ((Hc - hs) + (Hc - h)) > xlip
            parts[name] = np.array([gain(b, ang, **kw) * 10 ** (-AIRDB[i] * r / 10) / r ** 2 * R * ok for i, b in enumerate(B)])
        out[p] = parts
    return out

def bbA(E): return 10 * np.log10(np.tensordot(Wt, E, axes=1))
EARS = {'lying': 0.3, 'seated': 0.9, 'standing': 1.6}
DIST = np.round(np.arange(1.5, 6.0001, 0.25), 2)

def summary(tilt, ears=EARS, **kw):
    F = run(tilt, ears, DIST, **kw); L = {}; S = {}
    for p in ears:
        T = sum(F[p].values()); L[p] = bbA(T); d = 10 * np.log10(F[p]['direct'])
        treb = (d[4] + d[5]) / 2 - (d[1] + d[2]) / 2
        r = np.hypot(DIST, ears[p] - HS); airtreb = -((AIRDB[4] + AIRDB[5]) / 2 - (AIRDB[1] + AIRDB[2]) / 2) * r     # what air alone does
        so = F[p]['soffit']; has = so[2] > 0
        S[p] = dict(mean=10 * np.log10(np.mean(10 ** (L[p] / 10))), L15=L[p][0], L60=L[p][-1], rng=L[p].max() - L[p].min(),
                    treb=treb.mean(), treb15=treb[0], treb_dir_only=(treb - airtreb).mean(),
                    soff=float(np.mean((bbA(so + 1e-15) - bbA(F[p]['direct']))[has])) if has.any() else float('nan'),
                    soff_reach=float(DIST[has].max()) if has.any() else 0.0,
                    d_up=float(np.mean(bbA(F[p]['direct']) - bbA(so + F[p]['slab'] + 1e-15))),
                    floor=float(np.mean(bbA(F[p]['floor']) - bbA(F[p]['direct']))))
    A = np.array([L[p] for p in ears]); gap = A.max(0) - A.min(0)
    return dict(std=A.std(), gap15=gap[0], gapmax=gap.max(), gap_beyond3=gap[DIST > 3.0].max(), post=S)

def show(title, **kw):
    print(f'\n{title}')
    print('   tilt  std   gap@1.5 gap>3m | mean L/S/St            | L 1.5m L/S/St         | treble mean L/S/St (incl. air) | lying treble@1.5 | soffit re direct lying (reach m) | D/up lying,standing | floor re direct L/St')
    res = {}
    for t in (0, 5, 7.5, 10, 12.5, 15, 20):
        s = summary(t, **kw); q = s['post']; res[t] = s
        print(f'   {t:4.1f} {s["std"]:5.2f} {s["gap15"]:6.1f} {s["gap_beyond3"]:6.1f}  | ' + ' / '.join(f'{q[p]["mean"]:6.1f}' for p in q) + ' | ' + ' / '.join(f'{q[p]["L15"]:6.1f}' for p in q)
              + ' | ' + ' / '.join(f'{q[p]["treb"]:5.1f}' for p in q) + f'           | {q["lying"]["treb15"]:6.1f}           | {q["lying"]["soff"]:6.1f} ({q["lying"]["soff_reach"]:.2f})'
              + f'                 | {q["lying"]["d_up"]:5.1f} {q["standing"]["d_up"]:5.1f}       | {q["lying"]["floor"]:5.1f} {q["standing"]["floor"]:5.1f}')
    return res

base = show('C1. BASELINE as the specialist: gauss lobe inside the digitised -12 dB contour, source point 0.55 m from walls (soffit lip 0.64 m ahead)')
b0, b10, b15 = base[0], base[10], base[15]
print('\n   Headline deltas, 10 deg down minus 0 deg (my model):')
for p in EARS:
    print(f'     {p:8s}: zone-mean level {b10["post"][p]["mean"]-b0["post"][p]["mean"]:+.2f} dB, level at 1.5 m {b10["post"][p]["L15"]-b0["post"][p]["L15"]:+.2f} dB, level at 6 m {b10["post"][p]["L60"]-b0["post"][p]["L60"]:+.2f} dB, '
          f'treble zone-mean {b10["post"][p]["treb"]-b0["post"][p]["treb"]:+.2f} dB, treble at 1.5 m {b10["post"][p]["treb15"]-b0["post"][p]["treb15"]:+.2f} dB, D/up {b10["post"][p]["d_up"]-b0["post"][p]["d_up"]:+.2f} dB')
print('   "Front-to-back": level(1.5 m) - level(6.0 m) versus max-min inside the zone:')
for t in (0, 10, 15, 20):
    print(f'     tilt {t:2d}: ' + '; '.join(f'{p} 1.5->6.0 = {base[t]["post"][p]["L15"]-base[t]["post"][p]["L60"]:.1f}, max-min = {base[t]["post"][p]["rng"]:.1f}' for p in EARS))
print('   Treble balance with the air-absorption part removed (directivity only), zone mean, lying/seated/standing:')
for t in (0, 10, 15, 20):
    print(f'     tilt {t:2d}: ' + ' / '.join(f'{base[t]["post"][p]["treb_dir_only"]:5.2f}' for p in EARS) + f'   (air alone gives {base[t]["post"]["standing"]["treb"]-base[t]["post"]["standing"]["treb_dir_only"]:.2f} dB standing)')
print('   +/-2.5 deg around 10: max change of any headline number:')
for t in (7.5, 12.5):
    d = [abs(base[t]['post'][p][k] - b10['post'][p][k]) for p in EARS for k in ('mean', 'treb', 'L15', 'treb15', 'd_up')] + [abs(base[t]['gap15'] - b10['gap15']), abs(base[t]['post']['lying']['soff'] - b10['post']['lying']['soff'])]
    print(f'     tilt {t}: max |delta| = {max(d):.2f} dB (posture gap {base[t]["gap15"]-b10["gap15"]:+.2f}, lying soffit {base[t]["post"]["lying"]["soff"]-b10["post"]["lying"]["soff"]:+.2f}, lying 1.5 m level {base[t]["post"]["lying"]["L15"]-b10["post"]["lying"]["L15"]:+.2f})')

print('\n   Share of power above horizontal (axisymmetric lobe from the vertical cut only - cruder than the specialist; check of order of magnitude):')
th = np.radians(np.arange(0.25, 180, 0.5)); ph = np.radians(np.arange(0.25, 360, 0.5)); TH, PH = np.meshgrid(th, ph, indexing='ij')
for b in (500, 2000):
    g = gain(b, np.degrees(TH)); s = []
    for t in (0, 10, 15, 20):
        # axis tilted down by t: world z of direction = -sin t cos(TH) + cos t sin(TH) sin(PH)
        z = -math.sin(math.radians(t)) * np.cos(TH) + math.cos(math.radians(t)) * np.sin(TH) * np.sin(PH); w = g * np.sin(TH)
        s.append(f'{t} deg: {100*w[z>0].sum()/w.sum():.0f} %')
    print(f'     {b} Hz band:', ', '.join(s))

show('C2. Lobe per PUBLISHED nominal vertical 55 deg (-6 dB at +/-27.5), digitised contours outside', kind='nominal', a6=27.5)
show('C3. Lobe per web-page nominal vertical 60 deg (-6 dB at +/-30)', kind='nominal', a6=30.0)
show('C4. Digitised contours 3 deg narrower (x0.94)', scale=0.94)
show('C5. Digitised contours 3 deg wider (x1.06)', scale=1.06)
show('C6. Geometry: mouth plane as the origin -> soffit lip only 0.34 m ahead', xlip=0.34)
show('C7. Lying ear 0.12 m (head on a thin mat) instead of 0.3 m', ears={'lying': 0.12, 'seated': 0.9, 'standing': 1.6})
show('C8. Soffit underside absorbent (R = 0.2)', Rs=0.2)

# ---------- D. floor comb, Maekawa, exposure ----------
print('\nD. Floor comb at 3 m (first null = c / (2 * path difference)); reflection point distance in front of the ear')
for h in (0.1, 0.2, 0.3, 0.9, 1.6):
    d = 3.0; delta = math.hypot(d, h + HS) - math.hypot(d, h - HS)
    print(f'   ear {h:.1f} m: path difference {delta*100:5.1f} cm ({delta/c*1000:.2f} ms), first null {c/(2*delta):5.0f} Hz, repeats {c/delta:5.0f} Hz; floor is hit {d*h/(h+HS):.2f} m in front of the ear')
print('   Maekawa 10log10(3+20N), N = 2*detour/wavelength, one head 0.6 m ahead (1.75 m top) of a 1.6 m ear at 4 m:')
for hs in (1.71, 1.29):
    det = math.hypot(4 - 0.6, 1.75 - hs) + math.hypot(0.6, 0.15) - math.hypot(4, hs - 1.6)
    print(f'     horn at {hs}: sight line passes {100*(1.75-(1.6+(hs-1.6)*0.6/4)):.0f} cm below the head top; detour {det*1000:.1f} mm; ' + ', '.join(f'{f} Hz {10*math.log10(3+20*2*det*f/c):.1f} dB' for f in (2000, 8000)))
F = run(10, {'standing': 1.6}, np.array([0.75, 1.0, 1.5, 2.0])); Ls = bbA(sum(F['standing'].values()))
print('   Exposure near the stack, standing ear, 10 deg down, dB re 1 m on axis at 0.75/1.0/1.5/2.0 m:', np.round(Ls, 1), '; zone mean standing %.1f' % b10['post']['standing']['mean'])
print('   -> relative to the standing zone mean, a person at 1.0 m gets %+.1f dB, at 1.5 m %+.1f dB (horn band only, model)' % (Ls[1] - b10['post']['standing']['mean'], Ls[2] - b10['post']['standing']['mean']))
F0 = run(0, {'standing': 1.6}, np.array([1.0, 1.5])); print('   same at 0 deg tilt:', np.round(bbA(sum(F0['standing'].values())), 1), '(tilt does not change near-field exposure)')

# ---------- E. chart JSON against the report text ----------
print('\nE. chart_data.json consistency')
txt = open(os.path.join(UP, 'chart_data.json')).read()
print('   bytes', len(txt), '| NaN/Infinity tokens:', txt.count('NaN'), txt.count('Infinity'))
print('   tilts', CH['tilts'], '| grid shape 2k:', np.array(CH['grids']['-10']['2k']).shape, '= heights x distances', (len(CH['height_grid_m']), len(CH['dist_grid_m'])))
rep = {0: (2.37, 8.4, (-12.0, -10.5, -8.9), (-2.9, -1.6, -0.7), -6.5, (7.8, 10.3)), -5: (2.34, 7.4, (-11.3, -9.9, -8.9), (-2.2, -1.2, -0.8), -5.5, (10.0, 11.5)),
       -10: (2.36, 6.1, (-10.5, -9.4, -9.1), (-1.7, -0.9, -1.0), -4.3, (11.9, 12.5)), -15: (2.45, 4.5, (-9.9, -9.1, -9.4), (-1.3, -0.9, -1.3), -3.2, (13.4, 13.1)),
       -20: (2.58, 2.8, (-9.4, -8.9, -9.8), (-1.1, -1.0, -1.9), -2.3, (14.4, 13.5)), -25: (2.75, 2.4, (-9.1, -8.9, -10.3), (-1.1, -1.3, -2.6), -1.7, (15.2, 13.5))}
bad = 0
for s in CH['summary']:
    r = rep[s['tilt']]; P = ('lying', 'seated', 'standing')
    got = (s['std_zone_dB'], s['posture_diff_max_dB'], tuple(s['mean_level_dB'][p] for p in P), tuple(s['treble_8-16k_re_1-2k_mean_dB'][p] for p in P),
           s['treble_worst_spot_dB']['lying'], (s['direct_over_ceiling_bounces_dB']['lying'], s['direct_over_ceiling_bounces_dB']['standing']))
    if got != r: bad += 1; print('   MISMATCH tilt', s['tilt'], got, r)
print('   section-3 table rows that differ between report text and chart JSON:', bad)
ld = CH['line_dist_m']; rows = {'lying': [-11.3, -9.7, -9.1, -9.4, -10.8, -12.1, -13.3], 'seated': [-5.7, -5.9, -6.8, -9.2, -10.9, -12.3, -13.5], 'standing': [0.0, -3.7, -6.1, -9.4, -11.3, -12.7, -13.9]}
for p, v in rows.items():
    got = [CH['lines_total']['-10'][p][ld.index(d)] for d in (1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0)]
    print(f'   level-vs-distance {p:8s} report {v} chart {got} ->', 'OK' if got == v else 'MISMATCH')
mine = run(10, EARS, np.array([1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0]))
for p in EARS: print(f'   my model     {p:8s}', np.round(bbA(sum(mine[p].values())), 1))
print('   chart geometry: far stack at', CH['geometry']['far_corner_stack_from_x_m'], 'm (I get 6.97 m); cross beam', CH['geometry']['cross_beam']['from_x_m'], '-', CH['geometry']['cross_beam']['to_x_m'],
      'm (along the true aim line, az %.1f deg: %.2f - %.2f m)' % (math.degrees(math.atan2(D/2-0.55, W/2-0.55)), (3.37-0.55)/math.sin(math.atan2(D/2-0.55, W/2-0.55)), (3.65-0.55)/math.sin(math.atan2(D/2-0.55, W/2-0.55))))
print('   chart front_to_back_dB lying at 0/-10:', CH['summary'][0]['front_to_back_dB']['lying'], CH['summary'][2]['front_to_back_dB']['lying'], '(this is max-min in the zone, see C1)')
