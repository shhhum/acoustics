"""END CORRECTION BY MOUTH SHAPE, NEARBY SURFACES AND NEIGHBOURING PORTS  (questions c and e).
Low-frequency radiation mass of a flat mouth in a large flat face ("flanged"), all air moving together:
    end-correction length  d = (1 / (2*pi*S)) * double integral over the mouth (and over every in-phase
    neighbour / mirror image) of 1/R.
A hard surface square to the face and touching the mouth (floor, side wall) = a mirror image of the mouth.
A second identical port driven in phase = the same sum.  Checks: circle 0.8488 r, square 0.4732 sqrt(S).
k = d / r_eq, r_eq = sqrt(S/pi)  (the study used k_outside = 0.6, k_inside = 0.85).
COMPUTED (numerical quadrature), not measured.  Real faces are finite: allow +-15 % on every d."""
import numpy as np, json
def area(P):
    x, y = P[:, 0], P[:, 1]; return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
def grid(P, n=70):
    x0, y0 = P.min(0); x1, y1 = P.max(0); h = max(x1 - x0, y1 - y0) / n
    gx = np.arange(x0 + h / 2, x1, h); gy = np.arange(y0 + h / 2, y1, h); X, Y = np.meshgrid(gx, gy); pts = np.c_[X.ravel(), Y.ravel()]
    ins = np.ones(len(pts), bool); c = P.mean(0)
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; nrm = np.array([-(b - a)[1], (b - a)[0]])
        if np.dot(c - a, nrm) < 0: nrm = -nrm
        ins &= ((pts - a) @ nrm) > 0
    pts = pts[ins]; return pts, np.full(len(pts), area(P) / len(pts))
def I_self(P, n=70, m=240):
    pts, w = grid(P, n); th = (np.arange(m) + 0.5) * 2 * np.pi / m; d = np.c_[np.cos(th), np.sin(th)]
    tmin = np.full((len(pts), m), np.inf)
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; e = b - a
        den = d[:, 0] * e[1] - d[:, 1] * e[0]                       # cross(d, e)
        ap = a[None, :] - pts                                        # (N,2)
        num = ap[:, 0] * e[1] - ap[:, 1] * e[0]                      # cross(a-p, e)
        with np.errstate(divide='ignore', invalid='ignore'):
            t = num[:, None] / den[None, :]
        t[~(t > 1e-12)] = np.inf
        tmin = np.minimum(tmin, t)
    return float((w[:, None] * tmin).sum() * 2 * np.pi / m)
def I_mut(P, Q, n=60):
    p, wp = grid(P, n); q, wq = grid(Q, n); tot = 0.0
    for i in range(0, len(p), 400):
        R = np.sqrt(((p[i:i + 400, None, :] - q[None, :, :])**2).sum(-1)); tot += (wp[i:i + 400, None] * wq[None, :] / R).sum()
    return float(tot)
def rect(x0, y0, w, h): return np.array([[x0, y0], [x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]], float)
def mirror_y(P): Q = P.copy(); Q[:, 1] *= -1; return Q[::-1]          # floor at y = 0
def mirror_x(P, x=0.0): Q = P.copy(); Q[:, 0] = 2 * x - Q[:, 0]; return Q[::-1]
def dcorr(P, others=()):
    S = area(P); I = I_self(P) + sum(I_mut(P, Q) for Q in others); d = I / (2 * np.pi * S); return d, d / np.sqrt(S / np.pi)
out = {}
def show(lab, P, others=()):
    d, k = dcorr(P, others); out[lab] = dict(d_mm=d * 1e3, k=k, S=area(P)); print(f"  {lab:74s} S {area(P):.4f} m2  d_out {d*1e3:5.0f} mm  k {k:.3f}"); return d
