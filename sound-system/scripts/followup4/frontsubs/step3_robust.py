# Step 3: robustness and sensitivity. One variable at a time, DSP settings held FIXED (as they would be after tuning).
#  R1 wall admittance x0.7 / x1.3 (= wall impedance +-30 %), layouts: front-only winners, the reference canceller,
#     the best front-only free-DSP settings and the asymmetric 4-corner setting found in step 2.
#  R2 delay error +-1 ms on every delayed box (DSP layouts only).
#  R3 source-convention sensitivity for the all-front winner: acoustic centre 0.40 m instead of 0.78 m from the front wall;
#     driver height 0.25 -> 0.49 m (mid-box).
#  R4 objective sensitivity: free 4-box scan on A1 with 'mean seat sd only' as objective (flatness left to EQ).
import numpy as np, json, os
from fs import *
rng = np.random.default_rng(2)
S8 = S_pool(8); LAY = LAYOUTS(); D2 = json.load(open(os.path.join(HERE, 'out', 'step2_dsp.json')))
def wfun(a, tau, pol): return (lambda F, a=a, tau=tau, pol=pol: pol * a * np.exp(-2j * np.pi * np.asarray(F, float) * tau))
def free_src(nm, dt=0.0):
    out = []
    for q in D2[nm]['free']['params']:
        tau = q['delay_ms'] * 1e-3; tau = tau + dt if tau > 0 else tau
        out.append(((q['x'], q['y'], q['z']), wfun(10 ** (q['gain_db'] / 20), tau, q['pol'])))
    return out
REFC = 'REF-C front corners + rear inverted delayed pair (current recommendation)'
A1 = 'A1 two per front corner, side by side (upright)'; A2 = 'A2 two per front corner, stacked 2 high (1.95 m)'
C2 = 'C2 lying plinth in two wings from the corners (centre 2.3 m free)'; D1 = 'D1 two corners + two at the front-wall centre'
CASES = {'A1 side by side, in phase': LAY[A1]['src'], 'A2 stacked, in phase': LAY[A2]['src'], 'C2 plinth wings, in phase': LAY[C2]['src'],
         'REF-C canceller (-2.5 dB, 17.5 ms)': LAY[REFC]['src'],
         'A1 + free asymmetric DSP (step 2 ii)': free_src(A1), 'D1 + free asymmetric DSP (step 2 ii)': free_src(D1),
         '4 corners + free asymmetric DSP (step 2 ii)': free_src(REFC)}
RES = {}
def line(Rm, s):
    e = evenness(Rm, s, 8); e16 = evenness(Rm, s, 16); T = decay(Rm, s)
    return dict(dec8=e['dec'].tolist(), dec16=e16['dec'].tolist(), sd8=e['sd'].tolist(), decay_s=T, J=float(Jfun(Rm.H(FO, s, S8))))
def show(tag, r): print(f"   {tag:22s} deficit 8x8 " + ' / '.join(f"{x:4.1f}" for x in r['dec8']) + "  16x16 " + ' / '.join(f"{x:4.1f}" for x in r['dec16']) + f"  J {r['J']:.2f}  decay {r['decay_s']:.2f} s")
print("R1: wall admittance scale (beta x0.7 = walls 30 % 'harder', x1.3 = 30 % 'softer'); freqs", FT.tolist())
for nm, s in CASES.items():
    print(f"\n## {nm}"); RES[nm] = {}
    for bs in (1.0, 0.7, 1.3):
        Rm = room('new', 'P', beta_scale=bs); RES[nm][f'beta_x{bs}'] = line(Rm, s); show(f'beta x{bs}', RES[nm][f'beta_x{bs}'])
Rm = room('new', 'P')
print("\nR2: delay error on the delayed boxes, nominal walls")
for nm, key in (('A1 + free asymmetric DSP (step 2 ii)', A1), ('D1 + free asymmetric DSP (step 2 ii)', D1), ('4 corners + free asymmetric DSP (step 2 ii)', REFC)):
    print(f"\n## {nm}")
    for dt in (-1e-3, 1e-3):
        r = line(Rm, free_src(key, dt)); RES[nm][f'delay{dt*1e3:+.0f}ms'] = r; show(f'delay {dt*1e3:+.0f} ms', r)
print(f"\n## REF-C canceller")
for dt in (-1e-3, 1e-3):
    r = line(Rm, front_corners('new') + rear_corners('new', canc(CANC_A, CANC_TAU + dt))); RES['REF-C canceller (-2.5 dB, 17.5 ms)'][f'delay{dt*1e3:+.0f}ms'] = r; show(f'delay {dt*1e3:+.0f} ms', r)
print("\nR3: source-convention sensitivity, A1 in phase")
xs = [0.5, 0.5 + BOXW + 0.005]
for tag, s in (('y 0.78, z 0.25 (base)', sym(xs)), ('y 0.40 (centre nearer wall)', sym(xs, y=0.40)), ('z 0.49 (mid-box driver)', sym(xs, z=0.49))):
    r = line(Rm, s); RES.setdefault('R3', {})[tag] = r; show(tag[:22], r)
print("\nR4: A1 free 4-box scan with objective = mean seat sd only (25-60 Hz)")
AS = np.arange(0.30, 1.001, 0.05); TAUS = np.arange(0, 0.02501, 0.0005)
src0 = [(p, 1) for p, _ in LAY[A1]['src']]; Hi = [Rm.H(FO, [s], S8) for s in src0]
Jsd = lambda h: (20 * np.log10(np.abs(h))).std(1).mean()
cw = lambda q: (q[2] * q[0] * np.exp(-2j * np.pi * FO * q[1]))[:, None]
bestf = None
for st in [[(1, 0.0125, 1)] * 4] + [[(1, 0.0125, 1)] + [(float(rng.choice(AS)), float(rng.choice(TAUS)), int(rng.choice([1, -1]))) for _ in range(3)] for _ in range(3)]:
    par = list(st); Jc = Jsd(sum(cw(q) * h for q, h in zip(par, Hi)))
    for sweep in range(6):
        Jprev = Jc
        for i in range(4):
            others = sum(cw(q) * h for k, (q, h) in enumerate(zip(par, Hi)) if k != i)
            for pol_ in (1, -1):
                for a_ in AS:
                    for t_ in TAUS:
                        Jx = Jsd(others + cw((a_, t_, pol_)) * Hi[i])
                        if Jx < Jc - 1e-9: Jc = Jx; par[i] = (float(a_), float(t_), pol_)
        if Jprev - Jc < 1e-3: break
    if bestf is None or Jc < bestf[0]: bestf = (Jc, list(par))
Jc, par = bestf
print(f"   in-phase mean seat sd {Jsd(sum(Hi)):.2f} dB -> best {Jc:.2f} dB with " + '; '.join(f"box{i+1} x={src0[i][0][0]:.2f}: {'inv' if q[2] < 0 else 'pos'} {20*np.log10(q[0]):+.1f} dB {q[1]*1e3:.1f} ms" for i, q in enumerate(par)))
s = [(p, wfun(*q)) for (p, _), q in zip(src0, par)]; r = line(Rm, s); hr = headroom(Rm, s); r['headroom'] = hr['headroom']; RES['R4'] = dict(params=par, **r); show('A1 sd-only optimum', r)
print(f"   headroom vs 119 dB: {hr['headroom']:+.1f} dB; reference canceller mean seat sd on the same band: {Jsd(Rm.H(FO, LAY[REFC]['src'], S8)):.2f} dB")
json.dump(RES, open(os.path.join(HERE, 'out', 'step3_robust.json'), 'w'), indent=1)
