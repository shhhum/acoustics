"""Report 44 - coverage versus yaw angle of the whole corner stack. Library.
Uses hmodel.py (byte-identical copy of scripts/followup5/coverage/hmodel.py, report 35) for the path geometry,
horn directivity and band weights. Adds: the stack footprint geometry (source position follows the yaw angle),
a floor mask that removes the cabinet and the void behind it, generic evaluation with an explicit source
position, first-surface power shares with an explicit position, and a two-cone low-mid directivity.
Everything is COMPUTED. Nothing is measured. 2026-12-10.
Yaw convention = report 35 toe-in: 0 deg = facing straight down the room, 90 deg = facing along the front wall.
Coordinates: x across the room from the left side wall (0..6.24), y from the front wall (0..5.81), z up."""
import numpy as np
import hmodel as Hm

ROOM = Hm.ROOM
BASE_W, BASE_D, GAP = 1.41, 0.717, 0.02          # sub base footprint (brief), wall gap
HS_HORN, HS_LM = 1.70, 1.185                      # horn centre height (report 35); low-mid cone centre 0.975 + 0.42/2
TILT = -10.0
STEP = 0.2
EARS = (0.3, 0.9, 1.6)


def stack(theta, bw=BASE_W, bd=BASE_D, gap=GAP):
    """left-front stack at yaw theta (deg). Rectangle bw x bd pushed into the corner (0,0) with `gap` to both walls.
    Returns dict: centre, mouth (centre of the front face), unit vectors f (facing) and w (along the face),
    void area behind the cabinet (m2), floor taken (footprint + void), furthest reach into the room."""
    t = np.radians(theta); f = np.array([np.sin(t), np.cos(t)]); w = np.array([np.cos(t), -np.sin(t)])
    a, b = bw / 2, bd / 2
    c = np.array([gap + a * abs(np.cos(t)) + b * abs(np.sin(t)), gap + a * abs(np.sin(t)) + b * abs(np.cos(t))])
    mouth = c + b * f
    corners = np.array([c + sa * a * w + sb * b * f for sa in (-1, 1) for sb in (-1, 1)])
    void = 0.5 * bw ** 2 * abs(np.sin(t) * np.cos(t))        # right triangle between the back face and the two walls
    return dict(theta=theta, c=c, mouth=mouth, f=f, w=w, corners=corners, void=float(void),
                taken=float(bw * bd + void), reach_x=float(corners[:, 0].max()), reach_y=float(corners[:, 1].max()))


def grid():
    gx, gy, XX, YY = Hm.grid(ROOM, STEP)
    return gx, gy, XX, YY


GX, GY, XX, YY = grid()
INWALL = (XX >= 0.3) & (XX <= ROOM.W - 0.3) & (YY >= 0.3) & (YY <= ROOM.D - 0.3)
CENTRAL = (YY >= 1.5) & (YY <= ROOM.D - 0.8) & (XX >= 0.5) & (XX <= ROOM.W - 0.5)   # report 35 "central zone", fixed
CELL = STEP * STEP


def mask_study(pos, keepout=1.0):
    """report 35 floor: >= 0.3 m from walls and >= keepout from either mouth"""
    d = np.minimum(np.hypot(XX - pos[0], YY - pos[1]), np.hypot(XX - (ROOM.W - pos[0]), YY - pos[1]))
    return INWALL & (d >= keepout)


def mask_stack(theta, keepout=1.0, margin=0.3):
    """study floor minus the cabinet, a `margin` strip around/in front of it and the void behind it (both stacks)"""
    s = stack(theta); m = mask_study(s['mouth'], keepout)
    for mirror in (False, True):
        X = (ROOM.W - XX) if mirror else XX
        u = (X - s['mouth'][0]) * s['f'][0] + (YY - s['mouth'][1]) * s['f'][1]      # distance in front of the baffle plane
        v = (X - s['mouth'][0]) * s['w'][0] + (YY - s['mouth'][1]) * s['w'][1]
        m &= ~((u < margin) & (np.abs(v) < BASE_W / 2 + margin))
    return m


