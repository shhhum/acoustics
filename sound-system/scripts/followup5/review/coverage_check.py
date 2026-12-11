"""Review check 3 (report 37): the coverage study (report 35).
 A. controls: followup4/aiming/control.py re-run; hmodel baseline numbers re-run (70x55 sd 2.14, 90x60 sd 1.87).
 B. report 35 took B&C's SUPERSEDED 70 x 55 as "the ME464".  B&C's current figure is 80 x 60 (revised 20/10/20).
    Does 80 x 60 fit the digitised -12 dB contour equally well with a slightly rounder lobe?  What does the room model
    say for that horn?
 C. independent re-derivation with own code (direct sound only, own geometry, no image sources, no bands):
    does "wider horizontal = more even" appear, and how big is 70 -> 90 deg?
 D. ME464 turned on its side (60 x 80) - an option nobody listed.
hmodel.py is imported READ-ONLY (no side effects); validate_me464.py is not imported (it rewrites validate.json).
[C] computed; nothing measured.   python3 coverage_check.py > coverage_check_out.txt"""
import os, sys, json, math, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); COV = os.path.join(HERE, '..', 'coverage'); AIM = os.path.join(HERE, '..', '..', 'followup4', 'aiming')
sys.path.insert(0, COV); import hmodel as Hm
out = {}
print('A. CONTROLS')
r = subprocess.run([sys.executable, 'control.py'], cwd=AIM, capture_output=True, text=True); print('   followup4/aiming/control.py:', r.stdout.strip().splitlines()[-2].strip(), '|', r.stdout.strip().splitlines()[-1].strip())
TILTS = [0, -5, -10, -15, -20, -25]
def best(horn, toe=45.0):
    rs = [(Hm.metrics(Hm.Field(horn, toe, t)), t) for t in TILTS]; m, t = min(rs, key=lambda q: q[0]['sd']); return m, t
base = {}
for a, b in ((70, 55), (80, 60), (90, 60)):
    m, t = best(Hm.Horn(a, b)); base[(a, b)] = m; print(f'   hmodel {a}x{b} p 1.3, toe 45, best tilt {t}: sd {m["sd"]:.2f} dB, quiet tenth {m["p10"]:.1f} dB   (report 35: 2.14 / 1.99 / 1.87)')
ok = abs(base[(70, 55)]['sd'] - 2.14) < 0.006 and abs(base[(90, 60)]['sd'] - 1.87) < 0.006; print('   CONTROL', 'OK' if ok else 'FAILED')

print('\nB. WHICH HORN IS "THE ME464" IN THE MODEL?  fit to the digitised B&C contours (rms dB; -12 dB contour only / all contours)')
DIG = json.load(open(os.path.join(AIM, 'me464_directivity_digitised.json')))['contours_deg_off_axis']
FREQS = [500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000]
def rms(h, levels=(-12, -18, -24)):
    e = []
    for plane in ('horizontal', 'vertical'):
        for f in FREQS:
            for L in levels:
                a = DIG[plane][str(f)][str(L)]['mean']
                if a >= 179: continue
                e.append(float(h.att(f, a, 0.0) if plane == 'horizontal' else h.att(f, 0.0, a)) - L)
    return float(np.sqrt(np.mean(np.square(e))))
out['fit'] = []
for a, b, p in ((70, 55, 1.3), (80, 60, 1.3), (80, 60, 1.5), (80, 60, 1.6), (80, 60, 1.7), (80, 60, 1.8), (80, 60, 2.0), (66, 58, 1.3), (60, 52, 1.2)):
    h = Hm.Horn(a, b, p=p); m, t = best(h)
    row = dict(ah=a, av=b, p=p, rms12=round(rms(h, (-12,)), 2), rms_all=round(rms(h), 2), sd=round(m['sd'], 2), p10=round(m['p10'], 1), tilt=t)
    out['fit'].append(row); print(f'   {a} x {b}, p {p}: -12 dB only {row["rms12"]:.2f} / all {row["rms_all"]:.2f} dB | room sd {row["sd"]:.2f} dB, quiet tenth {row["p10"]:.1f} dB (best tilt {t})')
print('   reading: see report 37 section 3.')
print('   same lobe exponent for a hypothetical 90 x 60 (so the comparison is like for like):')
out['like'] = []
for p in (1.3, 1.6, 1.7, 2.0):
    m7, _ = best(Hm.Horn(70, 55, p=p)); m8, _ = best(Hm.Horn(80, 60, p=p)); m9, _ = best(Hm.Horn(90, 60, p=p))
    out['like'].append(dict(p=p, sd70=m7['sd'], sd80=m8['sd'], sd90=m9['sd'], p10_70=m7['p10'], p10_80=m8['p10'], p10_90=m9['p10']))
    print(f'   p {p}: sd 70x55 {m7["sd"]:.2f} / 80x60 {m8["sd"]:.2f} / 90x60 {m9["sd"]:.2f} dB;  90x60 minus 80x60: sd {m9["sd"]-m8["sd"]:+.2f} dB, quiet tenth {m9["p10"]-m8["p10"]:+.1f} dB')

