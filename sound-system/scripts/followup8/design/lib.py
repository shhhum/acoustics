"""Own tools for the port design (2026-12-11, 'design' engineer).  MODELLED, nothing measured.

1. outer_endcorr(): outside end correction (m) of flat port mouths lying in one plane, by the low-frequency
   radiation-mass integral  d_i = 1/(2 pi S_i) * sum_j  integral integral 1/R dS_i dS_j   (all mouths moving
   in phase with the same air speed).  Mirror images (floor, a wall at right angles to the mouth plane, the
   other half's mouth) are passed in as extra rectangles.  Distant in-phase sources (images in the far walls,
   the other half's mouth round the corner) are added as point sources: d += sum S_j / (4 pi R_j).
   Checks: square -> 0.4732 sqrt(S); 604 x 177 -> 141.7 mm (closed form quoted in report 49).

2. interior_2d(): inside part of the port's acoustic mass for a FULL-HEIGHT port (floor-to-top slot, with or
   without horizontal shelves), where the air flow inside the box is the same at every height, so a plan-view
   (2-D) potential-flow solve is exact for rigid walls.  Uniform air speed is imposed at the mouth and the
   air is removed uniformly over the box plan (that is what compressing the box air does at low frequency).
   Effective length (mouth plane -> box) = w * sum(grad phi)^2 dA / q^2.  It contains the port's own length,
   the bend (if any), the inner end correction AND the small mass of the flow inside the cavity.
   Check: straight closed duct, port part L, cavity part D-L of the same width -> L + (D-L)/3 exactly.
"""
import numpy as np

def _cells(rect, h):
    u0, u1, z0, z1 = rect
    nu = max(1, int(round((u1 - u0) / h))); nz = max(1, int(round((z1 - z0) / h)))
    du = (u1 - u0) / nu; dz = (z1 - z0) / nz
    U, Z = np.meshgrid(u0 + (np.arange(nu) + .5) * du, z0 + (np.arange(nz) + .5) * dz)
    return U.ravel(), Z.ravel(), du * dz, du, dz

def _self_rect(a, b):
    """integral over a x b rectangle (twice) of 1/R, closed form."""
    d = np.hypot(a, b)
    return 2 * (a * a * b * np.arcsinh(b / a) + a * b * b * np.arcsinh(a / b)) - 2 / 3 * (d**3 - a**3 - b**3)

def outer_endcorr(mouths, images=(), points=(), h=0.008, far=1.0, R0=0.25):
    """mouths, images: lists of (u0,u1,z0,z1) rectangles in the mouth plane (m).  points: list of (S, R).
    far, R0: weight applied to contributions from pairs of points more than R0 apart (far < 1 imitates a
    baffle that is NOT a big flat plane beyond R0, e.g. the 231 mm end face with the front face receding at
    45 deg behind it: the air there has 135 deg to spread into instead of 90, factor 0.67).
    Returns list of end-correction lengths, one per mouth."""
    src = [(_cells(r, h)) for r in list(mouths) + list(images)]
    out = []
    for i, r in enumerate(mouths):
        Ui, Zi, dA, du, dz = src[i]
        S = (r[1] - r[0]) * (r[3] - r[2])
        tot = 0.0
        for j, (Uj, Zj, dAj, duj, dzj) in enumerate(src):
            R = np.hypot(Ui[:, None] - Uj[None, :], Zi[:, None] - Zj[None, :])
            if j == i:
                np.fill_diagonal(R, np.inf)
                tot += (np.where(R > R0, far, 1.0) / R).sum() * dA * dAj + len(Ui) * _self_rect(du, dz)
            else:
                tot += (np.where(R > R0, far, 1.0) / np.maximum(R, 0.5 * min(du, dz))).sum() * dA * dAj
        d = tot / (2 * np.pi * S) + sum(Sj / (4 * np.pi * Rj) for Sj, Rj in points)
        out.append(d)
    return out

def mirror(rects, axis, pos=0.0):
    """mirror rectangles in the line u = pos (axis 'u') or z = pos (axis 'z')."""
    o = []
    for u0, u1, z0, z1 in rects:
        o.append((2 * pos - u1, 2 * pos - u0, z0, z1) if axis == 'u' else (u0, u1, 2 * pos - z1, 2 * pos - z0))
    return o

# ---------------------------------------------------------------------------------------------- 2-D interior
def _inside(poly, X, Y):
    ins = np.zeros(X.shape, bool)
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        c = ((y1 > Y) != (y2 > Y)) & (X < (x2 - x1) * (Y - y1) / (y2 - y1 + 1e-300) + x1)
        ins ^= c
    return ins

def _segdist(X, Y, a, b):
    ax, ay = a; bx, by = b
    vx, vy = bx - ax, by - ay
    t = np.clip(((X - ax) * vx + (Y - ay) * vy) / (vx * vx + vy * vy), 0, 1)
    return np.hypot(X - ax - t * vx, Y - ay - t * vy)