S = 0.106908
print("checks:"); th = np.linspace(0, 2 * np.pi, 97)[:-1]; show('circle r=1 (expect k 0.8488)', np.c_[np.cos(th), np.sin(th)]); show('square (expect d = 0.4732 sqrt(S), k 0.8387)', rect(0, 0, 1, 1))
a, b = 0.604, 0.177; Ian = 2 * (a * a * b * np.arcsinh(b / a) + a * b * b * np.arcsinh(a / b) + (a**3 + b**3 - (a * a + b * b)**1.5) / 3)
print(f"  604x177 closed form: d {Ian/(2*np.pi*a*b)*1e3:.1f} mm")
print("\nmouth shapes, all S = 0.1069 m2, in a large face, nothing else nearby (k_out; study assumed 0.6):")
show('rectangle 604x177 (the recorded slot)', rect(0, 1, a, b)); s = np.sqrt(S); show('square 327x327', rect(0, 1, s, s)); show('tall slot 170x629', rect(0, 1, 0.17, S / 0.17))
leg = np.sqrt(2 * S); tri = np.array([[0, 0], [leg, 0], [0, leg]], float) + [0, 1]; show(f'right-isosceles triangle, legs {leg*1e3:.0f} mm (45/45/90)', tri)
hh = np.sqrt(2 * S / (2 * np.tan(np.radians(22.5)))); bw = 2 * hh * np.tan(np.radians(22.5)); tri45 = np.array([[0, 0], [hh, -bw / 2], [hh, bw / 2]], float) + [0, 1]
show(f'isosceles triangle, 45 deg apex, height {hh*1e3:.0f}, base {bw*1e3:.0f} mm', tri45)
tw, bw2 = 0.20, 0.40; th_ = S / ((tw + bw2) / 2); trap = np.array([[0, 0], [bw2, 0], [bw2, th_ * 0 + 0], [tw, th_], [0, th_]], float)[[0, 1, 3, 4]] + [0, 1]
show(f'trapezium 400 / 200 wide x {th_*1e3:.0f} high (one side at 45-ish slope)', trap)
print("\nsame mouths sitting ON THE FLOOR (floor = mirror):")
P = rect(0, 0, a, b); d_ctrl_floor = show('rectangle 604x177 on the floor (the recorded design as built)', P, [mirror_y(P)])
P = rect(0, 0, s, s); show('square 327x327 on the floor', P, [mirror_y(P)])
P = np.array([[0, 0], [leg, 0], [0, leg]], float); show('right-isosceles triangle, one leg on the floor', P, [mirror_y(P)])
print("\nmouth on the SHORT END FACE (face only ~0.19 m wide inside; wall 18 mm from the mouth edge; floor):")
P = rect(0.018, 0, 0.17, S / 0.17); show('tall slot 170x629 on floor, beside the wall (floor + wall + corner images)', P, [mirror_y(P), mirror_x(P), mirror_x(mirror_y(P))])
P = rect(0.018, 0, 0.17, 0.0535 / 0.17); show('tall slot 170x315 (0.0535 m2) on floor, beside the wall', P, [mirror_y(P), mirror_x(P), mirror_x(mirror_y(P))])
print("\ntwo identical ports of 0.0535 m2 (231x231) in one face, in phase, clear gap g between them (no floor):")
s2 = np.sqrt(S / 2); P = rect(0, 1, s2, s2); d1 = show('one 231x231 alone', P)
for g in (0.036, 0.10, 0.30, 0.60):
    show(f'two 231x231, gap {g*1e3:.0f} mm (each port)', P, [rect(s2 + g, 1, s2, s2)])
print("\nstack pair: the two halves' mouths next to each other across the dividing wall (plane x = 0), on the floor:")
for lab, w_, h_, off in [('each half 300x356 mouth, 30 mm from the dividing plane', 0.300, S / 0.300, 0.030), ('each half 604x177 mouth, 30 mm from the dividing plane', 0.604, 0.177, 0.030),
                         ('each half 300x356 mouth, 350 mm from the dividing plane', 0.300, S / 0.300, 0.350)]:
    P = rect(off, 0, w_, h_); d_one = dcorr(P, [mirror_y(P)])[0]
    d_pair = show(lab + ' (pair driven together)', P, [mirror_y(P), mirror_x(P), mirror_x(mirror_y(P))])
    Leff0 = 0.9187
    print(f"      same mouth with only ONE half present: d {d_one*1e3:.0f} mm -> tuning with the pair is {34*np.sqrt(Leff0/(Leff0+d_pair-d_one)):.2f} Hz if the single half was 34.00 Hz")
print("\nfour ports in the stack pair (two 231x231 per half on the floor; per half one near the dividing plane, one 400 mm further out):")
Pa = rect(0.030, 0, s2, s2); Pb = rect(0.030 + s2 + 0.40, 0, s2, s2)
allp = [Pa, Pb]; imgs = lambda P: [mirror_y(P), mirror_x(P), mirror_x(mirror_y(P))]
for nm, P, O in (('inner port', Pa, Pb), ('outer port', Pb, Pa)):
    show(nm, P, imgs(P) + [O] + imgs(O))
print("\nwhat the recorded design's 'k_out = 0.6' means on the floor: computed d_out for 604x177 on the floor is "
      f"{d_ctrl_floor*1e3:.0f} mm against the assumed {0.6*np.sqrt(S/np.pi)*1e3:.0f} mm -> with L = 651 mm the lumped tuning would be "
      f"{34*np.sqrt(0.9187/(0.9187 - 0.6*np.sqrt(S/np.pi) + d_ctrl_floor)):.1f} Hz, not 34.0 (before the distributed-port effect).")
json.dump(out, open('results/04_shape_endcorr.json', 'w'), indent=1)