print('\nC. INDEPENDENT MODEL (own code): two corner tops toed in 45 deg, direct sound only, one frequency-independent lobe,')
print('   energy sum of the two tops, ears 0.3/0.9/1.6 m, floor >= 0.3 m from walls and >= 1.0 m from a stack, tilt 10 deg down')
W, D, hs, inset = 6.24, 5.81, 1.70, 0.76
xs = np.arange(0.3, W - 0.3 + 1e-9, 0.2); ys = np.arange(0.3, D - 0.3 + 1e-9, 0.2); X, Y = np.meshgrid(xs, ys)
def level(ah, av, p, tilt=10.0, toe=45.0):
    tot = []
    for z in (0.3, 0.9, 1.6):
        E = 0
        for sx, sgn in ((inset, 1), (W - inset, -1)):
            dx, dy, dz = X - sx, Y - inset, z - hs
            ax = np.array([sgn * math.sin(math.radians(toe)) * math.cos(math.radians(tilt)), math.cos(math.radians(toe)) * math.cos(math.radians(tilt)), -math.sin(math.radians(tilt))])
            r = np.sqrt(dx ** 2 + dy ** 2 + dz ** 2)
            # horn frame: forward = ax, side = horizontal unit vector perpendicular to the axis, up = side x forward
            side = np.array([ax[1], -ax[0], 0.0]); side /= np.linalg.norm(side); up = np.cross(side, ax)
            f_ = dx * ax[0] + dy * ax[1] + dz * ax[2]; s_ = dx * side[0] + dy * side[1]; u_ = dx * up[0] + dy * up[1] + dz * up[2]
            az = np.degrees(np.arctan2(s_, f_)); el = np.degrees(np.arctan2(u_, np.hypot(f_, s_)))
            att = np.maximum(-30.0, -6.0 * ((az / (ah / 2)) ** 2 + (el / (av / 2)) ** 2) ** (p / 2))
            E = E + 10 ** (att / 10) / r ** 2
        keep = (np.minimum(np.hypot(X - inset, Y - inset), np.hypot(X - (W - inset), Y - inset)) >= 1.0)
        tot.append(10 * np.log10(E[keep]))
    v = np.concatenate(tot); return float(np.std(v)), float(np.percentile(v, 10))
out['indep'] = []
for p in (1.3, 1.7):
    print(f'   lobe exponent p {p}:  H angle -> sd dB (quiet-tenth level dB re 1 m on axis)')
    line = []
    for ah, av in ((50, 40), (60, 40), (70, 55), (80, 60), (90, 60), (100, 50), (120, 60), (60, 80)):
        sd, p10 = level(ah, av, p); out['indep'].append(dict(p=p, ah=ah, av=av, sd=round(sd, 2), p10=round(p10, 1))); line.append(f'{ah}x{av}: {sd:.2f} ({p10:.1f})')
    print('      ' + ' | '.join(line))
i = {(r['p'], r['ah'], r['av']): r for r in out['indep']}
print(f'   90x60 minus 70x55 (p 1.3): sd {i[(1.3,90,60)]["sd"]-i[(1.3,70,55)]["sd"]:+.2f} dB, quiet tenth {i[(1.3,90,60)]["p10"]-i[(1.3,70,55)]["p10"]:+.1f} dB   (report 35 with reflections and bands: -0.27 dB, +1.3 dB)')
print(f'   90x60 minus 80x60 (p 1.7): sd {i[(1.7,90,60)]["sd"]-i[(1.7,80,60)]["sd"]:+.2f} dB, quiet tenth {i[(1.7,90,60)]["p10"]-i[(1.7,80,60)]["p10"]:+.1f} dB')

print('\nD. ME464 ON ITS SIDE (60 x 80 instead of 80 x 60; mouth 0.505 wide x 0.575 tall) - hmodel, toe 45, best tilt')
for lab, h in (('upright 80x60', Hm.Horn(80, 60, 0.575, 0.505, p=1.7)), ('on its side 60x80', Hm.Horn(60, 80, 0.505, 0.575, p=1.7))):
    m, t = best(h); out['side_' + lab.split()[0]] = dict(sd=m['sd'], p10=m['p10'], dwc=m['D_over_wallceil_abs'])
    print(f'   {lab}: sd {m["sd"]:.2f} dB, quiet tenth {m["p10"]:.1f} dB, direct/(wall+ceiling) {m["D_over_wallceil_abs"]:.1f} dB (tilt {t})')
print('   (the 0.575 m tall mouth would also need a 0.65 m tall box: stack height 2.07 m > 2.00 m limit)')
json.dump(out, open(os.path.join(HERE, 'coverage_check.json'), 'w'), indent=1)
