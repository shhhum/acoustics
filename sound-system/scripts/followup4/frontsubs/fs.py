"""followup4/frontsubs: common library. All-front sub layouts on the exact-geometry modal model.

Model = UNCHANGED copies of scripts/venue-exact/{room,geom,box}.py in ./control (control re-run byte-identical,
see control/out). Room dims/opening centre come from the environment exactly as in venue-exact/run_all.sh
(defaults here = exact geometry S2: 6.24 x 5.81 m, openings centred 3.39 m from the front wall, variant P =
two side openings, solid rear wall). EQ design (cut-only PEQ, flat +-3 dB 28-80 Hz) is exec'd verbatim from
the unchanged followup/roomphys/part2.py (copied to control/part2_orig.py), same as geomfix/physicist/part3_box.py.

Frame: x across the front wall (0 = left side wall), y = distance from the front wall, z = height.
Source convention (study): acoustic centre 0.78 m out from the wall the box stands against, 0.5 m from the
side wall for a corner box, z 0.25 m for an upright box.
"""
import os, sys
os.environ.setdefault('ROOM_LX', '6.24'); os.environ.setdefault('ROOM_LY', '5.81'); os.environ.setdefault('OPEN_C', '3.39')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'control'))
import numpy as np
from geom import *          # room(), seats(), openings(), front_corners(), rear_corners(), canc(), norm(), Lx, Ly, p_half, RoomG, RM
import box as B
_src = open(os.path.join(HERE, 'control', 'part2_orig.py')).read()
exec(_src[_src.index('def peq'):_src.index('Fg=np.arange')].split('for lname,srcs in LAY.items()')[0])  # peq, design1, design, eqresp, gd

W = Lx; D = Ly
FT = np.array([28., 35, 40, 45, 50, 60, 80])          # report frequencies
FO = np.arange(25, 60.01, 0.5)                         # objective band (same as study)
ZH = [0.3, 0.9, 1.6]                                   # lying / seated / standing ear heights (study convention)
CANC_A, CANC_TAU = 0.75, 0.0175                        # recommended canceller: inverted, -2.5 dB, 17.5 ms
BOXW, BOXD, BOXH = 0.705, 0.717, 0.975                 # outer box
ZL = 0.25                                              # upright driver height (study convention)
ZLIE = 0.35                                            # box lying on its side (0.705 high): driver at mid height

def S_pool(n=8): return np.concatenate([seats('new', z, n, n) for z in ZH])

def sym(xs, y=DF, z=ZL, w=1):
    """sources at each x in xs and mirrored at W-x"""
    out = []
    for x in xs: out += [((x, y, z), w), ((W - x, y, z), w)]
    return out

