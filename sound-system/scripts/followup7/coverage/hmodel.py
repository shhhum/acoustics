"""Horn-coverage model for the two tops (report 35). Extends scripts/tops/coverage/model.py (image sources:
direct, floor, ceiling, floor+ceiling, each with none/one of the 4 walls = 25 paths per top) with
 - a parametric horn: separate horizontal / vertical -6 dB angles, pattern held above the Keele frequency
   f = K/(angle x mouth) and widening smoothly to omni below it, optional top-octave beaming, lobe-shape exponent p
 - exact room 6.24 x 5.81 x 2.84 m, mouth centre 0.76 m from each wall (report 30), horn centre 1.70 m
 - five octave bands 500-1k ... 8-16k (three 1/3-octave frequencies each), energy sums
 - toe-in and tilt as free variables, front pair or four corners.
Everything this prints is COMPUTED [C]. Nothing is measured. 2026-12-10.
"""
import numpy as np
from dataclasses import dataclass, replace

C = 343.0


@dataclass(frozen=True)
class Room:
    W: float = 6.24; D: float = 5.81; H: float = 2.84
    R_floor: float = 0.90; R_ceil: float = 0.50          # energy reflectances, as tops/coverage/model.py [E]
    inset: float = 0.76                                   # mouth centre from each wall (report 30, item 9)
    hs: float = 1.70                                      # horn centre height
    soffit_depth: float = 1.0; soffit_z: float = 2.13
    open_y: tuple = (2.91, 3.88); open_z: float = 2.16


ROOM = Room()
BAND_NAMES = ['500-1k', '1-2k', '2-4k', '4-8k', '8-16k']
BAND_FC = np.array([707.0, 1414.0, 2828.0, 5657.0, 11314.0])
BAND_F = np.array([[fc * 2 ** (k / 3) for k in (-1, 0, 1)] for fc in BAND_FC])      # three 1/3-oct points per band
AW = np.array([-1.3, 0.8, 1.25, 0.3, -3.3])               # A-weighting near band centres [M: IEC 61672 table, interpolated]
WBB = 10 ** (AW / 10); WBB = WBB / WBB.sum()              # pink programme, A-weighted
AIR = np.array([0.0036, 0.0068, 0.017, 0.055, 0.19])      # dB/m, ~20 C 50 % RH [M: ISO 9613-1 order of magnitude]
RW_ABS = np.array([0.12, 0.15, 0.16, 0.16, 0.16])         # wall energy reflectance, project wall model (as model.py R_WALL)
RW_MOD = np.full(5, 0.50)                                 # "only moderately absorptive" what-if


@dataclass(frozen=True)
class Horn:
    ah: float = 70.0; av: float = 55.0                    # nominal -6 dB full angles, deg
    mw: float = 0.575; mh: float = 0.505                  # mouth width / height, m
    p: float = 1.3                                        # lobe-shape exponent: att = -6 * rho^p (2 = Gaussian as model.py)
    K: float = 25000.0                                    # Keele constant (deg m Hz)
    n: float = 4.0                                        # smoothness of the widening below the Keele frequency
    fbeam: float = 8000.0                                 # above this the pattern narrows as (fbeam/f)^0.5 (0 = off)
    floor_db: float = -30.0
    cap: float = 400.0
    legacy: bool = False                                  # True = exactly tops/coverage/model.py (hard max, cap 300, K 25300)

    def bw(self, f):
        """(-6 dB full angle horizontal, vertical) at frequency f"""
        f = float(f)
        if self.legacy:
            return (min(300.0, max(self.ah, 25300.0 / (self.mw * f))), min(300.0, max(self.av, 25300.0 / (self.mh * f))))
        out = []
        for a, m in ((self.ah, self.mw), (self.av, self.mh)):
            fk = self.K / (a * m)
            b = a * (1 + (fk / f) ** self.n) ** (1 / self.n)
            if self.fbeam and f > self.fbeam: b *= (self.fbeam / f) ** 0.5
            out.append(min(self.cap, b))
        return tuple(out)

    def att(self, f, az, el):
        bh, bv = self.bw(f)
        rho2 = (np.asarray(az) / (bh / 2)) ** 2 + (np.asarray(el) / (bv / 2)) ** 2
        return np.maximum(self.floor_db, -6.0 * rho2 ** (self.p / 2))

    def fk(self):
        return self.K / (self.ah * self.mw), self.K / (self.av * self.mh)


