"""Reviewer's own bass check for report 45 (report 47): does the position change that comes with yaw matter at 28-100 Hz?
Independent of the study's fs.py: plain rigid-wall rectangular modal sum with one uniform decay time, four in-phase
point sources (two 21-inch drivers per stack at +-BW/4 on the baffle, 0.04 m in front of it, 0.25 m high), reviewer's
own stack geometry (rgeom.py). Also a second, different method: free-field + first-order images of the two nearest walls
and the floor (pure boundary-loading estimate, no room modes), to see whether the level trend is corner loading.
Run: python3 rbass.py > rbass_out.txt     Everything is COMPUTED. Nothing is measured. 2026-12-10."""
import numpy as np, itertools
import rgeom as G

C = 343.0
W, D, H = G.ROOM_W, G.ROOM_D, G.ROOM_H
F = np.arange(28.0, 100.01, 1.0)
LOW = F <= 50


def sources(yaw, out=0.04, z=0.25, baffle_shift=0.0, centre=None, spin=None):
    """left-stack driver pair + mirror. baffle_shift moves the whole pair toward the corner along the facing direction.
    centre+spin: pair spun about a fixed baffle centre (no translation)."""
    s = G.stack(yaw)
    if centre is None:
        b = s['mouth'] + (out - baffle_shift) * s['f']; u = s['u']
    else:
        t = np.radians(spin); u = np.array([np.cos(t), -np.sin(t)]); b = np.asarray(centre)
    L = [np.array([b[0] + o * u[0], b[1] + o * u[1], z]) for o in (-G.BW / 4, G.BW / 4)]
    return L + [np.array([W - p[0], p[1], p[2]]) for p in L]


def listeners(n=8):
    xs = np.linspace(0.6, W - 0.6, n); ys = np.linspace(1.0, D - 0.5, n)
    return np.array([[x, y, z] for x in xs for y in ys for z in (0.3, 0.9, 1.6)])


def modes(fmax=300.0):
    out = []
    for nx, ny, nz in itertools.product(range(int(2 * W * fmax / C) + 2), range(int(2 * D * fmax / C) + 2), range(int(2 * H * fmax / C) + 2)):
        f = C / 2 * np.sqrt((nx / W) ** 2 + (ny / D) ** 2 + (nz / H) ** 2)
        if f <= fmax: out.append((nx, ny, nz, f))
    return np.array(out)


MOD = modes()


def psi(P):
    P = np.atleast_2d(P)
    return np.cos(np.pi * MOD[:, 0][None] * P[:, [0]] / W) * np.cos(np.pi * MOD[:, 1][None] * P[:, [1]] / D) * np.cos(np.pi * MOD[:, 2][None] * P[:, [2]] / H)


def modal(srcs, T60=0.5, R=None):
    R = listeners() if R is None else R
    lam = np.prod(np.where(MOD[:, :3] == 0, 1.0, 0.5), axis=1)
    ps = psi(np.array(srcs)).sum(0); pr = psi(R)                         # [nm], [nr, nm]
    wn = 2 * np.pi * MOD[:, 3]; dl = 6.91 / T60
    w = 2 * np.pi * F
    den = (wn[None] ** 2 - w[:, None] ** 2 + 2j * dl * w[:, None]) * lam[None]
    A = (1j * w[:, None]) * ps[None] / den                                # [nf, nm]
    return A @ pr.T                                                       # [nf, nr]


def summary(p):
    L = 20 * np.log10(np.abs(p))
    G_ = 10 * np.log10(np.mean(np.abs(p) ** 2, axis=1))                   # position energy mean per frequency
    sd = L.std(1); dec = G_ - np.percentile(L, 10, axis=1)
    return dict(G=float(G_.mean()), Glow=float(G_[LOW].mean()), Ghigh=float(G_[~LOW].mean()), sd=float(sd.mean()), dec=float(dec.mean()), Gmin=float(G_.min()), Gcurve=G_)


def boundary_loading(srcs):
    """power-like estimate with no room: each source + its images in the floor, own side wall and front wall (7 images),
    summed coherently with all four sources is not attempted; here one stack's pair, far-field on the room diagonal,
    averaged over a quarter-sphere of directions. Returns band-mean dB re the same pair hard in the tri-hedral corner."""
    pair = srcs[:2]
    out = []
    th = np.radians(np.arange(5, 90, 10)); ph = np.radians(np.arange(5, 90, 10))
    dirs = np.array([[np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)] for t in th for p in ph])
    wts = np.array([np.sin(t) for t in th for p in ph])
    for f in F:
        k = 2 * np.pi * f / C; tot = 0
        for s in pair:
            for sx, sy, sz in itertools.product((1, -1), repeat=3):
                img = np.array([sx * s[0], sy * s[1], sz * s[2]])
                tot = tot + np.exp(1j * k * (dirs @ img))
        out.append(10 * np.log10(np.sum(wts * np.abs(tot) ** 2) / np.sum(wts) / (16.0 ** 2)))
    return np.array(out)


