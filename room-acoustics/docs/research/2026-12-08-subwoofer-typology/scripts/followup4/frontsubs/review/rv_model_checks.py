# Review (2026-12-09): checks that REUSE the specialist's model (imported from ../fs.py, nothing edited), one variable
# at a time. Control first: A1 and REF-C must reproduce the specialist's step1 numbers. All numbers [S].
import sys, os
sys.dont_write_bytecode = True
HERE_RV = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE_RV))
import numpy as np
from fs import *
import fs
rng = np.random.default_rng(7)
LAY = LAYOUTS(); A1K = [k for k in LAY if k.startswith('A1')][0]; RCK = [k for k in LAY if k.startswith('REF-C')][0]
A1 = LAY[A1K]['src']; RC = LAY[RCK]['src']; Rm = room('new', 'P')
f5 = lambda a: ' / '.join(f"{x:4.1f}" for x in a)
print("== 0. control (must equal specialist step1: A1 9.9/12.4/10.7/13.2/11.4 dec8, 0.50 s; REF-C 3.1/4.9/7.4/8.9/12.0, 0.26 s)")
for nm, s in (('A1', A1), ('REF-C', RC)):
    print(f"   {nm:6s} dec8 {f5(evenness(Rm, s, 8)['dec'][:5])}  dec16 {f5(evenness(Rm, s, 16)['dec'][:5])}  decay {decay(Rm, s):.2f} s")

# ---- 1. decay: is 0.50 vs 0.26 s a fair comparison? The specialist's decay() has no room EQ. A1 needs a cut at the
#         29.5 Hz depth mode anyway (their own PEQ list). Same decay method, extra common filter = EQ.
_F, _fs = fs._F, fs._fs
def decay_eq(Rm, srcs, filt=(), full=False):
    BP = B.hpf(_F, 25.) * fs._lp4(_F, 50.)
    U, _, _ = B.box(_F, 1.0, 'vented', Vb=0.300, Fb=34); chain = U * B.hpf(_F, 27.) * BP * eqresp(_F, list(filt))
    S3 = np.concatenate([seats('new', z, 4, 4) for z in ZH])
    Hs = Rm.H(_F, srcs, S3) * chain[:, None]
    h = np.fft.irfft(np.vstack([np.zeros((1, Hs.shape[1])), Hs]), axis=0)
    e = np.mean(h ** 2, axis=1); E = np.cumsum(e[::-1])[::-1]; L = 10 * np.log10(E / E[0]); t = np.arange(len(L)) / _fs
    t0 = lambda x: t[np.argmax(L <= x)]
    T = float((t0(-25) - t0(-5)) * 3)
    return (T, float(t0(-10)), float(t0(-20)), float(t0(-30)), float((t0(-35) - t0(-25)) * 6)) if full else T
print("\n== 1. decay 25-50 Hz with the room EQ included (specialist method + one common filter)")
print("   columns: T(-5..-25)x3 [their metric] | time to -10 / -20 / -30 dB | late slope T(-25..-35)x6")
hA = headroom(Rm, A1); hC = headroom(Rm, RC)
rows = [('A1 no EQ (as reported)', A1, ()), ('A1 + its own flat-max PEQ %s' % (hA['peq'],), A1, hA['peq']),
        ('REF-C no EQ (as reported)', RC, ()), ('REF-C + its own flat-max PEQ %s' % (hC['peq'],), RC, hC['peq'])]
for nm, s, filt in rows:
    r = decay_eq(Rm, s, filt, True); print(f"   {nm:75s} {r[0]:.2f} s | {r[1]:.2f} / {r[2]:.2f} / {r[3]:.2f} s | {r[4]:.2f} s")
best = None
for f0 in np.arange(28.0, 31.01, 0.25):
    for g in np.arange(-4, -16.01, -1):
        for Q in (2, 3, 4, 5.6, 8, 11):
            T = decay_eq(Rm, A1, [(f0, g, Q)])
            if best is None or T < best[0]: best = (T, f0, g, Q)
