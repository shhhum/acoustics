"""model2.py - independent second coverage model for the stack-orientation question (report 46).

Written from scratch on 2026-12-10 (Claude Fable 5.2 analyst). It does NOT import or copy
scripts/followup5/coverage/hmodel.py. Nothing here is measured.

What it computes
  * direct sound of each top (point source at the horn mouth centre, horn directivity below)
  * first-order image-source reflections from 6 surfaces: near/far side wall, front wall, rear wall,
    floor, ceiling (ceiling = slab at 2.84 m, or the soffit underside at 2.13 m when the bounce point
    lies under a side soffit). Side-wall bounces that land in a side opening are dropped.
  * everything is summed as ENERGY (no interference), octave bands 500 Hz - 8 kHz, on-axis response
    assumed equalised flat, bands combined with A-weighting.

Coordinates: x across the room (0 = left side wall, 6.24 = right side wall), y from the front wall
(0) to the rear wall (5.81), z up. Yaw 0 deg = facing +y (straight down the room), 90 deg = facing
across the room along the front wall. Left stack sits in the corner x=0,y=0; right stack is its mirror.

Horn directivity ("TABLE" model, default)
  Off-axis attenuation is interpolated, in dB, through anchor angles at -6/-12/-18/-24 dB.
  -12/-18/-24 dB anchors: digitised B&C ME464 contour map (me464_digitised.json), averaged per octave.
  -6 dB anchor: nominal half-angle (40 deg H x 30 deg V for "80 x 60"), or the diffraction limit of a
  rectangular aperture of the mouth size if that is wider (sin(theta6) = 0.603 * wavelength / mouth).
  Inside -6 dB the lobe is parabolic in dB. Horizontal and vertical are combined ELLIPTICALLY: for a
  direction at total off-axis angle g and roll angle psi around the axis, each anchor angle is
  1/sqrt(cos^2(psi)/H^2 + sin^2(psi)/V^2). Floor -30 dB.
Alternative lobe ("COS"): cos^n, n set so that -6 dB falls at the same anchor; -30 dB behind.
Alternative lobe ("P13"): -6 dB * (g/theta6)^1.3, the formula quoted in report 35 (re-implemented from
  the report text, with this file's elliptical combination) - used only to explain control gaps.
"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = 343.0
LX, LY, LZ = 6.24, 5.81, 2.84
SOFFIT_DEPTH, SOFFIT_Z = 1.0, 2.13
OPEN_Y0, OPEN_Y1, OPEN_Z = 2.91, 3.88, 2.16
W_STACK, D_STACK, GAP = 1.41, 0.717, 0.02
MOUTH_W, MOUTH_H = 0.575, 0.505
MOUTH_Z = 1.72
TILT_DEG = 10.0
BANDS = [500, 1000, 2000, 4000, 8000]
A_WEIGHT_DB = {500: -3.2, 1000: 0.0, 2000: 1.2, 4000: 1.0, 8000: -1.1}      # standard values [M]
AIR_DB_PER_M = {500: 0.003, 1000: 0.005, 2000: 0.010, 4000: 0.030, 8000: 0.100}  # ~20 C, 50 % RH [M]
EARS = [0.3, 0.9, 1.6]  # lying, sitting, standing

# energy reflectances (fraction of energy reflected). GUESSES, three rooms.
ROOMS = {
    "none":   dict(wall=0.0, floor=0.0, ceil=0.0),
    "dead":   dict(wall=0.15, floor=0.60, ceil=0.30),
    "medium": dict(wall=0.40, floor=0.80, ceil=0.50),
    "live":   dict(wall=0.70, floor=0.90, ceil=0.80),
    "r35like": dict(wall=0.14, floor=0.90, ceil=0.50),   # the reflectances report 35 states it used (control only)
}

_dig = json.load(open(os.path.join(HERE, "me464_digitised.json")))
_rows = np.array(_dig["rows"], float)
_BAND_ROWS = {500: [500, 630], 1000: [800, 1000, 1250], 2000: [1600, 2000, 2500],
              4000: [3150, 4000, 5000], 8000: [6300, 8000, 10000]}


def band_anchors(band, h6_nom=40.0, v6_nom=30.0):
    """Half-angles (deg) at -6,-12,-18,-24 dB for H and V in one octave band."""
    sel = np.isin(_rows[:, 0], _BAND_ROWS[band])
    r = np.minimum(_rows[sel, 1:], 170.0).mean(axis=0)   # H12,H18,H24,V12,V18,V24
    lam = C / band

    def six(nom, mouth, a12):
        s = 0.603 * lam / mouth
        diff = 90.0 if s >= 1 else math.degrees(math.asin(s))
        return min(max(nom, diff), 0.75 * a12)

    H = [six(h6_nom, MOUTH_W, r[0]), r[0], r[1], r[2]]
    V = [six(v6_nom, MOUTH_H, r[3]), r[3], r[4], r[5]]
    for A in (H, V):
        for i in range(1, 4):
            A[i] = max(A[i], A[i - 1] + 5.0)
    return np.array(H), np.array(V)


class Horn:
    def __init__(self, h6=40.0, v6=30.0, lobe="TABLE"):
        self.h6, self.v6, self.lobe = h6, v6, lobe
        self.anch = {b: band_anchors(b, h6, v6) for b in BANDS}

    def gain_db(self, band, g_deg, cos2psi):
        """Attenuation (dB, <= 0) at total off-axis angle g_deg; cos2psi = cos^2 of roll (1 = horizontal plane)."""
        H, V = self.anch[band]
        sin2 = 1.0 - cos2psi
        a = [1.0 / np.sqrt(cos2psi / H[k] ** 2 + sin2 / V[k] ** 2) for k in range(4)]
        g = np.asarray(g_deg, float)
        if self.lobe == "COS":
            h = np.radians(np.minimum(a[0], 85.0))
            n = -6.0 / (20 * np.log10(np.cos(h)))
            c = np.cos(np.radians(np.minimum(g, 89.9)))
            out = 20 * n * np.log10(np.maximum(c, 1e-6))
            out = np.where(g >= 90, -30.0, out)
            return np.maximum(out, -30.0)
        if self.lobe == "P13":
            return np.maximum(-6.0 * (g / a[0]) ** 1.3, -30.0)
        out = -6.0 * (g / a[0]) ** 2
        lev = [-6.0, -12.0, -18.0, -24.0]
        for k in range(3):
            seg = lev[k] + (lev[k + 1] - lev[k]) * (g - a[k]) / (a[k + 1] - a[k])
            out = np.where(g > a[k], seg, out)
        slope = (lev[3] - lev[2]) / (a[3] - a[2])
        out = np.where(g > a[3], lev[3] + slope * (g - a[3]), out)
        return np.maximum(out, -30.0)


def stack_geometry(yaw_deg, side="L"):
    """Rectangular 1.41 x 0.717 m footprint rotated by yaw and pushed into its front corner with a
    20 mm gap to both walls. Returns dict(centre, mouth(xy), facing(xy), corners)."""
    t = math.radians(yaw_deg)
    f = np.array([math.sin(t), math.cos(t)])          # facing
    l = np.array([math.cos(t), -math.sin(t)])         # lateral (along the 1.41 m face)
    hx = (W_STACK * abs(l[0]) + D_STACK * abs(f[0])) / 2
    hy = (W_STACK * abs(l[1]) + D_STACK * abs(f[1])) / 2
    c = np.array([GAP + hx, GAP + hy])
    m = c + f * D_STACK / 2
    corners = np.array([c + sa * l * W_STACK / 2 + sb * f * D_STACK / 2
                        for sa, sb in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    if side == "R":
        mir = lambda p: np.array([LX - p[0], p[1]])
        c, m = mir(c), mir(m)
        f = np.array([-f[0], f[1]]); l = np.array([-l[0], l[1]])
        corners = np.array([mir(p) for p in corners])
    return dict(centre=c, mouth=m, facing=f, lateral=l, corners=corners, yaw=yaw_deg, side=side)


class Source:
    """A top: position (3,), aim yaw (deg, in the L-stack convention), side, tilt down (deg)."""
    def __init__(self, pos, yaw_deg, side="L", tilt_deg=TILT_DEG, footprint=None):
        self.pos = np.asarray(pos, float)
        t, e = math.radians(yaw_deg), math.radians(tilt_deg)
        sx = 1.0 if side == "L" else -1.0
        self.aim = np.array([sx * math.sin(t) * math.cos(e), math.cos(t) * math.cos(e), -math.sin(e)])
        self.right = np.array([sx * math.cos(t), -math.sin(t), 0.0])
        self.up = np.cross(self.right, self.aim) * (1.0)
        self.up = self.up / np.linalg.norm(self.up)
        self.side = side
        self.footprint = footprint


def whole_stack_source(yaw_deg, side="L", setback=0.0, tilt_deg=TILT_DEG):
    g = stack_geometry(yaw_deg, side)
    p = g["mouth"] - setback * g["facing"]
    return Source([p[0], p[1], MOUTH_Z], yaw_deg, side, tilt_deg, footprint=g)


def _pattern(horn, band, pos, aim, right, up, P):
    d = P - pos
    r = np.linalg.norm(d, axis=1)
    dn = d / r[:, None]
    a = dn @ aim; rr = dn @ right; uu = dn @ up
    g = np.degrees(np.arccos(np.clip(a, -1, 1)))
    den = rr ** 2 + uu ** 2
    cos2psi = np.where(den > 1e-12, rr ** 2 / np.maximum(den, 1e-12), 1.0)
    gain = horn.gain_db(band, g, cos2psi)
    return 10 ** (gain / 10) / r ** 2 * 10 ** (-AIR_DB_PER_M[band] * r / 10), r


def _mirror(v, axis, plane=None):
    w = np.array(v, float)
    w[axis] = (2 * plane - w[axis]) if plane is not None else -w[axis]
    return w


def source_field(src, horn, P, room):
    """Returns dict band -> (direct_energy[N], reflected_energy[N]) and direct path length[N].
    Energies are relative to this top's on-axis level at 1 m (= 1.0)."""
    R = ROOMS[room]
    out = {}
    rdir = None
    for b in BANDS:
        Ed, rdir = _pattern(horn, b, src.pos, src.aim, src.right, src.up, P)
        Er = np.zeros(len(P))
        if room != "none":
            # walls: (axis, plane, reflectance key)
            for axis, plane in ((0, 0.0), (0, LX), (1, 0.0), (1, LY)):
                ip = _mirror(src.pos, axis, plane)
                e, _ = _pattern(horn, b, ip, _mirror(src.aim, axis), _mirror(src.right, axis),
                                _mirror(src.up, axis), P)
                refl = np.full(len(P), R["wall"])
                if axis == 0:   # side wall: is the bounce point in an opening?
                    tt = (plane - ip[0]) / (P[:, 0] - ip[0])
                    yb = ip[1] + tt * (P[:, 1] - ip[1]); zb = ip[2] + tt * (P[:, 2] - ip[2])
                    refl = np.where((yb > OPEN_Y0) & (yb < OPEN_Y1) & (zb < OPEN_Z), 0.0, refl)
                Er += refl * e
            # floor
            ip = _mirror(src.pos, 2, 0.0)
            e, _ = _pattern(horn, b, ip, _mirror(src.aim, 2), _mirror(src.right, 2), _mirror(src.up, 2), P)
            Er += R["floor"] * e
            # ceiling: slab (valid if bounce point is between the soffits) or soffit underside
            for zc, under_soffit in ((LZ, False), (SOFFIT_Z, True)):
                ip = _mirror(src.pos, 2, zc)
                e, _ = _pattern(horn, b, ip, _mirror(src.aim, 2), _mirror(src.right, 2), _mirror(src.up, 2), P)
                tt = (zc - ip[2]) / (P[:, 2] - ip[2])
                xb = ip[0] + tt * (P[:, 0] - ip[0])
                in_soffit = (xb < SOFFIT_DEPTH) | (xb > LX - SOFFIT_DEPTH)
                Er += R["ceil"] * e * (in_soffit == under_soffit)
        out[b] = (Ed, Er)
    return out, rdir


