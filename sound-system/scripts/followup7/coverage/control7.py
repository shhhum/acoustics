"""Controls for report 44, run BEFORE any new result: python3 control7.py > control7_out.txt
 1. hmodel.py here is byte-identical to scripts/followup5/coverage/hmodel.py.
 2. Golden baseline reproduced (not just read): report 35 recorded 2.14 / 1.98 / 1.87 dB sd for 70x55 / 80x60 / 90x60
    at toe 45, best tilt, mouth 0.76 m from each wall (followup5 tables_out.txt, README Addendum 6).
 3. Report 35 toe-in row for 70x55 (20..60 deg, best tilt): 2.46 2.24 2.19 2.16 2.14 2.17 2.26 2.44.
 4. My own evaluate() / opening() / first_surface() (explicit source position) against hmodel.metrics /
    opening_level / power_budget at the study position.
 5. followup4/aiming/control.py (report 26 vertical tooling) still passes."""
import os, sys, subprocess, filecmp, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import hmodel as Hm, orient as O
ORIG = os.path.join(HERE, '..', '..', 'followup5', 'coverage', 'hmodel.py')
print('1. hmodel.py identical to followup5 original:', filecmp.cmp(os.path.join(HERE, 'hmodel.py'), ORIG, shallow=False))
assert filecmp.cmp(os.path.join(HERE, 'hmodel.py'), ORIG, shallow=False)

TILTS = [0, -5, -10, -15, -20, -25]
print('2. golden baseline, toe 45, best tilt, hmodel.Field + hmodel.metrics (study position 0.76 m, study floor)')
rec = {(70, 55): 2.14, (80, 60): 1.98, (90, 60): 1.87}; got = {}
for (ah, av), r in rec.items():
    sds = [Hm.metrics(Hm.Field(Hm.Horn(ah, av), 45, t))['sd'] for t in TILTS]
    got[(ah, av)] = min(sds)
    print(f'   {ah}x{av}: reproduced sd {min(sds):.4f} dB (best tilt {TILTS[int(np.argmin(sds))]}), recorded {r:.2f} dB')
    assert abs(round(min(sds), 2) - r) < 0.006, 'GOLDEN BASELINE FAILED'
print('   -> GOLDEN BASELINE REPRODUCES (2.14 / 1.98 / 1.87)')

print('3. report 35 toe-in row, 70x55, best tilt')
rec3 = {20: 2.46, 30: 2.24, 35: 2.19, 40: 2.16, 45: 2.14, 50: 2.17, 55: 2.26, 60: 2.44}; worst = 0
for toe, r in rec3.items():
    s = min(Hm.metrics(Hm.Field(Hm.Horn(70, 55), toe, t))['sd'] for t in TILTS); worst = max(worst, abs(s - r))
    print(f'   toe {toe}: reproduced {s:.3f}, recorded {r:.2f}')
assert worst < 0.006; print(f'   max difference {worst:.4f} dB (rounding) -> OK')

print('4. own evaluation with explicit position vs hmodel at the study position (70x55, toe 45, tilt -10)')
h = Hm.Horn(70, 55); F = Hm.Field(h, 45, -10); m0 = Hm.metrics(F)
pos = (O.ROOM.inset, O.ROOM.inset); m1, _ = O.evaluate(h, pos, O.ROOM.hs, 45, -10, O.HORN_BANDS, O.mask_study(pos))
for k0, k1 in (('sd', 'sd'), ('mean', 'mean'), ('p10', 'p10'), ('stereo_overlap', 'shared_frac'), ('D_over_wallceil_abs', 'D_over_wallceil'), ('D_over_wall_abs', 'D_over_wall')):
    print(f'   {k0:22s} hmodel {m0[k0]:.6f}   mine {m1[k1]:.6f}'); assert abs(m0[k0] - m1[k1]) < 1e-9
o0 = Hm.opening_level(h, 45, -10); o1 = O.opening(h, pos, O.ROOM.hs, 45, -10, O.HORN_BANDS)[0]
print(f'   opening level          hmodel {o0:.6f}   mine {o1:.6f}'); assert abs(o0 - o1) < 1e-9
p0 = Hm.power_budget(h, 45, -10)['first_surface_empty_room']; p1 = O.first_surface(h, pos, O.ROOM.hs, 45, -10, O.HORN_BANDS)
for n in ('side_near', 'side_far', 'front', 'rear', 'soffit_ceiling', 'openings'):
    print(f'   power share {n:15s} hmodel {p0[n]["bbA"]:.4f}   mine {p1[n]:.4f}'); assert abs(p0[n]['bbA'] - p1[n]) < 1e-4
fl0 = p0['floor']['bbA'] + p0['floor_near']['bbA']; print(f'   power share floor           hmodel {fl0:.4f}   mine {p1["floor"]:.4f}'); assert abs(fl0 - p1['floor']) < 2e-4
print('   CONTROL 4 OK')

print('5. stack geometry self-checks')
for th in (0, 30, 45, 60, 90):
    s = O.stack(th); c = s['corners']
    print(f'   yaw {th:2d}: mouth ({s["mouth"][0]:.3f}, {s["mouth"][1]:.3f}) m; min x {c[:,0].min():.3f}, min y {c[:,1].min():.3f} (both must be 0.020); void {s["void"]:.3f} m2')
    assert abs(c[:, 0].min() - 0.02) < 1e-9 and abs(c[:, 1].min() - 0.02) < 1e-9
s0, s90 = O.stack(0), O.stack(90); assert np.allclose(s0['mouth'], s90['mouth'][::-1])

print('6. followup4/aiming/control.py (report 26 tooling)')
r = subprocess.run([sys.executable, 'control.py'], cwd=os.path.join(HERE, '..', '..', 'followup4', 'aiming'), capture_output=True, text=True)
print('   ' + r.stdout.strip().replace('\n', '\n   ')); assert 'CONTROL OK' in r.stdout
print('ALL CONTROLS PASS')