T, f0, g, Q = best; r = decay_eq(Rm, A1, [(f0, g, Q)], True)
print(f"   A1 + ONE fitted notch ({f0} Hz, {g} dB, Q {Q}) -> {r[0]:.2f} s | {r[1]:.2f} / {r[2]:.2f} / {r[3]:.2f} s | {r[4]:.2f} s")
# what that notch does to the response: seat-average level 25-60 Hz, flatness
S8 = S_pool(8); Fq = np.array([25., 28, 30, 35, 40, 45, 50])
def avg_resp(s, filt=()):
    U, _, _ = B.box(Fq, 90., 'vented', Vb=0.300, Fb=34); p = Rm.H(Fq, s, S8) * (U * B.hpf(Fq, 27.) * eqresp(Fq, list(filt)))[:, None]
    return 10 * np.log10(np.mean(np.abs(p) ** 2, 1) / 2e-5 ** 2) - 0.9
print("   seat-average level at 90 V, dB, 25/28/30/35/40/45/50 Hz:")
print("     A1 no EQ        " + ' / '.join(f"{x:5.1f}" for x in avg_resp(A1)))
print("     A1 fitted notch " + ' / '.join(f"{x:5.1f}" for x in avg_resp(A1, [(f0, g, Q)])))
print("     REF-C no EQ     " + ' / '.join(f"{x:5.1f}" for x in avg_resp(RC)))
for bs in (0.7, 1.3):
    R2 = room('new', 'P', beta_scale=bs)
    print(f"   walls x{bs}: A1 no EQ {decay_eq(R2, A1):.2f} s, A1 + same fixed notch {decay_eq(R2, A1, [(f0, g, Q)]):.2f} s, REF-C {decay_eq(R2, RC):.2f} s")
for df in (-1.0, 1.0):
    print(f"   notch mistuned {df:+.0f} Hz: A1 {decay_eq(Rm, A1, [(f0 + df, g, Q)]):.2f} s")

# ---- 2. wall damping beyond +-30 %
print("\n== 2. wall admittance scale beyond +-30 % (canceller setting held fixed). dec = 8x8 28/35/40/45/50")
for bs in (0.5, 0.7, 1.0, 1.3, 2.0, 3.0):
    R2 = room('new', 'P', beta_scale=bs)
    a = evenness(R2, A1, 8)['dec'][:5]; c_ = evenness(R2, RC, 8)['dec'][:5]
    print(f"   beta x{bs}: A1 {f5(a)} decay {decay(R2, A1):.2f} s | REF-C {f5(c_)} decay {decay(R2, RC):.2f} s | gap {f5(a - c_)}")

# ---- 3. A1 with the corner stack toed in 45 deg (README: 'rotate the sub with it', 1.0 m square, centre 0.76 m from each wall)
print("\n== 3. A1 geometry with the corner box rotated 45 deg (acoustic centre 0.76/0.76 m; inner box flat, centre x 1.36 m)")
A1t = [((0.76, 0.76, ZL), 1), ((W - 0.76, 0.76, ZL), 1), ((1.005 + BOXW / 2, DF, ZL), 1), ((W - 1.005 - BOXW / 2, DF, ZL), 1)]
print(f"   dec8 {f5(evenness(Rm, A1t, 8)['dec'][:5])}  dec16 {f5(evenness(Rm, A1t, 16)['dec'][:5])}  decay {decay(Rm, A1t):.2f} s  flat max {headroom(Rm, A1t)['flatmax']:.1f} dB (A1 as modelled {hA['flatmax']:.1f})")
print(f"   front wall used per side: toed corner box {(BOXW + BOXD) / np.sqrt(2):.2f} m + inner box {BOXW:.3f} m = {(BOXW + BOXD) / np.sqrt(2) + BOXW:.2f} m; free centre {W - 2 * ((BOXW + BOXD) / np.sqrt(2) + BOXW):.2f} m (recess 1.94 m)")
print(f"   square-on (specialist): 2 x {BOXW} = {2 * BOXW:.2f} m + margins -> 1.56 m per side; free centre {W - 2 * 1.5625:.2f} m")

