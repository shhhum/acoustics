"""BENDS AND FOLDS (question d): how much acoustic length does a 90 deg bend or a 180 deg fold really have?
At 34 Hz the air in the port moves as an incompressible slug, so its inertia is found from potential flow
(Laplace equation) in the bent duct.  2-D finite-difference solve (own conjugate-gradient, numpy only).
Result is the 'equivalent straight length' of the duct, compared with the CENTRE-LINE length the study used.
Valid for a slot whose bend is in the thin direction (the recorded L-slot: 177 mm high, 604 wide).
COMPUTED.  Says nothing about turbulence (see report for loss coefficients, which are handbook values)."""
import numpy as np, json
def solve(mask, inlet, outlet, tol=1e-10):
    ny, nx = mask.shape; idx = -np.ones(mask.shape, int); free = mask & ~inlet & ~outlet; idx[free] = np.arange(free.sum()); n = free.sum()
    e0, e1 = [], []; b = np.zeros(n); deg = np.zeros(n)
    for dy, dx in ((0, 1), (1, 0)):
        A = (slice(0, ny - dy), slice(0, nx - dx)); B = (slice(dy, ny), slice(dx, nx))
        both = mask[A] & mask[B]
        ia, ib = idx[A][both], idx[B][both]; ina, inb = inlet[A][both], inlet[B][both]
        ff = (ia >= 0) & (ib >= 0); e0.append(ia[ff]); e1.append(ib[ff])
        for i_, other_in in ((ia, inb), (ib, ina)):
            sel = (i_ >= 0)
            # neighbour is free, inlet (phi=1) or outlet (phi=0): all count toward degree
            np.add.at(deg, i_[sel], 1.0); np.add.at(b, i_[sel & other_in], 1.0)
    e0 = np.concatenate(e0); e1 = np.concatenate(e1)
    def Aop(x): return deg * x - np.bincount(e0, x[e1], n) - np.bincount(e1, x[e0], n)
    x = np.full(n, 0.5); r = b - Aop(x); p = r.copy(); rs = r @ r
    for it in range(20000):
        Ap = Aop(p); al = rs / (p @ Ap); x += al * p; r -= al * Ap; rn = r @ r
        if rn < tol**2 * (b @ b): break
        p = r + rn / rs * p; rs = rn
    phi = np.zeros(mask.shape); phi[free] = x; phi[inlet] = 1.0
    # flux leaving the inlet cells
    Q = 0.0
    for dy, dx in ((0, 1), (1, 0)):          # no wrap-round: explicit neighbour slices
        A = (slice(0, ny - dy), slice(0, nx - dx)); B = (slice(dy, ny), slice(dx, nx))
        Q += ((1.0 - phi[B])[inlet[A] & free[B]]).sum() + ((1.0 - phi[A])[inlet[B] & free[A]]).sum()
    return 1.0 / Q            # resistance in 'squares' (cells cancel): equivalent length / width when multiplied by N
N = 32; a = 5; res = {}
def base(shape): return np.zeros(shape, bool)
# straight check
m = base((N, 6 * N)); m[:, :] = True; i_ = base(m.shape); i_[:, 0] = True; o_ = base(m.shape); o_[:, -1] = True
print(f"check straight duct: equivalent length {solve(m, i_, o_):.4f} widths, exact {(6*N-1)/N:.4f}")
def lbend(chamfer=0.0, ratio=1.0):
    """arms of width h (horizontal) and ratio*h (vertical); chamfer = fraction of the outer corner cut off at 45 deg"""
    W = int(round(ratio * N)); m = base(((a) * N + N, a * N + W)); m[:N, :] = True; m[:, a * N:] = True
    if chamfer:
        c = int(round(chamfer * min(N, W)))
        for k in range(c): m[k, a * N + W - (c - k):] = False
    i_ = base(m.shape); i_[:N, 0] = True; o_ = base(m.shape); o_[-1, a * N:] = True
    R = solve(m, i_, o_)            # = Lh/h + Lv/(ratio*h)
    Lh_c = (a * N - 0.5) / N + ratio / 2; Lv_c = (a * N - 0.5) / N + 0.5      # centre-line lengths (in h) of the two arms incl. the corner square
    return R, Lh_c + Lv_c / ratio
print("\n90 deg bend, duct width h in both arms (lengths in units of h):")
for lab, kw in [('sharp bend, square outer corner', {}), ('outer corner cut off at 45 deg, 50 %', dict(chamfer=0.5)), ('outer corner cut off at 45 deg, 100 % (mitre)', dict(chamfer=1.0))]:
    R, Lc = lbend(**kw); res[lab] = R - Lc; print(f"  {lab:48s}: equivalent length - centre-line length = {R-Lc:+.3f} h")
def ufold(g, t=0.1):
    """two parallel lanes of width h separated by a divider t*h thick, joined by a turn-round gap g*h at the end"""
    T = max(1, int(round(t * N))); G = int(round(g * N)); Lx = a * N + G; m = base((2 * N + T, Lx)); m[:, :] = True; m[N:N + T, :a * N] = False
    i_ = base(m.shape); i_[:N, 0] = True; o_ = base(m.shape); o_[N + T:, 0] = True
    R = solve(m, i_, o_); Lc = 2 * ((a * N - 0.5) / N + g / 2) + (1 + T / N)      # centre-line: each lane to mid-gap, then across between lane centres
    return R, Lc
print("\n180 deg fold round a divider (lane width h, divider 0.1 h, turn-round gap g):")
for g in (0.5, 0.75, 1.0, 1.5):
    R, Lc = ufold(g); res[f'ufold g={g}'] = R - Lc; print(f"  gap {g:.2f} h: equivalent length - centre-line length = {R-Lc:+.3f} h   (equivalent length of the whole turn beyond the divider tip: {R - 2*(a*N-0.5)/N:.3f} h)")
# (A 2-D 'port end facing a panel' probe was tried here and DISCARDED: in 2-D the side escape is a long thin
# channel, which a real box does not have, so the numbers were an artefact.  Negative result; see report limits.)
json.dump(res, open('results/05_bend_laplace.json', 'w'), indent=1)
