"""Controls, run before anything else (python3 control.py > control_out.txt):
 1. golden baseline: re-run tops/coverage/model.py for four recorded cases and compare with the numbers saved in
    tops/coverage/sweep.json (reproduced, not just recorded);
 2. this folder's hmodel.py in 'legacy' mode (hard Keele max, Gaussian lobe, -20 dB floor, 6.2 x 5.8 m room,
    0.55 m inset, single frequency per band) must reproduce model.py band energies, all 25 paths, both tops;
 3. followup4/aiming/control.py must still pass (its section model vs model.py)."""
import sys, os, json, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
COV = os.path.join(HERE, '..', '..', 'tops', 'coverage'); AIM = os.path.join(HERE, '..', '..', 'followup4', 'aiming')
sys.path.insert(0, COV)
import model as M, hmodel as Hm

print('1. golden baseline: model.py re-run vs tops/coverage/sweep.json')
rows = json.load(open(os.path.join(COV, 'sweep.json'))); worst = 0
for pat, hs, tilt in (('90x60', 1.6, -10), ('60x40', 1.6, -10), ('90x40', 1.8, -5), ('100x100', 1.4, 0)):
    src = M.layout('2pt', hs, pat, tilt)
    Ls = {z: M.bbA(M.band_energy(src, M.grid(z))) for z in M.EARS}
    sd = float(np.std(np.concatenate([Ls[z][M.LA] for z in M.EARS])))
    rec = [r for r in rows if r['pattern'] == pat and r['hs'] == hs and r['tilt'] == tilt and r['layout'] == '2pt'][0]['std_bbA_all']
    worst = max(worst, abs(sd - rec)); print(f'   {pat:8s} hs {hs} tilt {tilt:4d}: re-run sd {sd:.4f} dB, recorded {rec:.4f} dB')
assert worst < 1e-6, 'GOLDEN BASELINE FAILED'; print(f'   max difference {worst:.2e} dB -> GOLDEN BASELINE REPRODUCES')

print('2. hmodel.py legacy mode vs model.py (all 25 paths, both front tops, 3 ear heights, bands 500-8k)')
room = Hm.Room(W=M.W, D=M.D, H=M.H, inset=M.INSET, hs=1.6); worst = 0
for pat, (kind, a, b) in M.PATTERNS.items():
    if kind != 'horn': continue
    for tilt in (0, -10):
        horn = Hm.Horn(ah=a, av=b, mw=M.WM, mh=M.HM, p=2.0, floor_db=M.FLOOR_DB, legacy=True)
        for z in M.EARS:
            rec = M.grid(z); E0 = M.band_energy(M.layout('2pt', 1.6, pat, tilt), rec)[2:]
            E1 = 0
            for cn, mc in (('FL', 'FL'), ('FR', 'FR')):
                s = M.Source(mc, 1.6, pat, tilt)
                Ec = Hm.components(room, horn, Hm.src_pos(room, cn), s.az0, tilt, rec, band_f=M.BANDS[2:], air=M.AIR[2:])
                E1 = E1 + Ec[0] + Ec[1] + Ec[2] + M.R_WALL[2:, None] * Ec[3]
            worst = max(worst, float(np.abs(10 * np.log10(E1 / E0)).max()))
print(f'   max |hmodel - model.py| = {worst:.6f} dB'); assert worst < 1e-3, 'CONTROL 2 FAILED'; print('   CONTROL 2 OK')

print('3. mirror symmetry used by hmodel.Field (FR = FL mirrored) vs explicit computation')
F = Hm.Field(Hm.Horn(), 45, -10)
rec = np.concatenate([np.column_stack([F.XX.ravel(), F.YY.ravel(), np.full(F.XX.size, z)]) for z in F.ears])
E = Hm.components(Hm.ROOM, Hm.Horn(), Hm.src_pos(Hm.ROOM, 'FR'), Hm.axis_az('FR', 45), -10, rec).reshape(4, 5, *F.shape)
E2 = Hm.components(Hm.ROOM, Hm.Horn(), Hm.src_pos(Hm.ROOM, 'RR'), Hm.axis_az('RR', 45), -10, rec).reshape(4, 5, *F.shape)
d = max(float(np.abs(10 * np.log10(E / F.FR)).max()), float(np.abs(10 * np.log10(E2 / F.RR)).max()))
print(f'   max difference {d:.2e} dB'); assert d < 1e-6; print('   CONTROL 3 OK')

print('4. followup4/aiming/control.py')
r = subprocess.run([sys.executable, 'control.py'], cwd=AIM, capture_output=True, text=True); print('   ' + r.stdout.strip().replace('\n', '\n   ')); assert 'CONTROL OK' in r.stdout
print('5. power budget sums to 1:', round(sum(v['bbA'] for v in Hm.power_budget(Hm.Horn(), 45, -10).values()), 6))