# ---- 4. DJ position (front-wall centre, 0.9 m out, ear 1.6 m) re seat average
print("\n== 4. level at the DJ position (x W/2, y 0.9 m, z 1.6 m) re position average, 28/35/40/45/50 Hz")
DJ = np.array([[W / 2, 0.9, 1.6]])
for nm, s in (('A1', A1), ('REF-C', RC)):
    h = Rm.H(FT[:5], s, S8); ref = 10 * np.log10(np.mean(np.abs(h) ** 2, 1)); d = 20 * np.log10(np.abs(Rm.H(FT[:5], s, DJ)[:, 0])) - ref
    print(f"   {nm:6s} " + ' / '.join(f"{x:+5.1f}" for x in d))

# ---- 5. per-height deficits on the finer grid (the 8x8 per-height figure is the 10th percentile of only 64 points)
print("\n== 5. deficit by ear height, 8x8 -> 16x16, 28/35/40/45/50 Hz")
for nm, s in (('A1', A1), ('REF-C', RC)):
    e8 = evenness(Rm, s, 8); e16 = evenness(Rm, s, 16)
    for k, lab in (('dec_lie', 'lying 0.3'), ('dec_seat', 'seated 0.9'), ('dec_stand', 'standing 1.6')):
        print(f"   {nm:6s} {lab:13s} 8x8 {f5(e8[k][:5])}   16x16 {f5(e16[k][:5])}")
print("   lying+seated pooled (the ambient audience), 16x16:")
S2h = np.concatenate([seats('new', z, 16, 16) for z in (0.3, 0.9)])
for nm, s in (('A1', A1), ('REF-C', RC)):
    L = 20 * np.log10(np.abs(Rm.H(FT[:5], s, S2h))); print(f"   {nm:6s} {f5(pm(L) - np.percentile(L, 10, axis=1))}")

# ---- 6. 'ideal bound' (iii): random search is not a bound. Refine with a local optimiser from the best random draws.
print("\n== 6. per-frequency complex weights, A1 boxes: specialist random search vs refined (Nelder-Mead from 12 best of 40k draws)")
try:
    from scipy.optimize import minimize
    src0 = [(p, 1) for p, _ in A1]; hF = np.array([Rm.H(FT[:5], [s], S8) for s in src0])
    def dec_of(wv, k):
        Wc = np.concatenate([[1.0], wv[:3] * np.exp(1j * wv[3:])]); P = np.abs(Wc @ hF[:, k, :]) ** 2
        return 10 * np.log10(P.mean()) - np.percentile(10 * np.log10(P), 10)
    out_r, out_o = [], []
    for k in range(5):
        cand = np.column_stack([rng.uniform(0, 2.5, (40000, 3)), rng.uniform(0, 2 * np.pi, (40000, 3))])
        Wc = np.concatenate([np.ones((40000, 1)), cand[:, :3] * np.exp(1j * cand[:, 3:])], axis=1); P = np.abs(Wc @ hF[:, k, :]) ** 2
        d = 10 * np.log10(P.mean(1)) - np.percentile(10 * np.log10(P), 10, axis=1); idx = np.argsort(d)[:12]; out_r.append(d[idx[0]])
        best = min(minimize(dec_of, cand[i], args=(k,), method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-4, fatol=1e-4)).fun for i in idx)
        out_o.append(best)
    print("   random search (mine)  " + f5(out_r)); print("   after local refinement " + f5(out_o) + "   (specialist A1 bound: see out/step2_dsp.txt)")
except ImportError:
    print("   scipy not available; skipped")

