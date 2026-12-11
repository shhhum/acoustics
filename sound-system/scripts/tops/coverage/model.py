"""Coverage / sound-field model for the tops (everything above the subs) in the sound room.

Image-source model (direct + floor + ceiling + 2nd-order floor/ceiling, each combined with
none/one of the 4 first-order wall images = 25 paths per source), parametric directivity,
octave bands 125 Hz - 8 kHz, incoherent (energy) and coherent (complex) sums.

All numbers produced here are COMPUTED by this model (not measured, not datasheet).
Author: acoustic-physics subagent, 2026-12-08.
"""
import numpy as np

C = 343.0
W, D, H = 6.2, 5.8, 2.84
BANDS = np.array([125, 250, 500, 1000, 2000, 4000, 8000.0])
AW = np.array([-16.1, -8.6, -3.2, 0.0, 1.2, 1.0, -1.1])           # A-weighting at octave centres (IEC 61672)
WBB = 10 ** (AW / 10); WBB = WBB / WBB.sum()                       # pink programme, A-weighted, normalised
R_WALL = np.array([0.21, 0.11, 0.11, 0.13, 0.16, 0.16, 0.16])      # energy reflectance (project wall model)
R_FLOOR = 0.90                                                      # energy (hard slab; assumption)
R_CEIL = 0.50                                                       # energy (grating screens slab; parameter)
AIR = np.array([0.0004, 0.001, 0.002, 0.005, 0.01, 0.03, 0.10])    # dB/m, ~20 C 50 % RH (from memory, ISO 9613-1 order)
INSET = 0.55                                                        # acoustic centre inset from each wall (m)
SRC_XY = {'FL': (INSET, INSET), 'FR': (W - INSET, INSET), 'RL': (INSET, D - INSET), 'RR': (W - INSET, D - INSET)}
CENTRE = (W / 2, D / 2)

# ---------------- directivity ----------------
WM, HM = 0.60, 0.40       # assumed horn mouth width/height that fits a 0.65 m wide x 0.78 m top
PATTERNS = {'60x40': ('horn', 60, 40), '90x40': ('horn', 90, 40), '90x60': ('horn', 90, 60),
            '100x100': ('horn', 100, 100), 'DR': ('dr', 0.10, None)}
FLOOR_DB = -20.0


def beamwidths(pat, f):
    kind, a, b = PATTERNS[pat]
    if kind == 'horn':
        # Keele: pattern control down to f where mouth = 25300/(theta f) [m, deg, Hz]
        bh = min(300.0, max(a, 25300.0 / (WM * f)))
        bv = min(300.0, max(b, 25300.0 / (HM * f)))
        return bh, bv
    ka = 2 * np.pi * f / C * a
    if ka > 2.215:   # piston -6 dB point: 2J1(x)/x = 0.5 at x = 2.215
        bw = 2 * np.degrees(np.arcsin(2.215 / ka))
    else:
        bw = 180 + 120 * (1 - ka / 2.215)
    return min(300.0, bw), min(300.0, bw)


def att_db(pat, f, az, el):
    bh, bv = beamwidths(pat, f)
    return np.maximum(FLOOR_DB, -6.0 * ((az / (bh / 2)) ** 2 + (el / (bv / 2)) ** 2))


def directivity_index(pat, f):
    th = np.linspace(0, np.pi, 361); ph = np.linspace(-np.pi, np.pi, 721)
    T, P = np.meshgrid(th, ph, indexing='ij')
    x = np.cos(T); y = np.sin(T) * np.cos(P); z = np.sin(T) * np.sin(P)   # axis = +x
    az = np.degrees(np.arctan2(y, x)); el = np.degrees(np.arctan2(z, np.hypot(x, y)))
    g = 10 ** (att_db(pat, f, az, el) / 10)
    dO = np.sin(T) * (th[1] - th[0]) * (ph[1] - ph[0])
    return 10 * np.log10(4 * np.pi / np.sum(g * dO))


# ---------------- geometry / images ----------------
LAT = [None, ('x', 0.0), ('x', W), ('y', 0.0), ('y', D)]
VERT = [(0, 0, None), (1, 0, 'f'), (0, 1, 'c'), (1, 1, 'fc'), (1, 1, 'cf')]


def mirror(rec, lat, vert):
    r = rec.copy()
    if lat is not None:
        ax, p = lat; i = 0 if ax == 'x' else 1
        r[:, i] = 2 * p - r[:, i]
    v = vert[2]
    if v == 'f': r[:, 2] = -r[:, 2]
    elif v == 'c': r[:, 2] = 2 * H - r[:, 2]
    elif v == 'fc': r[:, 2] = 2 * H + r[:, 2]
    elif v == 'cf': r[:, 2] = r[:, 2] - 2 * H
    return r