def mask_common(thetas, keepout=1.0):
    m = np.ones_like(INWALL)
    for th in thetas: m &= mask_stack(th, keepout)
    return m


REC = np.concatenate([np.column_stack([XX.ravel(), YY.ravel(), np.full(XX.size, z)]) for z in EARS])
SHAPE = (len(EARS),) + XX.shape


class Bands:
    def __init__(self, f, w, air, rw, names):
        self.f = np.atleast_2d(np.asarray(f, float)); self.w = np.asarray(w, float); self.air = np.asarray(air, float)
        self.rw = np.asarray(rw, float); self.names = names


HORN_BANDS = Bands(Hm.BAND_F, Hm.WBB, Hm.AIR, Hm.RW_ABS, Hm.BAND_NAMES)


def field(direc, pos_xy, hs, toe, tilt, bands):
    """component energies of the LEFT top on the grid: [comp(4), band, ear, y, x]; right top = mirror in x"""
    pos = np.array([pos_xy[0], pos_xy[1], hs])
    E = Hm.components(ROOM, direc, pos, Hm.axis_az('FL', toe), tilt, REC, band_f=bands.f, air=bands.air)
    return E.reshape(4, len(bands.w), *SHAPE)


def total(E, rw):
    w = np.ones((4, len(rw))); w[3] = rw
    return np.einsum('cb,cb...->b...', w, E)


def bbw(E, w):
    return 10 * np.log10(np.tensordot(w / np.sum(w), E, axes=1))


def evaluate(direc, pos_xy, hs, toe, tilt, bands, mask2d, rw=None):
    """figures of merit for the front pair. Levels dB re on-axis 1 m free field of one top."""
    rw = bands.rw if rw is None else rw
    FL = field(direc, pos_xy, hs, toe, tilt, bands); FR = FL[..., ::-1]
    S = FL + FR; T = total(S, rw); L = bbw(T, bands.w)
    m = np.broadcast_to(mask2d, SHAPE); v = L[m]
    o = {}
    o['sd'] = float(np.std(v)); o['mean'] = float(10 * np.log10(np.mean(10 ** (v / 10))))
    o['p10'] = float(np.percentile(v, 10)); o['p10_rel'] = o['p10'] - o['mean']
    o['p10_90'] = float(np.percentile(v, 90) - np.percentile(v, 10)); o['min_rel'] = float(v.min()) - o['mean']
    o['sd_posture'] = [float(np.std(L[i][mask2d])) for i in range(len(EARS))]
    o['mean_posture'] = [float(10 * np.log10(np.mean(10 ** (L[i][mask2d] / 10)))) for i in range(len(EARS))]
    o['p10_rel_posture'] = [float(np.percentile(L[i][mask2d], 10)) - o['mean_posture'][i] for i in range(len(EARS))]
    dl = np.abs(bbw(FL[0], bands.w) - bbw(FR[0], bands.w))
    o['shared_frac'] = float(np.mean(dl[m] <= 3.0)); o['shared_area_m2'] = float(np.sum(dl[m] <= 3.0) / len(EARS) * CELL)
    o['shared_frac_posture'] = [float(np.mean(dl[i][mask2d] <= 3.0)) for i in range(len(EARS))]
    o['floor_area_m2'] = float(mask2d.sum() * CELL)
    # direct / (wall + ceiling reflections), energy means over the floor
    e = lambda A: float(np.mean(np.tensordot(bands.w / bands.w.sum(), A, axes=1)[m]))
    wall = S[3] * rw[:, None, None, None]
    o['D_over_wallceil'] = float(10 * np.log10(e(S[0]) / (e(S[2]) + e(wall))))
    o['D_over_wall'] = float(10 * np.log10(e(S[0]) / e(wall)))
    o['sd_direct'] = float(np.std(bbw(S[0], bands.w)[m]))
    o['sd_band'] = [float(np.std(10 * np.log10(T[b])[m])) for b in range(len(bands.w))]
    return o, L


