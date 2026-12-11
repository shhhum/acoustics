"""Reviewer's own 3-D potential-flow solver (2026-12-11, adversarial physics review of report 51).
MODELLED, nothing measured.  Written from scratch; imports nothing from the reviewed folders.

Purpose: get the port's TOTAL low-frequency acoustic mass in ONE solve that contains the air inside the box,
the port channel and the air outside (floor, room walls, cabinet faces, the other half), instead of adding
an inside solve to an outside piston integral as the designer did.

Problem solved on a uniform grid (cell h):  div grad phi = -s  in the box cavity (s uniform: the box air is
compressed uniformly at low frequency),  0 in the port and outside,  d(phi)/dn = 0 on every rigid surface,
phi = 0 on a far surface at radius R from the room corner.  With unit volume flow Q per driven half,
    E = integral |grad phi|^2 dV ,   acoustic mass M = rho E / Q^2 ,   L_eff = E * A_port / Q^2 .
The flow beyond R (a monopole into the solid angle OMEGA of the room corner) adds  n_driven * A / (OMEGA R).
Solver: Jacobi-preconditioned conjugate gradients, matrix-free, numpy only.
"""
import numpy as np, time


def solve(air, src, dirich, h, tol=1e-7, maxit=20000, log=None):
    """air: bool 3-D (True = air).  src: float 3-D volume-flow source per cell (m3/s).  dirich: bool (phi=0).
    Returns phi and per-cell energy density integral (m^5/s^2 per cell, i.e. |grad phi|^2 * h^3 shared)."""
    free = air & ~dirich
    lx = (air[1:] & air[:-1]).astype(np.float64)
    ly = (air[:, 1:] & air[:, :-1]).astype(np.float64)
    lz = (air[:, :, 1:] & air[:, :, :-1]).astype(np.float64)
    diag = np.zeros(air.shape)
    diag[1:] += lx; diag[:-1] += lx; diag[:, 1:] += ly; diag[:, :-1] += ly; diag[:, :, 1:] += lz; diag[:, :, :-1] += lz
    diag[diag == 0] = 1.0
    fm = free.astype(np.float64)

    def A(p):
        r = np.zeros_like(p)
        d = (p[1:] - p[:-1]) * lx; r[1:] += d; r[:-1] -= d
        d = (p[:, 1:] - p[:, :-1]) * ly; r[:, 1:] += d; r[:, :-1] -= d
        d = (p[:, :, 1:] - p[:, :, :-1]) * lz; r[:, :, 1:] += d; r[:, :, :-1] -= d
        return r * fm
    b = src / h * fm                      # sum_links (p_i - p_j) * h = source_i
    p = np.zeros_like(b); r = b.copy(); z = r / diag; d = z.copy(); rz = (r * z).sum(); b2 = (b * b).sum()
    t0 = time.time()
    for it in range(maxit):
        Ad = A(d); al = rz / (d * Ad).sum()
        p += al * d; r -= al * Ad
        rr = (r * r).sum()
        if it % 200 == 0 and log: log(f"    it {it} rel.res {np.sqrt(rr / b2):.2e}  E {h * (p * b).sum():.6f}  {time.time() - t0:.0f}s")
        if rr < tol * tol * b2: break
        z = r / diag; rzn = (r * z).sum(); d = z + rzn / rz * d; rz = rzn
    # energy per cell: each link's (dphi)^2 * h split between its two cells
    e = np.zeros_like(p)
    q = ((p[1:] - p[:-1]) ** 2) * lx * h / 2; e[1:] += q; e[:-1] += q
    q = ((p[:, 1:] - p[:, :-1]) ** 2) * ly * h / 2; e[:, 1:] += q; e[:, :-1] += q
    q = ((p[:, :, 1:] - p[:, :, :-1]) ** 2) * lz * h / 2; e[:, :, 1:] += q; e[:, :, :-1] += q
    return p, e, it


def in_poly(poly, X, Y):
    ins = np.zeros(X.shape, bool); n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if y1 == y2: continue
        ins ^= ((y1 > Y) != (y2 > Y)) & (X < (x2 - x1) * (Y - y1) / (y2 - y1) + x1)
    return ins