class Source:
    def __init__(self, name, hs, pat, tilt=0.0, gain_db=0.0, delay_ms=0.0, polarity=1.0, aim=CENTRE):
        self.name = name; x, y = SRC_XY[name]; self.pos = np.array([x, y, hs])
        self.pat = pat; self.tilt = tilt; self.g = gain_db; self.tau = delay_ms / 1000; self.pol = polarity
        self.az0 = np.arctan2(aim[1] - y, aim[0] - x)


def path_set(src, rec, direct_only=False):
    """yield (r, az_deg, el_deg, refl_energy_per_band[7]) for each image path"""
    out = []
    ca, sa = np.cos(-src.az0), np.sin(-src.az0)
    ct, st = np.cos(np.radians(-src.tilt)), np.sin(np.radians(-src.tilt))
    for li, lat in enumerate(LAT):
        for vert in VERT:
            if direct_only and (lat is not None or vert[2] is not None):
                continue
            m = mirror(rec, lat, vert)
            v = m - src.pos
            r = np.maximum(np.linalg.norm(v, axis=1), 0.35)
            # rotate into source frame: yaw by -az0, then pitch by -tilt (tilt<0 = aimed down)
            x1 = ca * v[:, 0] - sa * v[:, 1]; y1 = sa * v[:, 0] + ca * v[:, 1]; z1 = v[:, 2]
            x2 = ct * x1 - st * z1; z2 = st * x1 + ct * z1
            az = np.degrees(np.arctan2(y1, x2)); el = np.degrees(np.arctan2(z2, np.hypot(x2, y1)))
            re = (R_WALL if lat is not None else np.ones(7)) * (R_FLOOR ** vert[0]) * (R_CEIL ** vert[1])
            out.append((r, az, el, re))
    return out


def band_energy(sources, rec, direct_only=False):
    """incoherent energy per band, shape (7, N), re 0 dB = on-axis 1 m free field of one top"""
    E = np.zeros((7, len(rec)))
    for s in sources:
        for r, az, el, re in path_set(s, rec, direct_only):
            for b, f in enumerate(BANDS):
                E[b] += 10 ** ((att_db(s.pat, f, az, el) + s.g - AIR[b] * r) / 10) / r ** 2 * re[b]
    return E


def coherent_p(sources, rec, f, direct_only=False, b=None):
    if b is None:
        b = int(np.argmin(np.abs(np.log(BANDS / f))))
    p = np.zeros(len(rec), complex)
    for s in sources:
        for r, az, el, re in path_set(s, rec, direct_only):
            a = 10 ** ((att_db(s.pat, f, az, el) + s.g - AIR[b] * r) / 20) / r * np.sqrt(re[b])
            p += s.pol * a * np.exp(-2j * np.pi * f * (r / C + s.tau))
    return p


def band_coherent_energy(sources, rec, b, npts=16):
    fc = BANDS[b]; fs = fc * 2 ** np.linspace(-0.5, 0.5, npts)
    return np.mean([np.abs(coherent_p(sources, rec, f, b=b)) ** 2 for f in fs], axis=0)


def bbA(E):
    return 10 * np.log10(np.tensordot(WBB, E, axes=1))


def db(E):
    return 10 * np.log10(E)


# ---------------- receivers ----------------
GX = 0.1 + 0.2 * np.arange(31); GY = 0.1 + 0.2 * np.arange(29)
XX, YY = np.meshgrid(GX, GY)          # rows = y ascending, cols = x ascending


def grid(z):
    return np.column_stack([XX.ravel(), YY.ravel(), np.full(XX.size, z)])


LA = ((XX >= 0.5 - 1e-9) & (XX <= 5.7 + 1e-9) & (YY >= 1.5 - 1e-9) & (YY <= 5.0 + 1e-9)).ravel()
EARS = [0.3, 0.9, 1.6]


def layout(kind, hs, pat, tilt=0.0, rear_gain=0.0, rear_delay=0.0):
    s = [Source('FL', hs, pat, tilt), Source('FR', hs, pat, tilt)]
    if kind == '4pt':
        s += [Source('RL', hs, pat, tilt, rear_gain, rear_delay), Source('RR', hs, pat, tilt, rear_gain, rear_delay)]
    return s


def stats(L, mask=LA):
    v = L[mask]
    return dict(mean_energy_db=float(10 * np.log10(np.mean(10 ** (v / 10)))), std=float(np.std(v)),
                range=float(v.max() - v.min()), p5=float(np.percentile(v, 5)), p95=float(np.percentile(v, 95)),
                min=float(v.min()), max=float(v.max()))
