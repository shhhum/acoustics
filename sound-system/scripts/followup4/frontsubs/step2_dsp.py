# Step 2 (candidate e): per-box gain / delay / polarity on the all-front layouts. Positions fixed, DSP is the variable.
#  (i)   pair scan  : boxes 3+4 (second symmetric pair) vs boxes 1+2: gain 0.3..1, delay 0..25 ms, both polarities,
#                     both roles. Same objective J as the study's canceller scan (mean seat sd + flatness sd, 25-60 Hz,
#                     3 heights pooled, 8x8). Left-right symmetry kept.
#  (ii)  free scan  : all four boxes independent (asymmetric allowed), coordinate descent on the same grid.
#  (iii) ideal bound: per frequency, the best complex weight per box found by random search (120k draws) - i.e. what an
#                     arbitrary per-box filter could reach AT THAT ONE FREQUENCY; also with the seat-average loss capped
#                     at 6 dB (= what the rear canceller costs). Optimistic bound, not a realisable preset.
import numpy as np, json, os
from fs import *
rng = np.random.default_rng(1)
Rm = room('new', 'P'); S8 = S_pool(8)
AS = np.arange(0.30, 1.001, 0.05); TAUS = np.arange(0, 0.02501, 0.0005)
def wfun(a, tau, pol): return (lambda F, a=a, tau=tau, pol=pol: pol * a * np.exp(-2j * np.pi * np.asarray(F, float) * tau))
def apply(src, params):   # params: list of (a, tau, pol) per box
    return [(p, wfun(*q)) for (p, _), q in zip(src, params)]
def full(nm, src, RES, tag):
    e8 = evenness(Rm, src, 8); e16 = evenness(Rm, src, 16); hr = headroom(Rm, src); T = decay(Rm, src); lk = leak(Rm, src)
    J = float(Jfun(Rm.H(FO, src, S8)))
    RES[tag] = dict(dec8=e8['dec'].tolist(), dec16=e16['dec'].tolist(), sd8=e8['sd'].tolist(), sd16=e16['sd'].tolist(),
                    dec_lie=e8['dec_lie'].tolist(), dec_seat=e8['dec_seat'].tolist(), dec_stand=e8['dec_stand'].tolist(), J=J, decay_s=T,
                    leak_28_40_50=lk.tolist(), **{k: hr[k] for k in ('flatmax', 'headroom', 'limited_at', 'peq', 'p10')})
    print(f"    deficit 8x8 " + ' / '.join(f"{x:4.1f}" for x in e8['dec']) + "  16x16 " + ' / '.join(f"{x:4.1f}" for x in e16['dec']))
    print(f"    sd 8x8      " + ' / '.join(f"{x:4.1f}" for x in e8['sd']) + f"  J {J:.2f}  decay {T:.2f} s  flat max {hr['flatmax']:.1f} (headroom {hr['headroom']:+.1f}, limited @ {hr['limited_at']} Hz)"
          + "  openings " + '/'.join(f"{x:+.1f}" for x in lk))
    print("    worst-tenth level at flat max 30/35/40/45/50/60/80: " + ' / '.join(f"{hr['p10'][q]:.1f}" for q in (30, 35, 40, 45, 50, 60, 80)))