def interior_2d(cavity, port_polys, walls, mouth, h=0.003, wall_t=0.018, tol=1e-9, maxit=40000):
    """cavity: polygon (inner outline of the box, any frame, metres).
    port_polys: polygons that are AIR and belong to the port (through-panel opening and the channel);
                air is NOT removed inside them (the port air is treated as incompressible here).
    walls: list of (a, b) centre-line segments of internal partitions, thickness wall_t (blocked).
    mouth: ('x', x_value, y0, y1) or ('y', y_value, x0, x1): straight mouth line on the outside of the air
           region, aligned with the grid, where uniform outflow is imposed.
    Returns dict(Leff, w) with Leff = effective length from the mouth plane into the box (m)."""
    pts = np.array(list(cavity) + [p for poly in port_polys for p in poly])
    x0, y0 = pts.min(0) - 2 * h; x1, y1 = pts.max(0) + 2 * h
    nx = int(np.ceil((x1 - x0) / h)); ny = int(np.ceil((y1 - y0) / h))
    X, Y = np.meshgrid(x0 + (np.arange(nx) + .5) * h, y0 + (np.arange(ny) + .5) * h, indexing='ij')
    inport = np.zeros(X.shape, bool)
    for poly in port_polys:
        inport |= _inside(poly, X, Y)
    air = _inside(cavity, X, Y) | inport
    for a, b in walls:
        air &= ~(_segdist(X, Y, a, b) < wall_t / 2)
    inport &= air
    # mouth cells: air cells adjacent to the mouth line, inside its span
    kind, v, s0, s1, side = mouth                 # side = +1: air lies at coordinates below v; -1: above v
    Cn, Ct = (X, Y) if kind == 'x' else (Y, X)
    dist = (v - Cn) * side
    mc = air & (dist > 0) & (dist < h) & (Ct > s0) & (Ct < s1)       # the one outermost layer of air cells
    w = s1 - s0
    nm = mc.sum()
    delta = float(dist[mc].mean())                # mouth-cell centres sit this far inside the mouth plane
    q = 1.0 * w                                   # 2-D flux for unit speed at the mouth
    b = np.zeros(X.shape)
    b[mc] = -(q / nm) / h**2                      # outflow, spread over the mouth cells
    cav = air & ~inport
    b[cav] += q / (cav.sum() * h**2)              # uniform source over the cavity plan (balances the outflow)
    # flood-fill check: all air connected to the mouth
    def Aop(p):
        r = np.zeros_like(p)
        for ax, sh in ((0, 1), (0, -1), (1, 1), (1, -1)):
            pn = np.roll(p, sh, axis=ax); an = np.roll(air, sh, axis=ax)
            link = air & an
            r += np.where(link, p - pn, 0.0)
        return r / h**2
    # CG on A p = b  (A = -Laplacian with Neumann walls, singular: fix the mean)
    bb = np.where(air, b, 0.0); bb[air] -= bb[air].mean()
    p = np.zeros_like(bb); r = bb.copy(); d = r.copy(); rs = (r * r).sum(); r0 = rs
    for it in range(maxit):
        Ad = Aop(d)
        al = rs / (d * Ad).sum()
        p += al * d; r -= al * Ad
        rn = (r * r).sum()
        if rn < tol**2 * r0: break
        d = r + rn / rs * d; rs = rn
    E = 0.0
    for ax in (0, 1):
        pn = np.roll(p, -1, axis=ax); an = np.roll(air, -1, axis=ax)
        link = air & an
        E += (np.where(link, pn - p, 0.0)**2).sum()       # (dphi/h)^2 * h^2 per link
    return dict(Leff=E * w / q**2 + delta, w=w, iters=it, cells=int(air.sum()), cav_area=float(cav.sum() * h**2),
                port_area=float(inport.sum() * h**2), air=air, phi=p)

if __name__ == '__main__':
    a = 1.0
    print("square: d/sqrt(S) = %.4f (exact 0.4732)" % outer_endcorr([(0, a, 0, a)], h=0.02)[0])
    print("604x177: %.1f mm (closed form 141.7)" % (outer_endcorr([(0, .604, 0, .177)], h=0.006)[0] * 1e3))
    # straight closed duct: port 0.5 m + cavity part 1.0 m, width 0.1 -> 0.5 + 1.0/3 = 0.8333
    for h in (0.01, 0.005):
        r = interior_2d([(0, 0), (1.0, 0), (1.0, 0.1), (0, 0.1)], [[(1.0, 0), (1.5, 0), (1.5, 0.1), (1.0, 0.1)]], [], ('x', 1.5, 0, 0.1, 1), h=h)
        print("closed duct h=%.3f: Leff %.4f (exact 0.8333), iters %d" % (h, r['Leff'], r['iters']))
    # flanged 2-D slot into a big square cavity vs a diagonal copy of the same thing (staircase test)
    import math
    for ang in (0, 45):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        rot = lambda P: [(x * c - y * s, x * s + y * c) for x, y in P]
        cav = [(0, 0), (0.8, 0), (0.8, 0.8), (0, 0.8)]
        prt = [(0.8, 0.35), (1.1, 0.35), (1.1, 0.45), (0.8, 0.45)]
        if ang == 0:
            r = interior_2d(cav, [prt], [], ('x', 1.1, 0.35, 0.45, 1), h=0.004)
            print("slot 0.1 x 0.3 into 0.8 square, axis-aligned: Leff %.4f" % r['Leff'])