_SPH = None
def _sphere():
    global _SPH
    if _SPH is None:
        th = np.radians(np.arange(0.5, 180, 1.0)); ph = np.radians(np.arange(-179.5, 180, 1.0))
        T, P = np.meshgrid(th, ph, indexing='ij')
        x = np.cos(T); y = np.sin(T) * np.cos(P); z = np.sin(T) * np.sin(P)       # horn axis = +x, y = horizontal, z = up
        az = np.degrees(np.arctan2(y, x)); el = np.degrees(np.arctan2(z, np.hypot(x, y)))
        dO = np.sin(T) * np.radians(1.0) ** 2
        _SPH = (x, y, z, az, el, dO)
    return _SPH


def DI(horn, f):
    x, y, z, az, el, dO = _sphere()
    return float(10 * np.log10(4 * np.pi / np.sum(10 ** (horn.att(f, az, el) / 10) * dO)))


def band_DI(horn):
    return np.array([10 * np.log10(np.mean([10 ** (DI(horn, f) / 10) for f in fs])) for fs in BAND_F])


# ------------------------------------------------------------------ geometry
VERT = [(0, 0, None), (1, 0, 'f'), (0, 1, 'c'), (1, 1, 'fc'), (1, 1, 'cf')]


def grid(room=ROOM, step=0.2, ears=(0.3, 0.9, 1.6)):
    nx = int(room.W // step); ny = int(room.D // step)
    gx = room.W / 2 + step * (np.arange(nx) - (nx - 1) / 2); gy = room.D / 2 + step * (np.arange(ny) - (ny - 1) / 2)
    XX, YY = np.meshgrid(gx, gy)
    return gx, gy, XX, YY


def src_pos(room, corner):
    x = room.inset if corner[1] == 'L' else room.W - room.inset
    y = room.inset if corner[0] == 'F' else room.D - room.inset
    return np.array([x, y, room.hs])


def axis_az(corner, toe):
    """world azimuth (rad, from +x toward +y) of the horn axis. toe = angle between the axis and the room's
    depth direction (0 = firing straight down the room parallel to the side walls, 45 = along the diagonal)."""
    t = np.radians(toe)
    dx = np.sin(t) * (1 if corner[1] == 'L' else -1); dy = np.cos(t) * (1 if corner[0] == 'F' else -1)
    return np.arctan2(dy, dx)


def paths(room, pos, az0, tilt, rec):
    """arrays over the 25 image paths: r, az, el [25, N]; nfloor, nceil, wall-flag [25]"""
    LAT = [None, (0, 0.0), (0, room.W), (1, 0.0), (1, room.D)]
    ca, sa = np.cos(-az0), np.sin(-az0); ct, st = np.cos(np.radians(-tilt)), np.sin(np.radians(-tilt))
    R, AZ, EL, nf, nc, wl = [], [], [], [], [], []
    for lat in LAT:
        for vert in VERT:
            m = rec.copy()
            if lat is not None: m[:, lat[0]] = 2 * lat[1] - m[:, lat[0]]
            v = vert[2]
            if v == 'f': m[:, 2] = -m[:, 2]
            elif v == 'c': m[:, 2] = 2 * room.H - m[:, 2]
            elif v == 'fc': m[:, 2] = 2 * room.H + m[:, 2]
            elif v == 'cf': m[:, 2] = m[:, 2] - 2 * room.H
            d = m - pos
            r = np.maximum(np.linalg.norm(d, axis=1), 0.35)
            x1 = ca * d[:, 0] - sa * d[:, 1]; y1 = sa * d[:, 0] + ca * d[:, 1]; z1 = d[:, 2]
            x2 = ct * x1 - st * z1; z2 = st * x1 + ct * z1
            R.append(r); AZ.append(np.degrees(np.arctan2(y1, x2))); EL.append(np.degrees(np.arctan2(z2, np.hypot(x2, y1))))
            nf.append(vert[0]); nc.append(vert[1]); wl.append(lat is not None)
    return np.array(R), np.array(AZ), np.array(EL), np.array(nf), np.array(nc), np.array(wl)


def components(room, horn, pos, az0, tilt, rec, band_f=BAND_F, air=AIR):
    """energy per component [4, nband, N] re on-axis 1 m free field (on-axis response equalised flat):
    0 direct, 1 floor bounce, 2 ceiling-involved (no wall), 3 wall-involved with wall reflectance = 1"""
    r, az, el, nf, nc, wl = paths(room, pos, az0, tilt, rec)
    geo = (room.R_floor ** nf * room.R_ceil ** nc)[:, None] / r ** 2
    comp = np.where(wl, 3, np.where(nc > 0, 2, np.where(nf > 0, 1, 0)))
    E = np.zeros((4, len(band_f), rec.shape[0]))
    for b, fs in enumerate(band_f):
        g = np.mean([10 ** (horn.att(f, az, el) / 10) for f in np.atleast_1d(fs)], axis=0) * geo * 10 ** (-air[b] * r / 10)
        for c in range(4):
            E[c, b] = g[comp == c].sum(0)
    return E


class Field:
    """front pair (and optionally rear pair) of identical horns; uses left-right and front-back mirror symmetry"""
    def __init__(self, horn, toe=45.0, tilt=-10.0, room=ROOM, step=0.2, ears=(0.3, 0.9, 1.6)):
        self.room, self.horn, self.toe, self.tilt, self.ears = room, horn, toe, tilt, ears
        self.gx, self.gy, self.XX, self.YY = grid(room, step)
        self.shape = (len(ears),) + self.XX.shape
        rec = np.concatenate([np.column_stack([self.XX.ravel(), self.YY.ravel(), np.full(self.XX.size, z)]) for z in ears])
        pos = src_pos(room, 'FL')
        E = components(room, horn, pos, axis_az('FL', toe), tilt, rec)
        self.FL = E.reshape(4, 5, *self.shape)             # [comp, band, ear, y, x]
        self.FR = self.FL[..., ::-1]
        self.RL = self.FL[..., ::-1, :]; self.RR = self.FL[..., ::-1, ::-1]
        sx, sy = pos[0], pos[1]
        self.dF = np.minimum(np.hypot(self.XX - sx, self.YY - sy), np.hypot(self.XX - (room.W - sx), self.YY - sy))
        self.dR = np.minimum(np.hypot(self.XX - sx, self.YY - (room.D - sy)), np.hypot(self.XX - (room.W - sx), self.YY - (room.D - sy)))
        self.inwall = (self.XX >= 0.3) & (self.XX <= room.W - 0.3) & (self.YY >= 0.3) & (self.YY <= room.D - 0.3)

    def mask(self, keepout=1.0, rear=False):
        m = self.inwall & (self.dF >= keepout)
        if rear: m &= self.dR >= keepout
        return m

    def total(self, src, rw=RW_ABS, comps=(0, 1, 2, 3)):
        w = np.ones((4, 5)); w[3] = rw
        sel = np.zeros(4); sel[list(comps)] = 1
        return np.einsum('cb,cb...->b...', w * sel[:, None], src)


def bb(E):
    """A-weighted broadband level from band energies [band, ...]"""
    return 10 * np.log10(np.tensordot(WBB, E, axes=1))


def metrics(F, rw=RW_ABS, rear_gain_db=None, keepout=1.0, mask_rear=None, mask2d=None):
    """all figures of merit for one case. rear_gain_db None = front pair only."""
    rear = rear_gain_db is not None
    m2 = F.mask(keepout, rear if mask_rear is None else mask_rear) if mask2d is None else mask2d
    m = np.broadcast_to(m2, F.shape)
    g = 10 ** (rear_gain_db / 10) if rear else 0.0
    S = F.FL + F.FR + g * (F.RL + F.RR)                    # [comp, band, ear, y, x]
    T = F.total(S, rw); Dr = S[0]
    L = bb(T); Ld = bb(Dr); v = L[m]
    out = {}
    out['sd'] = float(np.std(v)); out['p10_90'] = float(np.percentile(v, 90) - np.percentile(v, 10))
    out['range'] = float(v.max() - v.min())
    out['mean'] = float(10 * np.log10(np.mean(10 ** (v / 10)))); out['p10'] = float(np.percentile(v, 10)); out['min'] = float(v.min())
    out['sd_posture'] = [float(np.std(L[i][m2])) for i in range(len(F.ears))]
    out['mean_posture'] = [float(10 * np.log10(np.mean(10 ** (L[i][m2] / 10)))) for i in range(len(F.ears))]
    out['sd_direct'] = float(np.std(Ld[m]))
    # per-band evenness (total field)
    Lb = 10 * np.log10(T)
    out['sd_band'] = [float(np.std(Lb[b][m])) for b in range(5)]
    mb = (Lb[0] - Lb[2])[m]                                   # mid balance: 500-1k minus 2-4k
    out['midbal_sd'] = float(mb.std()); out['midbal_p10_90'] = float(np.percentile(mb, 90) - np.percentile(mb, 10))
    out['D_over_wallceil_band_abs'] = [float(10 * np.log10(np.mean(S[0][b][m]) / np.mean((S[2][b] + RW_ABS[b] * S[3][b])[m]))) for b in range(5)]
    out['mean_band'] = [float(10 * np.log10(np.mean(T[b][m]))) for b in range(5)]
    # posture gap near the stacks (1-2 m from the nearest stack)
    near = m2 & (F.dF <= 2.0)
    pg = (L.max(0) - L.min(0))
    out['posture_gap_near_mean'] = float(pg[near].mean()); out['posture_gap_near_max'] = float(pg[near].max())
    out['posture_gap_all_mean'] = float(pg[m2].mean())
    # treble balance 8-16k minus 1-2k
    tb = (Lb[4] - Lb[1])[m]
    out['treble_mean'] = float(tb.mean()); out['treble_sd'] = float(tb.std())
    out['treble_p10_90'] = float(np.percentile(tb, 90) - np.percentile(tb, 10)); out['treble_min'] = float(tb.min())
    # direct to reflected (energy means over the floor, broadband A-weighted)
    def e(c, rwv):
        w = np.ones((4, 5)); w[3] = rwv
        return float(np.mean(np.tensordot(WBB, S[c] * w[c][:, None, None, None], axes=1)[m]))
    for tag, rwv in (('abs', RW_ABS), ('mod', RW_MOD)):
        d, fl, ce, wa = e(0, rwv), e(1, rwv), e(2, rwv), e(3, rwv)
        out[f'D_over_wallceil_{tag}'] = float(10 * np.log10(d / (ce + wa)))
        out[f'D_over_allrefl_{tag}'] = float(10 * np.log10(d / (fl + ce + wa)))
        out[f'D_over_wall_{tag}'] = float(10 * np.log10(d / wa))
    out['D_over_ceil'] = float(10 * np.log10(e(0, RW_ABS) / e(2, RW_ABS)))
    # stereo overlap: share of floor (3 heights pooled) where the two front tops' direct levels are within 3 dB
    dl = np.abs(bb(F.FL[0]) - bb(F.FR[0]))
    out['stereo_overlap'] = float(np.mean(dl[m] <= 3.0)); out['stereo_overlap_6dB'] = float(np.mean(dl[m] <= 6.0))
    dl4 = np.abs(10 * np.log10(F.FL[0][3] / F.FR[0][3]))
    out['stereo_overlap_4_8k'] = float(np.mean(dl4[m] <= 3.0))
    out['weaker_top_p10'] = float(np.percentile(np.minimum(bb(F.FL[0]), bb(F.FR[0]))[m], 10))
    return out


def opening_level(horn, toe, tilt, room=ROOM, rw=RW_ABS):
    """direct + floor-bounce level (both front tops, energy) averaged over the plane of the left side opening,
    dB re on-axis 1 m. By symmetry the right opening is the same."""
    ys = np.linspace(room.open_y[0] + 0.05, room.open_y[1] - 0.05, 8); zs = np.linspace(0.15, room.open_z - 0.15, 8)
    Y, Z = np.meshgrid(ys, zs); rec = np.column_stack([np.full(Y.size, 0.0), Y.ravel(), Z.ravel()])
    E = 0
    for c in ('FL', 'FR'):
        Ec = components(room, horn, src_pos(room, c), axis_az(c, toe), tilt, rec)
        E = E + Ec[0] + Ec[1]
    return float(bb(E.mean(-1)))


def power_budget(horn, toe, tilt, room=ROOM, keepout=1.0):
    """where the radiated power of the front-left top lands first (ray cast, 1 deg sphere), per band and
    A-weighted broadband, as fractions. Categories: audience (ray passes ear heights 0.3-1.6 m at least `keepout`
    from the stack before any wall), floor_near, side_near (own side wall), side_far, front, rear, soffit_ceiling, openings."""
    x, y, z, az, el, dO = _sphere()
    pos = src_pos(room, 'FL'); a0 = axis_az('FL', toe); t = np.radians(tilt)
    # horn frame -> world: pitch by tilt (tilt<0 = down), then yaw to az0
    xw1 = np.cos(t) * x - np.sin(t) * z; zw = np.sin(t) * x + np.cos(t) * z
    dx = np.cos(a0) * xw1 - np.sin(a0) * y; dy = np.sin(a0) * xw1 + np.cos(a0) * y; dz = zw
    big = 1e9
    def tt(num, den): return np.where(np.abs(den) > 1e-12, num / np.where(np.abs(den) > 1e-12, den, 1), big)
    tx0 = tt(0 - pos[0], dx); tx0 = np.where(tx0 > 0, tx0, big); tx1 = tt(room.W - pos[0], dx); tx1 = np.where(tx1 > 0, tx1, big)
    ty0 = tt(0 - pos[1], dy); ty0 = np.where(ty0 > 0, ty0, big); ty1 = tt(room.D - pos[1], dy); ty1 = np.where(ty1 > 0, ty1, big)
    tz0 = tt(0 - pos[2], dz); tz0 = np.where(tz0 > 0, tz0, big); tzc = tt(room.H - pos[2], dz); tzc = np.where(tzc > 0, tzc, big)
    tzs = tt(room.soffit_z - pos[2], dz); tzs = np.where(tzs > 0, tzs, big)
    xs_ = pos[0] + tzs * dx
    hit_soffit = (tzs < big) & ((xs_ < room.soffit_depth) | (xs_ > room.W - room.soffit_depth))
    tsof = np.where(hit_soffit, tzs, big)
    T = np.stack([tx0, tx1, ty0, ty1, tz0, tzc, tsof]); first = np.argmin(T, 0); th = T.min(0)
    hy = pos[1] + th * dy; hz = pos[2] + th * dz
    cat = np.select([first == 0, first == 1, first == 2, first == 3, first == 4, first >= 5],
                    ['side_near', 'side_far', 'front', 'rear', 'floor', 'soffit_ceiling'], 'x').astype(object)
    side = (first <= 1)
    cat[side & (hz > room.soffit_z)] = 'soffit_ceiling'
    cat[side & (hy >= room.open_y[0]) & (hy <= room.open_y[1]) & (hz <= room.open_z)] = 'openings'
    cat0 = cat.copy()
    # audience test
    ch = np.hypot(dx, dy)
    t_in = tt(1.6 - pos[2], dz); t_out = tt(0.3 - pos[2], dz)
    down = dz < 0
    t_end = np.minimum(t_out, th)
    aud = down & (t_in < th) & (t_end * ch >= keepout)
    cat[(cat == 'floor') & ~aud] = 'floor_near'
    cat[aud] = 'audience'
    names = ['audience', 'floor_near', 'side_near', 'side_far', 'front', 'rear', 'soffit_ceiling', 'openings']
    first_names = ['floor', 'floor_near', 'side_near', 'side_far', 'front', 'rear', 'soffit_ceiling', 'openings']
    cat1 = cat0.copy(); cat1[(cat0 == 'floor') & (th * ch < keepout)] = 'floor_near'
    res = {n: [] for n in names}; res1 = {n: [] for n in first_names}
    for fs in BAND_F:
        g = np.mean([10 ** (horn.att(f, az, el) / 10) for f in fs], axis=0) * dO; P = g.sum()
        for n in names: res[n].append(float(g[cat == n].sum() / P))
        for n in first_names: res1[n].append(float(g[cat1 == n].sum() / P))
    pk = lambda r: {n: dict(bands=[round(v, 4) for v in r[n]], bbA=round(float(np.dot(WBB, r[n])), 4)) for n in r}
    return dict(through_listening_zone_first=pk(res), first_surface_empty_room=pk(res1))