def LAYOUTS():
    L = {}
    # ---- references (f) ----
    L['REF-A front corners only, 2 boxes'] = dict(src=front_corners('new'), n=2, kind='ref',
        boxes=[(0.5, DF), (W - 0.5, DF)], foot=2 * BOXW * BOXD)
    L['REF-B study "4 in front corners" (2 drivers per corner, z .25+.90, same x)'] = dict(
        src=front_corners('new', 0.25) + front_corners('new', 0.90), n=4, kind='ref',
        boxes=[(0.5, DF), (W - 0.5, DF)] * 2, foot=4 * BOXW * BOXD)
    L['REF-C front corners + rear inverted delayed pair (current recommendation)'] = dict(
        src=front_corners('new') + rear_corners('new', canc(CANC_A, CANC_TAU)), n=4, kind='ref',
        boxes=[(0.5, DF), (W - 0.5, DF), (0.5, D - DF), (W - 0.5, D - DF)], foot=4 * BOXW * BOXD)
    # ---- (a) two boxes per front corner ----
    xs = [0.5, 0.5 + BOXW + 0.005]
    L['A1 two per front corner, side by side (upright)'] = dict(src=sym(xs), n=4, kind='front',
        boxes=[(x, DF) for x in xs] + [(W - x, DF) for x in xs], foot=4 * BOXW * BOXD)
    L['A2 two per front corner, stacked 2 high (1.95 m)'] = dict(
        src=sym([0.5], z=ZL) + sym([0.5], z=ZL + BOXH), n=4, kind='front',
        boxes=[(0.5, DF), (W - 0.5, DF)] * 2, foot=2 * BOXW * BOXD)
    # ---- (b) spread along the front wall, upright ----
    xs = [W / 8, 3 * W / 8]
    L['B1 spread at 1/8, 3/8, 5/8, 7/8 of the width'] = dict(src=sym(xs), n=4, kind='front',
        boxes=[(x, DF) for x in xs] + [(W - x, DF) for x in xs], foot=4 * BOXW * BOXD)
    xs = [0.5, W / 4]
    L['B2 corners + quarter points'] = dict(src=sym(xs), n=4, kind='front',
        boxes=[(x, DF) for x in xs] + [(W - x, DF) for x in xs], foot=4 * BOXW * BOXD)
    # ---- (c) lying plinth ----
    xs = [W / 2 - 1.5 * BOXH, W / 2 - 0.5 * BOXH]
    L['C1 lying plinth, centred (3.9 m long, 0.71 m high)'] = dict(src=sym(xs, z=ZLIE), n=4, kind='front',
        boxes=[(x, DF) for x in xs] + [(W - x, DF) for x in xs], foot=4 * BOXH * BOXD)
    xs = [0.02 + 0.5 * BOXH, 0.02 + 1.5 * BOXH]
    L['C2 lying plinth in two wings from the corners (centre 2.3 m free)'] = dict(src=sym(xs, z=ZLIE), n=4, kind='front',
        boxes=[(x, DF) for x in xs] + [(W - x, DF) for x in xs], foot=4 * BOXH * BOXD)
    # ---- (d) corners + centre pair ----
    xs = [0.5, W / 2 - 0.5 * BOXW - 0.003]
    L['D1 two corners + two at the front-wall centre'] = dict(src=sym(xs), n=4, kind='front',
        boxes=[(x, DF) for x in xs] + [(W - x, DF) for x in xs], foot=4 * BOXW * BOXD)
    xc = W / 2 - 0.5 * BOXW - 0.003
    L['D2 all four as one centre block (2 wide x 2 high)'] = dict(
        src=sym([xc], z=ZL) + sym([xc], z=ZL + BOXH), n=4, kind='front',
        boxes=[(xc, DF), (W - xc, DF)] * 2, foot=2 * BOXW * BOXD)
    # ---- extra: depth-staggered (second box standing in front of the first; still "front", protrudes 1.43 m) ----
    L['G1 two per corner, one behind the other (2 deep, protrudes 1.43 m)'] = dict(
        src=sym([0.5], y=DF) + sym([0.5], y=DF + BOXD), n=4, kind='front',
        boxes=[(0.5, DF), (W - 0.5, DF), (0.5, DF + BOXD), (W - 0.5, DF + BOXD)], foot=4 * BOXW * BOXD)
    return L

pm = lambda L: 10 * np.log10(np.mean(10 ** (L / 10), 1))

def evenness(Rm, srcs, n=8, F=FT):
    """worst-tenth deficit vs seat average and seat-to-seat sd, pooled over 3 heights (published-chart metric)"""
    S = S_pool(n); h = Rm.H(F, norm(srcs), S); Ld = 20 * np.log10(np.abs(h) / p_half(F)[:, None])
    nz = len(S) // 3
    per_h = [pm(Ld[:, i * nz:(i + 1) * nz]) - np.percentile(Ld[:, i * nz:(i + 1) * nz], 10, axis=1) for i in range(3)]
    return dict(G=pm(Ld), dec=pm(Ld) - np.percentile(Ld, 10, axis=1), sd=Ld.std(1),
                dec_lie=per_h[0], dec_seat=per_h[1], dec_stand=per_h[2])

