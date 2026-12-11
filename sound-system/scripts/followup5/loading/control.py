"""Controls, run before trusting anything:
 1. Existing-code control: scripts/followup4/aiming/control.py (reproduces tops/coverage/model.py) must still pass.
 2. keele_bw() here must equal model.py beamwidths() (same constant) for a 70x55 horn with the ME464 mouth.
 3. 1-D model against textbook cases: (a) uniform tube terminated by rho c/S -> Zin = rho c/S exactly;
    (b) exponential horn terminated by its own wave impedance (anechoic) -> throat resistance = sqrt(1-(fc/f)^2) above cutoff;
    (c) baffled-piston radiation resistance -> (ka)^2/2 at low ka and -> 1 at high ka.
"""
import os, sys, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import horn1d as H
r = subprocess.run([sys.executable, 'control.py'], cwd=os.path.join(HERE, '..', '..', 'followup4', 'aiming'), capture_output=True, text=True)
print('[1] followup4/aiming/control.py ->', r.stdout.strip().replace('\n', ' | ')); assert 'CONTROL OK' in r.stdout
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tops', 'coverage')); import model as M
M.PATTERNS['70x55'] = ('horn', 70, 55); worst = 0
for f in (250, 400, 500, 630, 800, 1000, 2000, 4000):
    bh, bv = M.beamwidths('70x55', f)
    worst = max(worst, abs(min(bh, 180) - H.keele_bw(f, 70, M.WM)), abs(min(bv, 180) - H.keele_bw(f, 55, M.HM)))
print(f'[2] keele_bw vs model.py beamwidths (capped at 180 deg): max difference {worst:.4f} deg'); assert worst < 1e-9
f = np.array([200., 400, 800, 1600]); S0 = 1e-3
x = np.linspace(0, 0.5, 201); A, B, Cc, Dd = H.chain(f, x, np.full(201, S0)); z = H.RHO * H.C / S0
e = np.abs((A * z + B) / (Cc * z + Dd) / z - 1).max(); print(f'[3a] uniform tube, matched end: max |Zin/Z0 - 1| = {e:.2e}'); assert e < 1e-9
fc = 300.0; m = 4 * np.pi * fc / H.C; L = 1.0; x = np.linspace(0, L, 4001); S = S0 * np.exp(m * x)
f = np.array([330., 400, 500, 630, 800, 1200]); A, B, Cc, Dd = H.chain(f, x, S)
zl = H.RHO * H.C / S[-1] * (np.sqrt(1 - (fc / f) ** 2) + 1j * fc / f)      # the exponential horn's own wave impedance = no reflection
rt = ((A * zl + B) / (Cc * zl + Dd) * S0 / (H.RHO * H.C)).real; th = np.sqrt(1 - (fc / f) ** 2)
for a, b, c in zip(f, rt, th): print(f'[3b] exponential horn fc 300 Hz, {a:5.0f} Hz: model r = {b:.3f}, theory {c:.3f}')
assert np.abs(rt - th).max() < 0.03
ka = np.array([0.1, 0.2, 5.0, 20.0]); a = 0.1; zr = H.z_rad_piston(ka * H.C / (2 * np.pi * a), np.pi * a * a) * np.pi * a * a / (H.RHO * H.C)
print('[3c] piston radiation resistance at ka 0.1, 0.2, 5, 20:', np.round(zr.real, 4), ' theory (ka)^2/2 =', ka[:2] ** 2 / 2, ', ~1 at high ka')
assert abs(zr.real[0] - 0.005) < 2e-4 and abs(zr.real[3] - 1) < 0.05
print('ALL CONTROLS OK')