def opening(direc, pos_xy, hs, toe, tilt, bands):
    """direct + floor-bounce level (both tops, energy) averaged over the plane of the LEFT side opening, dB re on-axis 1 m.
    Same definition as hmodel.opening_level but with an explicit source position. Also returns each top's share."""
    ys = np.linspace(ROOM.open_y[0] + 0.05, ROOM.open_y[1] - 0.05, 8); zs = np.linspace(0.15, ROOM.open_z - 0.15, 8)
    Y, Z = np.meshgrid(ys, zs); rec = np.column_stack([np.full(Y.size, 0.0), Y.ravel(), Z.ravel()])
    out = []
    for c, px in (('FL', pos_xy[0]), ('FR', ROOM.W - pos_xy[0])):
        Ec = Hm.components(ROOM, direc, np.array([px, pos_xy[1], hs]), Hm.axis_az(c, toe), tilt, rec, band_f=bands.f, air=bands.air)
        out.append((Ec[0] + Ec[1]).mean(-1))
    lv = lambda E: float(bbw(E, bands.w))
    return lv(out[0] + out[1]), lv(out[0]), lv(out[1])


def first_surface(direc, pos_xy, hs, toe, tilt, bands, cov=None):
    """share of the LEFT top's radiated power by the first room surface it meets (empty room, 1 deg ray cast; same
    geometry as hmodel.power_budget 'first_surface_empty_room' but explicit position, floor not split).
    cov=(ah, av): also returns, for rays inside the nominal -6 dB beam only, the share of the beam's power that
    lands first on the near side wall / front wall."""
    x, y, z, az, el, dO = Hm._sphere()
    pos = np.array([pos_xy[0], pos_xy[1], hs]); a0 = Hm.axis_az('FL', toe); t = np.radians(tilt); room = ROOM
    xw1 = np.cos(t) * x - np.sin(t) * z; zw = np.sin(t) * x + np.cos(t) * z
    dx = np.cos(a0) * xw1 - np.sin(a0) * y; dy = np.sin(a0) * xw1 + np.cos(a0) * y; dz = zw
    big = 1e9
    def tt(num, den):
        ok = np.abs(den) > 1e-12; r = np.where(ok, num / np.where(ok, den, 1), big); return np.where(r > 0, r, big)
    tx0 = tt(0 - pos[0], dx); tx1 = tt(room.W - pos[0], dx); ty0 = tt(0 - pos[1], dy); ty1 = tt(room.D - pos[1], dy)
    tz0 = tt(0 - pos[2], dz); tzc = tt(room.H - pos[2], dz); tzs = tt(room.soffit_z - pos[2], dz)
    xs_ = pos[0] + tzs * dx
    tsof = np.where((tzs < big) & ((xs_ < room.soffit_depth) | (xs_ > room.W - room.soffit_depth)), tzs, big)
    T = np.stack([tx0, tx1, ty0, ty1, tz0, tzc, tsof]); first = np.argmin(T, 0); th = T.min(0)
    hy = pos[1] + th * dy; hz = pos[2] + th * dz
    cat = np.select([first == 0, first == 1, first == 2, first == 3, first == 4, first >= 5],
                    ['side_near', 'side_far', 'front', 'rear', 'floor', 'soffit_ceiling'], 'x').astype(object)
    side = first <= 1
    cat[side & (hz > room.soffit_z)] = 'soffit_ceiling'
    cat[side & (hy >= room.open_y[0]) & (hy <= room.open_y[1]) & (hz <= room.open_z)] = 'openings'
    names = ['floor', 'side_near', 'side_far', 'front', 'rear', 'soffit_ceiling', 'openings']
    res = {n: [] for n in names}; beam = {'side_near': [], 'front': []}
    inb = None if cov is None else ((az / (cov[0] / 2)) ** 2 + (el / (cov[1] / 2)) ** 2 <= 1.0)
    for fs in bands.f:
        g = np.mean([10 ** (direc.att(f, az, el) / 10) for f in fs], axis=0) * dO; P = g.sum()
        for n in names: res[n].append(float(g[cat == n].sum() / P))
        if inb is not None:
            Pb = g[inb].sum()
            for n in beam: beam[n].append(float(g[inb & (cat == n)].sum() / Pb))
    w = bands.w / bands.w.sum()
    out = {n: float(np.dot(w, res[n])) for n in names}
    if inb is not None:
        out['beam_side_near'] = float(np.dot(w, beam['side_near'])); out['beam_front'] = float(np.dot(w, beam['front']))
    return out