# ---- 7. can the proposed on-site decision rule resolve a 3 dB threshold with ~25 positions?
print("\n== 7. decision rule: gap (A1 minus REF-C worst-tenth deficit) estimated from 25 random floor positions x 2 heights (0.3, 0.9 m)")
xs = np.linspace(1.0, Lx - 1.0, 24); ys = np.linspace(1.5, Ly - 0.8, 24); Fd = np.array([28., 35, 40])
G2 = np.array([(x, y, z) for x in xs for y in ys for z in (0.3, 0.9)]); LA = 20 * np.log10(np.abs(Rm.H(Fd, A1, G2))); LC = 20 * np.log10(np.abs(Rm.H(Fd, RC, G2)))
dec = lambda L: pm(L) - np.percentile(L, 10, axis=1)
true = dec(LA) - dec(LC); gaps = []
for _ in range(4000):
    ii = rng.choice(len(xs) * len(ys), 25, replace=False); idx = np.concatenate([2 * ii, 2 * ii + 1]); gaps.append(dec(LA[:, idx]) - dec(LC[:, idx]))
gaps = np.array(gaps); m3 = gaps.mean(1)
print(f"   model 'true' gap on the dense grid 28/35/40 Hz: {f5(true)} (mean {true.mean():.1f})")
print(f"   25-position estimate: mean {f5(gaps.mean(0))}, sd {f5(gaps.std(0))}; 28-40 Hz mean gap: {m3.mean():.1f} +- {m3.std():.1f} dB (5th..95th pct {np.percentile(m3, 5):.1f}..{np.percentile(m3, 95):.1f})")
print(f"   share of draws where the 3-frequency mean gap reads under 3 dB although the model gap is {true.mean():.1f} dB: {100 * np.mean(m3 < 3):.1f} %")

# ---- 8. headroom difference, own simplified derivation (no PEQ design): level each layout can hold at its weakest
#         frequency in 28-80 Hz when every box is at its voltage/excursion limit
print("\n== 8. own headroom cross-check: min over 28-80 Hz of the seat-average level with all boxes at their limit")
Fh = np.arange(28, 80.01, 0.5); U, _, _ = B.box(Fh, 90., 'vented', Vb=0.300, Fb=34); _, x1, _ = B.box(Fh, 1.0, 'vented', Vb=0.300, Fb=34)
Vl = np.minimum(90., B.d['Xmax'] / (np.sqrt(2) * x1 * np.abs(B.hpf(Fh, 27.))))
res = {}
for nm, s in (('A1', A1), ('A2', LAY[[k for k in LAY if k.startswith('A2')][0]]['src']), ('REF-B', LAY[[k for k in LAY if k.startswith('REF-B')][0]]['src']), ('REF-C', RC)):
    p = Rm.H(Fh, s, S8) * (U * B.hpf(Fh, 27.) * Vl / 90.)[:, None]; R = 10 * np.log10(np.mean(np.abs(p) ** 2, 1) / 2e-5 ** 2) - 0.9
    res[nm] = R.min(); print(f"   {nm:6s} weakest band {Fh[R.argmin()]:.1f} Hz at {R.min():.1f} dB; (+3 dB tolerance -> {R.min() + 3:.1f} dB)")
print(f"   A1 minus REF-C: {res['A1'] - res['REF-C']:.1f} dB (specialist: 4.1 dB)")

# ---- 9. hand-over at 110 Hz, own few-line version (direct sound, equal level, one common delay)
print("\n== 9. hand-over at 110 Hz, own re-derivation: share of positions with a summation dip worse than 3 dB")
k = 2 * np.pi * 110 / 343.; S = S_pool(8)
def share(subs, xt):
    r = np.linalg.norm(S[:, None, :] - np.array(subs)[None], axis=2); ps = (np.exp(-1j * k * r) / r).sum(1); d = []
    for X in (xt, W - xt): d.append(np.angle(ps * np.exp(1j * k * np.linalg.norm(S - np.array([X, DF, 1.21]), axis=1))))
    d = np.concatenate(d); best = 1.0
    for m in np.linspace(-np.pi, np.pi, 721): best = min(best, np.mean(20 * np.log10(np.abs(1 + np.exp(1j * (d - m))) / 2 + 1e-9) < -3))
    return 100 * best
print(f"   sub under top {share([(0.5, DF, ZL), (W - 0.5, DF, ZL)], 0.5):.0f} % (specialist 14 %, circular-mean delay); A1 {share([p for p, _ in A1], 0.5):.0f} % (specialist 18 %)  [mine = best possible common delay]")
