"""Control: my section code in 'keele' mode must reproduce tops/coverage/model.py direct-sound band levels
(same parametric directivity) for receivers on the horn axis azimuth. Run before trusting anything else."""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tops', 'coverage'))
import model as M, aim_model as A
M.PATTERNS['70x55'] = ('horn', 70, 55)
worst = 0
for tilt in (0, -10, -20):
    for h in (0.3, 0.9, 1.6):
        s = M.Source('FL', 1.71, '70x55', tilt)
        d = np.array([1.0, 2.0, 3.5, 5.0, 6.5]); x0, y0 = M.SRC_XY['FL']
        rec = np.column_stack([x0 + d * np.cos(s.az0), y0 + d * np.sin(s.az0), np.full(len(d), h)])
        E = M.band_energy([s], rec, direct_only=True)               # bands 125..8k
        for bi, b in ((2, 500), (3, 1000), (4, 2000), (5, 4000), (6, 8000)):
            r = np.hypot(d, h - 1.71); th = np.degrees(np.arctan2(h - 1.71, d)) - tilt
            mine = 10 * np.log10(10 ** (A.keele_att(b, th, 55.0, M.HM) / 10) * 10 ** (-M.AIR[bi] * r / 10) / r ** 2)
            worst = max(worst, np.abs(mine - 10 * np.log10(E[bi])).max())
print(f'control: max |mine - model.py| over 3 tilts x 3 ear heights x 5 distances x 5 bands = {worst:.4f} dB')
assert worst < 0.05, 'CONTROL FAILED'
print('CONTROL OK (direct-sound geometry, tilt sign and directivity convention match tops/coverage/model.py)')