_W = np.array([10 ** (A_WEIGHT_DB[b] / 10) for b in BANDS]); _W = _W / _W.sum()


def broadband(per_band):
    """A-weighted band-combination of an array-per-band dict or list -> energy array."""
    return sum(w * e for w, e in zip(_W, per_band))


def db(x):
    return 10 * np.log10(np.maximum(x, 1e-30))


# ---------------------------------------------------------------- floor grids
def _dist_to_rect(P2, g):
    """Signed-ish distance of 2-D points to a stack footprint (0 inside) and local coords."""
    d = P2 - g["centre"]
    lf = d @ g["facing"]; ll = d @ g["lateral"]
    dx = np.maximum(np.abs(ll) - W_STACK / 2, 0); dy = np.maximum(np.abs(lf) - D_STACK / 2, 0)
    return np.hypot(dx, dy), lf, ll


def floor_grid(step=0.1, wall_margin=0.3):
    xs = np.arange(wall_margin, LX - wall_margin + 1e-9, step)
    ys = np.arange(wall_margin, LY - wall_margin + 1e-9, step)
    X, Y = np.meshgrid(xs, ys)
    return np.column_stack([X.ravel(), Y.ravel()])


def stack_floor_mask(P2, geoms, keepout=0.3):
    """Free floor for a given pair of stack footprints: >= keepout from each footprint, and not in the
    dead pocket directly behind a stack (behind its front face, within its 1.41 m span)."""
    ok = np.ones(len(P2), bool)
    near = np.full(len(P2), 1e9)
    for g in geoms:
        dist, lf, ll = _dist_to_rect(P2, g)
        ok &= dist >= keepout
        ok &= ~((lf < D_STACK / 2) & (np.abs(ll) <= W_STACK / 2))
        near = np.minimum(near, dist)
    return ok, near


