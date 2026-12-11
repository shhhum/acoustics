"""Reviewer extras (report 47): (1) direct level at a side opening relative to the floor mean, by yaw - reports 44 and 46
disagree by 3 dB at 0 and 90 deg; (2) first-surface power share on the near side wall / front wall; (3) the 100-200 Hz gap:
12-inch pair with coherent room modes, by yaw and for the five-sided box (no report covers 100-200 Hz versus position).
Run: python3 rextra.py > rextra_out.txt    COMPUTED only. Nothing measured. 2026-12-10."""
import numpy as np, itertools
import rgeom as G, rcov as Cv, rbass as B

print('1. side-opening level (direct only, both tops, energy mean over the LEFT aperture x=0, y 2.91-3.88, z 0-2.16), dB re floor energy mean')
ys = np.linspace(2.96, 3.83, 8); zs = np.linspace(0.15, 2.01, 8)
A = np.array([[0.02, y, z] for y in ys for z in zs])
print('yaw | opening re floor mean | opening abs | left top share | right top share | floor mean')
for a in (0, 10, 20, 30, 40, 45, 50, 60, 70, 80, 90):
    s = G.stack(a); mo = s['mouth']; pL = np.array([mo[0], mo[1], Cv.HS]); pR = np.array([G.ROOM_W - mo[0], mo[1], Cv.HS])
    eL = Cv.direct(pL, a, 'L', A.copy(), 36.5, 27.5, 'skirt').mean(); eR = Cv.direct(pR, a, 'R', A.copy(), 36.5, 27.5, 'skirt').mean()
    r = Cv.evaluate(a)
    print(f"{a:3d} | {10*np.log10(eL+eR)-r['mean']:+.1f} | {10*np.log10(eL+eR):+.1f} | {10*np.log10(eL):+.1f} | {10*np.log10(eR):+.1f} | {r['mean']:+.1f}")

print('\n2. first-surface power share of the left top (ray cast over the sphere, reviewer lobe 73x55 skirt, four bands)')
n = 200000; rng = np.random.default_rng(1); v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
for a in (0, 20, 40, 45, 50, 60, 70, 90):
    s = G.stack(a); mo = s['mouth']; p = np.array([mo[0], mo[1], Cv.HS])
    w = Cv.direct(p, a, 'L', p + v, 36.5, 27.5, 'skirt')          # points at 1 m: energy = lobe gain
    with np.errstate(divide='ignore', invalid='ignore'):
        t = np.stack([np.where(v[:, 0] < 0, -p[0] / v[:, 0], np.inf), np.where(v[:, 0] > 0, (G.ROOM_W - p[0]) / v[:, 0], np.inf),
                      np.where(v[:, 1] < 0, -p[1] / v[:, 1], np.inf), np.where(v[:, 1] > 0, (G.ROOM_D - p[1]) / v[:, 1], np.inf),
                      np.where(v[:, 2] < 0, -p[2] / v[:, 2], np.inf), np.where(v[:, 2] > 0, (G.ROOM_H - p[2]) / v[:, 2], np.inf)])
    first = np.argmin(t, 0); P = w.sum()
    print(f"   yaw {a:2d}: near side wall {100*w[first==0].sum()/P:4.1f} %  front wall {100*w[first==2].sum()/P:4.1f} %  sum {100*(w[first==0].sum()+w[first==2].sum())/P:4.1f} %")

print('\n3. 100-200 Hz: two 12-inch pairs (centres +-0.1675 m on the baffle, 1.185 m high), rigid-room modal sum, T60 0.4 s, 2 Hz steps')
B.MOD = B.modes(520.0); B.F = np.arange(100.0, 200.01, 2.0); B.LOW = B.F <= 141
def lm(yaw, shift=0.0):
    s = G.stack(yaw); b = s['mouth'] + (0.04 - shift) * s['f']; u = s['u']
    L = [np.array([b[0] + o * u[0], b[1] + o * u[1], 1.185]) for o in (-0.1675, 0.1675)]
    return L + [np.array([G.ROOM_W - q[0], q[1], q[2]]) for q in L]
R = B.listeners(12); ref = None
print('case | cone-pair centre from side / front wall | level 100-200 re yaw 0 | 100-141 | 141-200 | seat-to-seat sd | worst-tenth deficit')
for lab, a, sh in [(f'rect {a}', a, 0.0) for a in (0, 15, 30, 45, 60, 75, 90)] + [('five-sided 45', 45, 0.418)]:
    q = B.summary(B.modal(lm(a, sh), 0.4, R)); c = np.mean(lm(a, sh)[:2], axis=0)
    if ref is None: ref = q
    print(f"{lab:14s} | {c[0]:.2f} / {c[1]:.2f} | {q['G']-ref['G']:+.1f} | {q['Glow']-ref['Glow']:+.1f} | {q['Ghigh']-ref['Ghigh']:+.1f} | {q['sd']:.1f} | {q['dec']:.1f}")