if __name__ == '__main__':
    print(f"modes below 300 Hz: {len(MOD)}; listeners {len(listeners())}; band 28-100 Hz, 1 Hz steps")
    print('\nA. yaw sweep, rectangular stack pushed into the corner. Levels are dB re yaw 0 (only differences mean anything).')
    print('yaw | 21-inch positions left stack (x,y) | T60 0.5 s: level 28-100 / 28-50 / 50-100 | seat-to-seat sd | worst-tenth deficit | weakest frequency | T60 0.3: level | T60 0.9: level | boundary-loading estimate (no room) 28-100 / 50-100')
    ref = {}; rows = {}
    for a in range(0, 91, 15):
        s = sources(a); r = {T: summary(modal(s, T)) for T in (0.3, 0.5, 0.9)}; bl = boundary_loading(s)
        if a == 0: ref = dict(r=r, bl=bl)
        rows[a] = r
        q = r[0.5]; q0 = ref['r'][0.5]
        print(f"{a:3d} | ({s[0][0]:.2f},{s[0][1]:.2f}) ({s[1][0]:.2f},{s[1][1]:.2f}) | {q['G']-q0['G']:+.1f} / {q['Glow']-q0['Glow']:+.1f} / {q['Ghigh']-q0['Ghigh']:+.1f} | {q['sd']:.1f} | {q['dec']:.1f} | {q['Gmin']-q0['Gmin']:+.1f} | "
              f"{r[0.3]['G']-ref['r'][0.3]['G']:+.1f} | {r[0.9]['G']-ref['r'][0.9]['G']:+.1f} | {bl.mean()-ref['bl'].mean():+.1f} / {bl[~LOW].mean()-ref['bl'][~LOW].mean():+.1f}")
    print('\nB. isolation: pair spun about the FIXED 45-degree baffle centre (no translation), T60 0.5 s')
    s45 = G.stack(45); b45 = s45['mouth'] + 0.04 * s45['f']
    v = [summary(modal(sources(45, centre=b45, spin=a))) for a in (0, 15, 30, 45, 60, 75, 90)]
    print('   level range %.2f dB, sd range %.2f dB, deficit range %.2f dB' % (max(x['G'] for x in v) - min(x['G'] for x in v), max(x['sd'] for x in v) - min(x['sd'] for x in v), max(x['dec'] for x in v) - min(x['dec'] for x in v)))
    print('\nC. five-sided box at 45 deg: baffle 0.418 m nearer the corner (plane 1.032 m instead of 1.450 m), T60 0.5 s')
    q = summary(modal(sources(45, baffle_shift=1.450 - 1.032))); q0 = ref['r'][0.5]; q45 = rows[45][0.5]
    print(f"   level re yaw 0: {q['G']-q0['G']:+.1f} dB (rectangle at 45: {q45['G']-q0['G']:+.1f}); 50-100 Hz {q['Ghigh']-q0['Ghigh']:+.1f} (rect {q45['Ghigh']-q0['Ghigh']:+.1f}); sd {q['sd']:.1f}; deficit {q['dec']:.1f}")
    print('\nD. per-third-octave level, rectangle 45 deg minus 0 deg, T60 0.5 s (where in the band is the loss?)')
    d = rows[45][0.5]['Gcurve'] - ref['r'][0.5]['Gcurve']
    for lo, hi in ((28, 35), (36, 44), (45, 56), (57, 70), (71, 89), (90, 100)):
        m = (F >= lo) & (F <= hi); print(f"   {lo}-{hi} Hz: {d[m].mean():+.1f} dB (min {d[m].min():+.1f}, max {d[m].max():+.1f})")
    print('\nE. listener-grid sensitivity of the 45-vs-0 level difference (T60 0.5 s)')
    for n in (6, 8, 12):
        R = listeners(n); a0 = summary(modal(sources(0), R=R)); a45 = summary(modal(sources(45), R=R))
        print(f"   {n}x{n}x3 points: level {a45['G']-a0['G']:+.2f} dB, sd {a45['sd']-a0['sd']:+.2f} dB, deficit {a45['dec']-a0['dec']:+.2f} dB")