def leak(Rm, srcs, F=np.array([28., 40, 50])):
    S = S_pool(8); h = Rm.H(F, srcs, S); ref = 10 * np.log10(np.mean(np.abs(h) ** 2, 1)); out = []
    for k, Pp in openings('new', 'P').items():
        hp = Rm.H(F, srcs, Pp); out.append(10 * np.log10(np.mean(np.abs(hp) ** 2, 1)) - ref)
    return np.mean(out, 0)   # mean of the two side openings (dB re seat average)

# ---- decay, identical method to venue-exact/decay_exact.py ----
_df = 0.05; _F = np.arange(_df, 200.0001, _df); _fs = 400.
def _lp4(f, fc): s = 1j * f / fc; return 1 / ((s ** 2 + 0.765367 * s + 1) * (s ** 2 + 1.847759 * s + 1))
def decay(Rm, srcs, Fb=34):
    BP = B.hpf(_F, 25.) * _lp4(_F, 50.)
    U, _, _ = B.box(_F, 1.0, 'vented', Vb=0.300, Fb=Fb); chain = U * B.hpf(_F, 27.) * BP
    S3 = np.concatenate([seats('new', z, 4, 4) for z in ZH])
    Hs = Rm.H(_F, srcs, S3) * chain[:, None]
    h = np.fft.irfft(np.vstack([np.zeros((1, Hs.shape[1])), Hs]), axis=0)
    e = np.mean(h ** 2, axis=1); E = np.cumsum(e[::-1])[::-1]; L = 10 * np.log10(E / E[0]); t = np.arange(len(L)) / _fs
    t0 = lambda x: t[np.argmax(L <= x)]
    return float((t0(-25) - t0(-5)) * 3)

# ---- box in the room, identical method to geomfix/physicist/part3_box.py (Fb 34, HPF 27 BW4, 300 L) ----
_Fh = np.arange(18, 100.01, 0.5); CORR = -0.9; TARGET = 119.0
def headroom(Rm, srcs, Fb=34):
    S = S_pool(8); Hr = Rm.H(_Fh, srcs, S)
    U, _, _ = B.box(_Fh, 90., 'vented', Vb=0.300, Fb=Fb); hp = B.hpf(_Fh, 27.)
    p = Hr * (U * hp)[:, None]; Rdb = 10 * np.log10(np.mean(np.abs(p) ** 2, 1) / 2e-5 ** 2)
    T, filt, cur = design(Rdb, _Fh, lo=28, hi=80)
    _, x1, _ = B.box(_Fh, 1.0, 'vented', Vb=0.300, Fb=Fb); Vl = np.minimum(90., B.d['Xmax'] / (np.sqrt(2) * x1))
    heq = eqresp(_Fh, filt); band = (_Fh >= 28) & (_Fh <= 80)
    kk = 20 * np.log10(Vl / (90 * np.abs(hp * heq))); k = kk[band].min(); fk = _Fh[band][np.argmin(kk[band])]
    ps = Hr * (U * hp * heq * 10 ** (k / 20))[:, None]; Ls = 20 * np.log10(np.abs(ps) / 2e-5)
    p10 = np.percentile(Ls, 10, axis=1); pick = lambda a, q: float(a[np.argmin(abs(_Fh - q))])
    return dict(flatmax=float(T + k + CORR), headroom=float(T + k + CORR - TARGET), limited_at=float(fk),
                peq=[(float(a), float(b), float(c_)) for a, b, c_ in filt],
                p10={int(q): pick(p10, q) + CORR for q in (30, 35, 40, 45, 50, 60, 80)},
                resid=(float(cur[band].min() - T), float(cur[band].max() - T)))

def Jfun(h):
    Ld = 20 * np.log10(np.abs(h)); G = 10 * np.log10(np.mean(10 ** (Ld / 10), 1))
    return Ld.std(1).mean() + G.std()