# ------------------------------------------------------------------ low-mid: two 12-inch cones side by side
def _j1(z):
    z = np.asarray(z, float); return z / 2 - z ** 3 / 16 + z ** 5 / 384 - z ** 7 / 18432      # |z| < ~2 here


class ConePair:
    """two rigid pistons (radius from Sd 531 cm2), centres 0.335 m apart horizontally (as followup5/loading/handover.py),
    times a first-order box term (1 + b cos(theta)) / (1 + b) for the finite cabinet [E]:
    b = 0.3 at 200 Hz (rear -5 dB), 0.6 at 400 Hz (rear -12 dB), log-interpolated; b_scale scales it (0 = omni box)."""
    A = np.sqrt(531e-4 / np.pi); SP = 0.335

    def __init__(self, b_scale=1.0): self.b_scale = b_scale

    def b(self, f):
        return self.b_scale * float(np.clip(0.3 + 0.3 * np.log2(f / 200.0), 0.0, 0.9))

    def amp(self, f, az, el):
        az = np.radians(az); el = np.radians(el)
        cx = np.cos(el) * np.cos(az); cy = np.cos(el) * np.sin(az); k = 2 * np.pi * f / Hm.C
        s = np.sqrt(np.maximum(0.0, 1 - cx ** 2)); zz = np.maximum(k * self.A * s, 1e-6)
        b = self.b(f)
        return np.abs(2 * _j1(zz) / zz * np.cos(k * self.SP / 2 * cy) * (1 + b * cx) / (1 + b))

    def att(self, f, az, el):
        return np.maximum(-30.0, 20 * np.log10(np.maximum(self.amp(f, az, el), 1e-9)))


def lm_bands(fc, rw):
    """one 1/3-octave band at fc (three frequencies), single weight"""
    return Bands([[fc * 2 ** (k / 6) for k in (-1, 0, 1)]], [1.0], [0.001 if fc < 300 else 0.002], [rw], [f'{fc:g} Hz'])


def coherent_level(direc, pos_xy, hs, toe, tilt, fc, rw, nf=9):
    """low-mid check: each top summed COHERENTLY with its own 24 images (amplitude reflection = sqrt of energy
    reflectance), power-averaged over a 1/3 octave; the two tops then added as energy. Returns level [ear, y, x]."""
    pos = np.array([pos_xy[0], pos_xy[1], hs])
    r, az, el, nfl, nc, wl = Hm.paths(ROOM, pos, Hm.axis_az('FL', toe), tilt, REC)
    refl = np.sqrt(ROOM.R_floor ** nfl * ROOM.R_ceil ** nc * np.where(wl, rw, 1.0))[:, None]
    E = 0
    for f in fc * 2 ** np.linspace(-1 / 6, 1 / 6, nf):
        p = (direc.amp(f, az, el) * refl / r * np.exp(-2j * np.pi * f * r / Hm.C)).sum(0)
        E = E + np.abs(p) ** 2 / nf
    E = E.reshape(SHAPE); return 10 * np.log10(E + E[..., ::-1])