def with_heights(P2, ears=EARS):
    return np.vstack([np.column_stack([P2, np.full(len(P2), z)]) for z in ears])


# ---------------------------------------------------------------- power budget (objective e)
def fibonacci_sphere(n=20000):
    i = np.arange(n) + 0.5
    ph = np.arccos(1 - 2 * i / n); th = math.pi * (1 + 5 ** 0.5) * i
    return np.column_stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)])


_DIRS = fibonacci_sphere()


def power_budget(src, horn):
    """Share of one top's radiated power (A-weighted over bands) whose FIRST hit is each surface.
    Left-stack naming: near side wall = x=0 for side L."""
    d = _DIRS
    with np.errstate(divide="ignore", invalid="ignore"):
        tx = np.where(d[:, 0] > 0, (LX - src.pos[0]) / d[:, 0], (0 - src.pos[0]) / d[:, 0])
        ty = np.where(d[:, 1] > 0, (LY - src.pos[1]) / d[:, 1], (0 - src.pos[1]) / d[:, 1])
        tz = np.where(d[:, 2] > 0, (LZ - src.pos[2]) / d[:, 2], (0 - src.pos[2]) / d[:, 2])
    t = np.minimum(np.minimum(tx, ty), tz)
    hit = src.pos + d * t[:, None]
    which = np.argmin(np.column_stack([tx, ty, tz]), axis=1)
    near_x = 0.0 if src.side == "L" else LX
    lab = np.empty(len(d), dtype=object)
    side_hit = which == 0
    is_near = side_hit & (np.abs(hit[:, 0] - near_x) < 1e-6)
    in_open = side_hit & (hit[:, 1] > OPEN_Y0) & (hit[:, 1] < OPEN_Y1) & (hit[:, 2] < OPEN_Z)
    soff = side_hit & (hit[:, 2] > SOFFIT_Z)
    lab[:] = "floor"
    lab[which == 2] = np.where(d[which == 2, 2] > 0, "ceiling_soffit", "floor")
    lab[which == 1] = np.where(d[which == 1, 1] > 0, "rear_wall", "front_wall")
    lab[is_near] = "near_side_wall"; lab[side_hit & ~is_near] = "far_side_wall"
    lab[soff] = "ceiling_soffit"
    lab[in_open & is_near] = "near_opening"; lab[in_open & ~is_near] = "far_opening"
    a = d @ src.aim; rr = d @ src.right; uu = d @ src.up
    g = np.degrees(np.arccos(np.clip(a, -1, 1)))
    den = rr ** 2 + uu ** 2
    c2 = np.where(den > 1e-12, rr ** 2 / np.maximum(den, 1e-12), 1.0)
    keys = ["floor", "ceiling_soffit", "rear_wall", "front_wall", "near_side_wall", "far_side_wall",
            "near_opening", "far_opening"]
    tot = {k: 0.0 for k in keys}
    di = 0.0
    for w, b in zip(_W, BANDS):
        e = 10 ** (horn.gain_db(b, g, c2) / 10)
        s = e.sum()
        di += w * 10 * math.log10(len(d) / s)
        for k in keys:
            tot[k] += w * e[lab == k].sum() / s
    tot["DI_dB"] = di
    return tot


def opening_level(srcs, horn):
    """Mean direct energy (both tops, broadband) over the two side-opening apertures."""
    ys = np.linspace(OPEN_Y0 + 0.05, OPEN_Y1 - 0.05, 10); zs = np.linspace(0.1, OPEN_Z - 0.1, 10)
    Y, Z = np.meshgrid(ys, zs)
    P = np.vstack([np.column_stack([np.full(Y.size, x), Y.ravel(), Z.ravel()]) for x in (0.0, LX)])
    E = np.zeros(len(P))
    for s in srcs:
        f, _ = source_field(s, horn, P, "none")
        E += broadband([f[b][0] for b in BANDS])
    return E.mean()
