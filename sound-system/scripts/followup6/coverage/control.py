"""Controls for report 40 - run first:  python3 control.py > control_out.txt
 1. coverage baseline (report 35 / followup5/coverage): pooled sd of A-weighted level over the floor, toe 45, best tilt,
    for 70x55 / 80x60 / 90x60 on the ME464 mouth. Recorded 2.14 / 1.98 / 1.87 dB. Re-run here with the copied hmodel.py.
 2. report 26 control: the copied aim_model.py in 'keele' mode vs tops/coverage/model.py direct sound (recorded 0.0000 dB).
 3. report 36 beamwidth of the 12-inch pair with MY source model (lmsrc.py), spacing 0.335 m as report 36 used:
    recorded 109 / 93 / 82 / 62 / 48 deg horizontal at 400 / 450 / 500 / 630 / 800 Hz, 137 deg vertical at 1 kHz.
 4. report 36 crossover lobe (LR4, d = 0.41 m, aligned for a seated listener at 3 m): lying 1.5 m, recorded -1.9 / -2.5 / -3.2 dB
    at 400 / 450 / 500 Hz.
 5. internal: numerical line integral with a very large wavefront radius = analytic sinc; pattern of the 'rect' model
    at uniform phase vs the textbook -6 dB point of a uniform line (sin(theta) = 0.6034 lambda / w).
"""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tops', 'coverage'))          # read-only import of model.py
import hmodel as Hm, aim_model as A, model as M, lmsrc as S
from align import lr4_sum, dpath
ok = True
print('1. coverage baseline (hmodel.py copied unchanged from followup5/coverage), toe 45, tilts 0..-25')
for (ah, av), rec in (((70, 55), 2.14), ((80, 60), 1.98), ((90, 60), 1.87)):
    sds = {t: Hm.metrics(Hm.Field(Hm.Horn(ah, av), 45, t))['sd'] for t in (0, -5, -10, -15, -20, -25)}
    b = min(sds, key=sds.get); print(f'   {ah}x{av}: best tilt {b}, sd {sds[b]:.3f} dB (at -10: {sds[-10]:.3f}); recorded {rec:.2f} dB')
    ok &= abs(round(sds[b], 2) - rec) < 0.006
print('   -> ' + ('BASELINE REPRODUCES' if ok else 'BASELINE FAILED'))

print('2. report 26 control (aim_model.py copy, keele mode, vs tops/coverage/model.py direct sound)')
M.PATTERNS['70x55'] = ('horn', 70, 55); worst = 0
for tilt in (0, -10, -20):
    for h in (0.3, 0.9, 1.6):
        s = M.Source('FL', 1.71, '70x55', tilt); d = np.array([1.0, 2.0, 3.5, 5.0, 6.5]); x0, y0 = M.SRC_XY['FL']
        rec = np.column_stack([x0 + d * np.cos(s.az0), y0 + d * np.sin(s.az0), np.full(len(d), h)])
        E = M.band_energy([s], rec, direct_only=True)
        for bi, b in ((2, 500), (3, 1000), (4, 2000), (5, 4000), (6, 8000)):
            r = np.hypot(d, h - 1.71); th = np.degrees(np.arctan2(h - 1.71, d)) - tilt
            mine = 10 * np.log10(10 ** (A.keele_att(b, th, 55.0, M.HM) / 10) * 10 ** (-M.AIR[bi] * r / 10) / r ** 2)
            worst = max(worst, np.abs(mine - 10 * np.log10(E[bi])).max())
print(f'   max |aim_model - model.py| = {worst:.4f} dB; recorded 0.0000 dB -> ' + ('OK' if worst < 0.05 else 'FAILED')); ok &= worst < 0.05

print('3. report 36 pair beamwidth with lmsrc.py (pistons, spacing 0.335 m)')
p = S.Src('ctl', 'pistons', 2, 0.335)
got = [p.bw(f, 'H') for f in (400, 450, 500, 630, 800)]; rec = [109, 93, 82, 62, 48]
print('   H at 400/450/500/630/800 Hz: ' + ' / '.join(f'{g:.1f}' for g in got) + '   recorded ' + ' / '.join(map(str, rec)))
gv = p.bw(1000, 'V'); print(f'   V at 1 kHz: {gv:.1f}   recorded 137;  V at 400-800 Hz: {[p.bw(f, "V") for f in (400, 500, 630, 800)]} recorded 180')
c3 = max(abs(g - r) for g, r in zip(got, rec)) <= 1.0 and abs(gv - 137) <= 1.0; ok &= c3; print('   -> ' + ('OK (within 1 deg)' if c3 else 'FAILED'))
p2 = S.Src('ctl', 'pistons', 2, 0.35)
print('   (report 27 used "112 / 83 / 49 deg at 400 / 500 / 800"; with 0.35 m spacing I get ' + ' / '.join(f'{p2.bw(f, "H"):.0f}' for f in (400, 500, 800)) + ')')

print('4. report 36 crossover lobe, d 0.41 m, lying at 1.5 m')
got = [20 * np.log10(lr4_sum(fc, fc, dpath(1.5, 0.3, 0.41))) for fc in (400, 450, 500)]
print('   ' + ' / '.join(f'{g:+.2f}' for g in got) + ' dB   recorded -1.9 / -2.5 / -3.2')
c4 = max(abs(g - r) for g, r in zip(got, (-1.9, -2.5, -3.2))) < 0.06; ok &= c4; print('   -> ' + ('OK' if c4 else 'FAILED'))

print('5. internal checks of the aperture integral')
k = 2 * np.pi * 800 / S.C; u = np.linspace(0, 1, 101)
e = np.abs(S.line(k, 0.68, u, R=1e6) - S.line(k, 0.68, u)).max(); print(f'   numeric (R = 1e6 m) vs analytic sinc, 0.68 m at 800 Hz: max diff {e:.2e}')
r = S.Src('r', 'rect', 1, 0, 0.68, 0.40); th = np.degrees(np.arcsin(0.6034 * S.C / 800 / 0.68)) * 2
print(f'   uniform 0.68 m line at 800 Hz: -6 dB width {r.bw(800, "H"):.1f} deg, textbook {th:.1f} deg'); c5 = e < 1e-3 and abs(r.bw(800, 'H') - th) < 0.2; ok &= c5
print('   half-space DI of a point source in a baffle (must be 3.01 dB): %.2f' % S.Src('pt', 'points', 1).DI(200))
print('\nALL CONTROLS ' + ('PASS' if ok else 'FAIL')); sys.exit(0 if ok else 1)
