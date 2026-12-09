# Review (2026-12-09): INDEPENDENT re-derivation, no code shared with the specialist's model.
# Own rigid-wall modal sum, cos mode shapes, ONE damping number for every mode (T60 given), optional leakier
# zero-order mode. Purpose: do the headline numbers (A1 all-front vs REF-C rear canceller: worst-tenth deficit at
# 28/35/40/45/50 Hz, 25-50 Hz decay) survive a different damping model? All numbers [S].
import numpy as np, itertools
c, rho = 343.0, 1.2
Lx, Ly, Lz = 6.24, 5.81, 2.84; V = Lx * Ly * Lz
def modes(fmax=220.):
    M = []
    for nx, ny, nz in itertools.product(range(9), range(9), range(5)):
        f = c / 2 * np.sqrt((nx / Lx) ** 2 + (ny / Ly) ** 2 + (nz / Lz) ** 2)
        if f < fmax: M.append((f, nx, ny, nz))
    return np.array(M)
M = modes()
lam = np.prod(np.where(M[:, 1:] > 0, 0.5, 1.0), axis=1)
def psi(P):
    P = np.atleast_2d(P)
    return np.cos(np.outer(P[:, 0], M[:, 1]) * np.pi / Lx) * np.cos(np.outer(P[:, 1], M[:, 2]) * np.pi / Ly) * np.cos(np.outer(P[:, 2], M[:, 3]) * np.pi / Lz)
def H(F, srcs, R, T60=0.5, T0=None):
    """srcs: list of (pos, gain, delay_s). returns (nF, nR) pressure per unit volume velocity"""
    F = np.asarray(F, float); w = 2 * np.pi * F
    d = np.full(len(M), 6.91 / T60)
    if T0 is not None: d[M[:, 0] == 0] = 6.91 / T0
    wn = 2 * np.pi * M[:, 0]
    den = 1 / (wn[None, :] ** 2 - w[:, None] ** 2 + 2j * d[None, :] * w[:, None])
    pr = psi(R) / lam
    out = np.zeros((len(F), len(np.atleast_2d(R))), complex)
    for pos, g, tau in srcs:
        ps = psi(pos)[0]
        out += (g * np.exp(-1j * w * tau))[:, None] * (rho * c ** 2 / V * 1j * w[:, None] * ((den * ps[None, :]) @ pr.T))
    return out
def seats(n):
    return np.array([(x, y, z) for z in (0.3, 0.9, 1.6) for y in np.linspace(1.5, Ly - 0.8, n) for x in np.linspace(1.0, Lx - 1.0, n)])
def deficit(h):
    L = 20 * np.log10(np.abs(h)); avg = 10 * np.log10(np.mean(10 ** (L / 10), 1)); return avg - np.percentile(L, 10, axis=1)
Y, Z = 0.78, 0.25
A1 = [((x, Y, Z), 1, 0) for x in (0.5, 1.21, Lx - 0.5, Lx - 1.21)]
RA = [((x, Y, Z), 1, 0) for x in (0.5, Lx - 0.5)]
RC = RA + [((x, Ly - Y, Z), -0.75, 0.0175) for x in (0.5, Lx - 0.5)]
FT = np.array([28., 35, 40, 45, 50])
def decay(srcs, T60, T0):
    df = 0.05; F = np.arange(df, 200.0001, df); fs = 400.
    s = 1j * F / 25.; hp = s ** 4 / ((s ** 2 + 0.765367 * s + 1) * (s ** 2 + 1.847759 * s + 1))
    s = 1j * F / 50.; lp = 1 / ((s ** 2 + 0.765367 * s + 1) * (s ** 2 + 1.847759 * s + 1))
    S = np.array([(x, y, z) for z in (0.3, 0.9, 1.6) for y in np.linspace(1.5, Ly - 0.8, 4) for x in np.linspace(1.0, Lx - 1.0, 4)])
    Hs = H(F, srcs, S, T60, T0) * (hp * lp)[:, None]
    h = np.fft.irfft(np.vstack([np.zeros((1, Hs.shape[1])), Hs]), axis=0)
    e = np.mean(h ** 2, axis=1); E = np.cumsum(e[::-1])[::-1]; L = 10 * np.log10(E / E[0]); t = np.arange(len(L)) / fs
    t0 = lambda x: t[np.argmax(L <= x)]
    return (t0(-25) - t0(-5)) * 3
print("axial modes (Hz): width (1,0,0) %.1f, depth (0,1,0) %.1f, (2,0,0) %.1f, (0,2,0) %.1f, height (0,0,1) %.1f" % (c/2/Lx, c/2/Ly, c/Lx, c/Ly, c/2/Lz))
print("depth-mode node (0,1,0): y = %.2f m from the front wall; (0,2,0) nodes at %.2f and %.2f m" % (Ly/2, Ly/4, 3*Ly/4))
print("worst-tenth deficit dB at 28/35/40/45/50 Hz, 8x8 | 16x16 grid, 3 heights pooled; own model")
for T60, T0 in ((0.5, None), (0.5, 0.1), (0.3, None), (0.3, 0.1), (0.8, None), (0.2, 0.1)):
    print(f"\n all modes T60 {T60} s, zero-order mode T60 {T0 if T0 else T60} s")
    for nm, s in (('REF-A 2 front corners', RA), ('A1 two per front corner', A1), ('REF-C rear canceller -2.5 dB 17.5 ms inv', RC)):
        d8 = deficit(H(FT, s, seats(8), T60, T0)); d16 = deficit(H(FT, s, seats(16), T60, T0))
        print(f"   {nm:42s} " + ' / '.join(f"{a:4.1f}" for a in d8) + "  | " + ' / '.join(f"{a:4.1f}" for a in d16) + f"   decay 25-50 Hz {decay(s, T60, T0):.2f} s")
