# Fine canceller scan (same objective J as part1: mean seat-sd + flatness-sd, 25-60 Hz, 3 heights pooled) and
# metrics at the FIXED Addendum-2 setting (inverted, a 0.75 = -2.5 dB, 17.5 ms) so that geometry is the only variable.
import numpy as np, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from geom import *
TAG = os.environ.get('TAG', 'run'); FO = np.arange(25, 60.01, 0.5); FQ = np.array([28., 30, 40, 45, 50]); Z = [0.3, 0.9, 1.6]
def Jfun(h):
    Ld = 20 * np.log10(np.abs(h)); G = 10 * np.log10(np.mean(10 ** (Ld / 10), 1)); return Ld.std(1).mean() + G.std()
for pr in (False, True):
    Rm = room('new', 'P', pos_resolved=pr); S = np.concatenate([seats('new', z) for z in Z])
    Hf = Rm.H(FO, front_corners('new'), S); Hr = Rm.H(FO, rear_corners('new'), S)
    dBs = np.arange(-1.0, -4.01, -0.25); taus = np.arange(14.0, 21.01, 0.25)
    Jm = np.array([[Jfun(Hf - 10 ** (d / 20) * np.exp(-2j * np.pi * FO * t * 1e-3)[:, None] * Hr) for t in taus] for d in dBs])
    i, j = np.unravel_index(Jm.argmin(), Jm.shape); J0 = Jfun(Hf - 0.75 * np.exp(-2j * np.pi * FO * 0.0175)[:, None] * Hr)
    ok = Jm <= Jm.min() + 0.1
    print(f"[{TAG}] pos_resolved {pr}: optimum {dBs[i]:+.2f} dB, {taus[j]:.2f} ms, J {Jm.min():.3f}; J at fixed -2.5 dB/17.5 ms {J0:.3f}; front-only {Jfun(Hf):.3f}; "
          f"J within 0.1 of optimum for {dBs[ok.any(1)].max():+.2f}..{dBs[ok.any(1)].min():+.2f} dB, {taus[ok.any(0)].min():.2f}..{taus[ok.any(0)].max():.2f} ms")
    print("   J vs tau at -2.5 dB: " + ' '.join(f"{t:.0f}:{Jm[6, k]:.2f}" for k, t in enumerate(taus) if abs(t - round(t)) < 1e-9))
    for nm, srcs in (('front x4 (2/corner)', front_corners('new', 0.25) + front_corners('new', 0.90)),
                     ('canceller -2.5 dB 17.5 ms', front_corners('new') + rear_corners('new', canc(0.75, 0.0175)))):
        h = Rm.H(FQ, norm(srcs), S); L = 20 * np.log10(np.abs(h) / p_half(FQ)[:, None]); G = 10 * np.log10(np.mean(10 ** (L / 10), 1))
        print(f"   {nm:26s} G@28/30/40/45/50 " + '/'.join(f"{x:+.2f}" for x in G) + "  worst-decile deficit " + '/'.join(f"{x:.2f}" for x in G - np.percentile(L, 10, axis=1)) + "  sd " + '/'.join(f"{x:.2f}" for x in L.std(1)))
