# Part 3: box in the room. Vented 21SW152-4, 300 L net, Fb 34 / Fb 29, BW4 HPF 27 Hz (and 24 Hz for Fb 29 ref),
# 90 Vrms or Xmax (15 mm) limited per frequency; flat +-3 dB 28-80 Hz with cut-only PEQ (part2.py's design(),
# imported verbatim from the unchanged script text). Seats: 8x8 x (0.3, 0.9, 1.6) in the specified window.
# Lumped box model reads ~0.9 dB hot vs the 00 Simulator -> 'corr' columns subtract 0.9 dB.
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist')
from geom import *
import box as B
src = open('/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/orig/roomphys/part2.py').read()
exec(src[src.index('def peq'):src.index('Fg=np.arange')].split('for lname,srcs in LAY.items()')[0])   # peq, design1, design, eqresp, gd
F = np.arange(18, 100.01, 0.5); CORR = -0.9; VB = 0.300
def vlim(Fb):
    _, x1, _ = B.box(F, 1.0, 'vented', Vb=VB, Fb=Fb); Vx = B.d['Xmax'] / (np.sqrt(2) * x1); return np.minimum(90., Vx), x1
CANC = {'old*': (0.75, 0.018), 'P': (0.75, 0.0175), 'R': (0.75, 0.0175)}
CFG = [('old*', 'old', 'R'), ('P', 'new', 'P'), ('R', 'new', 'R')]
pick = lambda arr, q: arr[np.argmin(abs(F - q))]
for name, g, var in CFG:
    Rm = room(g, var); S = np.concatenate([seats(g, z) for z in (0.3, 0.9, 1.6)]); S2 = np.concatenate([seats(g, z) for z in (1.6, 0.9)])
    a, tau = CANC[name]
    LAY = {'b4 front corners 2/corner': front_corners(g, 0.25) + front_corners(g, 0.90),
           'c4 front corners + rear-corner canceller': front_corners(g) + rear_corners(g, canc(a, tau))}
    print(f"\n=========== {name} (canceller a {a}, tau {tau*1e3:.1f} ms) ===========")
    for ln, srcs in LAY.items():
        for sl, SS in (('3 heights', S), ('1.6+0.9', S2)):
            Hr = Rm.H(F, srcs, SS)
            for bname, Fb, fc in (('V34/HPF27', 34, 27.), ('V29/HPF27', 29, 27.), ('V29/HPF24', 29, 24.)):
                U, _, _ = B.box(F, 90., 'vented', Vb=VB, Fb=Fb); hp = B.hpf(F, fc)
                p = Hr * (U * hp)[:, None]; Rdb = 10 * np.log10(np.mean(np.abs(p) ** 2, 1) / 2e-5 ** 2)
                T, filt, cur = design(Rdb, F, lo=28, hi=80)
                Vl, x1 = vlim(Fb); heq = eqresp(F, filt); band = (F >= 28) & (F <= 80)
                kk = 20 * np.log10(Vl / (90 * np.abs(hp * heq))); k = kk[band].min(); fk = F[band][np.argmin(kk[band])]
                xop = x1 * 90 * np.abs(hp * heq) * 10 ** (k / 20) * np.sqrt(2) * 1e3
                ps = Hr * (U * hp * heq * 10 ** (k / 20))[:, None]; Ls = 20 * np.log10(np.abs(ps) / 2e-5)
                p10 = np.percentile(Ls, 10, axis=1); avg = 10 * np.log10(np.mean(10 ** (Ls / 10), 1))
                peqs = '; '.join(f"{f0:.1f} Hz {gg:+.1f} dB Q{Q}" for f0, gg, Q in filt) or 'none'
                print(f"{ln[:3]} [{sl:9s}] {bname}: flat max {T+k:.1f} (corr {T+k+CORR:.1f}) limited @ {fk:.1f} Hz | PEQ: {peqs} | "
                      f"resid {cur[band].min()-T:+.1f}..{cur[band].max()-T:+.1f} | p10@40 {pick(p10,40):.1f} (corr {pick(p10,40)+CORR:.1f}), avg@40 {pick(avg,40):.1f}"
                      f" | p10@45/50 {pick(p10,45)+CORR:.1f}/{pick(p10,50)+CORR:.1f} corr | x@op max {xop.max():.1f} mm @ {F[xop.argmax()]:.1f} Hz (max 28-80 {xop[band].max():.1f})")
