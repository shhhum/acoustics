# 25-50 Hz decay, same method as roomphys/decay.py (seat-averaged Schroeder EDC of the band-limited impulse
# response, T20 -> T60, no EQ), box = vented 21SW152 300 L net Fb 34 (and Fb 29) + 27 Hz BW4 HPF.
# Seats: 4x4 grid in the specified window at z 0.3/0.9/1.6 (48 seats); also z 1.6+0.9 only (decay.py convention).
import numpy as np, sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
TAG = os.environ.get('TAG', 'run')
from geom import *
import box as B
df = 0.05; F = np.arange(df, 200.0001, df); fs = 400.
def lp4(f, fc): s = 1j * f / fc; return 1 / ((s ** 2 + 0.765367 * s + 1) * (s ** 2 + 1.847759 * s + 1))
BP = B.hpf(F, 25.) * lp4(F, 50.)
def t60(Hs):
    h = np.fft.irfft(np.vstack([np.zeros((1, Hs.shape[1])), Hs]), axis=0)
    e = np.mean(h ** 2, axis=1); E = np.cumsum(e[::-1])[::-1]; L = 10 * np.log10(E / E[0]); t = np.arange(len(L)) / fs
    t0 = lambda x: t[np.argmax(L <= x)]
    return (t0(-25) - t0(-5)) * 3
CANC = {'old*': (0.75, 0.018), 'P': (0.75, 0.0175), 'R': (0.75, 0.0175), 'P-pos': (0.75, 0.0175), 'R-pos': (0.75, 0.0175)}
CFG = [('P', 'new', 'P', False), ('P-pos', 'new', 'P', True)]
if len(sys.argv) > 1: CANC = {k: (float(sys.argv[1]), float(sys.argv[2]) * 1e-3) for k in CANC}   # optional: a tau_ms
out = {}
for name, g, var, pr in CFG:
    Rm = room(g, var, pos_resolved=pr)
    S3 = np.concatenate([seats(g, z, 4, 4) for z in (0.3, 0.9, 1.6)]); S2 = np.concatenate([seats(g, z, 4, 4) for z in (1.6, 0.9)])
    a, tau = CANC[name]; L = layouts(g, a, tau); out[name] = {}
    for ln, srcs in L.items():
        if ln[0] not in 'abc' or ln[1] != ' ': continue
        res = []
        for Fb in (34, 29):
            U, _, _ = B.box(F, 1.0, 'vented', Vb=0.300, Fb=Fb); chain = U * B.hpf(F, 27.) * BP
            for S in (S3, S2):
                res.append(t60(Rm.H(F, srcs, S) * chain[:, None]))
        out[name][ln] = res
        print(f"[{TAG}] {name:6s} {ln:48s} T60(25-50) Fb34: 3 heights {res[0]:.2f} s, 1.6+0.9 {res[1]:.2f} s | Fb29: {res[2]:.2f} / {res[3]:.2f} s")
json.dump(out, open(os.path.join(HERE, 'out', f'decay_{TAG}.json'), 'w'), indent=1)