RES = {}
LAY = LAYOUTS()
names = [n for n, L in LAY.items() if L['kind'] == 'front'] + ['REF-C front corners + rear inverted delayed pair (current recommendation)']
for nm in names:
    src0 = [(p, 1) for p, _ in LAY[nm]['src']]
    Hi = [Rm.H(FO, [s], S8) for s in src0]             # per-box transfer functions (71 x 192)
    J0 = Jfun(sum(Hi)); R = RES[nm] = dict(J_inphase=float(J0))
    print(f"\n################ {nm}\n  all in phase: J {J0:.2f}")
    # (i) pair scan
    best = None
    for role in (0, 1):
        Hm = Hi[0] + Hi[1] if role == 0 else Hi[2] + Hi[3]; Hs = Hi[2] + Hi[3] if role == 0 else Hi[0] + Hi[1]
        for pol in (1, -1):
            for a in AS:
                for tau in TAUS:
                    J = Jfun(Hm + (pol * a * np.exp(-2j * np.pi * FO * tau))[:, None] * Hs)
                    if best is None or J < best[0]: best = (J, role, pol, float(a), float(tau))
    J, role, pol, a, tau = best
    pp = [(1, 0, 1)] * 2 + [(a, tau, pol)] * 2 if role == 0 else [(a, tau, pol)] * 2 + [(1, 0, 1)] * 2
    print(f"  (i) pair scan best: {'second' if role == 0 else 'first'} pair {'inverted' if pol < 0 else 'in phase'}, gain {a:.2f} ({20*np.log10(a):+.1f} dB), delay {tau*1e3:.1f} ms -> J {J:.2f}")
    R['pair'] = dict(J=float(J), second_pair_is_delayed=(role == 0), pol=pol, a=a, tau_ms=tau * 1e3)
    full(nm, apply(src0, pp), R['pair'], 'metrics')
    # (ii) free scan, coordinate descent, several starts
    def Jp(params): return Jfun(sum((q[2] * q[0] * np.exp(-2j * np.pi * FO * q[1]))[:, None] * h for q, h in zip(params, Hi)))
    starts = [list(pp), [(1, 0.0125, 1)] * 4] + [[(1, 0.0125, 1)] + [(float(rng.choice(AS)), float(rng.choice(TAUS)), int(rng.choice([1, -1]))) for _ in range(3)] for _ in range(4)]
    bestf = None
    for st in starts:
        par = list(st); Jc = Jp(par)
        for sweep in range(6):
            Jprev = Jc
            for i in range(4):
                others = sum((q[2] * q[0] * np.exp(-2j * np.pi * FO * q[1]))[:, None] * h for k, (q, h) in enumerate(zip(par, Hi)) if k != i)
                for pol_ in (1, -1):
                    for a_ in AS:
                        for t_ in TAUS:
                            Jx = Jfun(others + (pol_ * a_ * np.exp(-2j * np.pi * FO * t_))[:, None] * Hi[i])
                            if Jx < Jc - 1e-9: Jc = Jx; par[i] = (float(a_), float(t_), pol_)
            if Jprev - Jc < 1e-3: break
        if bestf is None or Jc < bestf[0]: bestf = (Jc, list(par))
    Jf, par = bestf; tmin = min(q[1] for q in par); gmax = max(q[0] for q in par)
    par = [(q[0] / gmax, q[1] - tmin, q[2]) for q in par]
    print(f"  (ii) free 4-box scan best J {Jf:.2f}: " + '; '.join(f"box{i+1} x={src0[i][0][0]:.2f} y={src0[i][0][1]:.2f} z={src0[i][0][2]:.2f}: {'inv' if q[2] < 0 else 'pos'} {20*np.log10(q[0]):+.1f} dB {q[1]*1e3:.1f} ms" for i, q in enumerate(par)))
    R['free'] = dict(J=float(Jf), params=[dict(x=src0[i][0][0], y=src0[i][0][1], z=src0[i][0][2], gain_db=float(20 * np.log10(q[0])), delay_ms=q[1] * 1e3, pol=q[2]) for i, q in enumerate(par)])
    full(nm, apply(src0, par), R['free'], 'metrics')
    # (iii) per-frequency ideal bound
    hF = np.array([Rm.H(FT, [s], S8) for s in src0])    # (4, nF, nS)
    N = 120000
    Wt = rng.uniform(0, 1, (N, 4)) ** 0.5 * np.exp(2j * np.pi * rng.uniform(0, 1, (N, 4))); Wt /= np.abs(Wt).max(1, keepdims=True)
    bnd = []; bnd6 = []; loss = []
    for k, f in enumerate(FT):
        Pk = np.abs(Wt @ hF[:, k, :]) ** 2                                   # (N, nS)
        Lk = 10 * np.log10(Pk); avg = 10 * np.log10(Pk.mean(1)); dec = avg - np.percentile(Lk, 10, axis=1)
        ref = 10 * np.log10((np.abs(hF[:, k, :].sum(0)) ** 2).mean())
        i = dec.argmin(); bnd.append(float(dec[i])); loss.append(float(avg[i] - ref))
        ok = avg >= ref - 6.0; bnd6.append(float(dec[ok].min()))
    print("  (iii) ideal per-frequency bound, worst-tenth deficit @ " + '/'.join(f"{f:.0f}" for f in FT) + ": " + ' / '.join(f"{x:.1f}" for x in bnd)
          + "   (seat-average change at that optimum: " + ' / '.join(f"{x:+.1f}" for x in loss) + " dB)")
    print("        same with seat-average loss capped at 6 dB:                 " + ' / '.join(f"{x:.1f}" for x in bnd6))
    R['ideal_bound'] = dict(dec=bnd, avg_change_db=loss, dec_loss_le_6dB=bnd6)
json.dump(RES, open(os.path.join(HERE, 'out', 'step2_dsp.json'), 'w'), indent=1)
