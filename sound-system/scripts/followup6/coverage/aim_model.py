"""Vertical-plane (side-section) aiming model for one top: B&C DCX464 on ME464, hard floor.
Everything printed here is COMPUTED [S] from: digitised datasheet directivity [D->digitised], geometry given by the
owner, and assumed reflectances [E]. Nothing is measured.  2026-12-09.

Section plane = the vertical plane through the horn axis (stack toed in 45 deg, so the plane runs along the
room diagonal from a front corner). x = horizontal distance from the horn mouth centre, z = height.
Paths (energy sum per band): direct, floor bounce, soffit-underside bounce (only where the mirror point lies
under the soffit), slab-ceiling bounce (through the open grating twice).
tilt < 0 = horn axis aimed down.
"""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
C = 343.0
DIG = json.load(open(os.path.join(HERE, 'me464_directivity_digitised.json')))['contours_deg_off_axis']
FREQS = [400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000, 19000]
BANDS = {500: [400, 500, 630], 1000: [800, 1000, 1250], 2000: [1600, 2000, 2500], 4000: [3150, 4000, 5000],
         8000: [6300, 8000, 10000], 16000: [12500, 16000, 19000]}
BL = list(BANDS)
AW = np.array([-3.2, 0.0, 1.2, 1.0, -1.1, -6.6])                  # A-weighting, octave centres 500..16k
WBB = 10 ** (AW / 10); WBB /= WBB.sum()                           # pink programme, A-weighted (as tops/coverage/model.py)
AIR = dict(zip(BL, [0.002, 0.005, 0.01, 0.03, 0.10, 0.30]))       # dB/m [E]
R_FLOOR, R_CEIL, R_SOFFIT = 0.90, 0.50, 0.80                      # energy reflectances [E]; first two as model.py
H_SOFFIT, H_SLAB = 2.13, 2.84
SRC_INSET = 0.55                                                  # horn acoustic centre from each wall (as model.py)
X_SOFFIT = (1.0 - SRC_INSET) * 2 ** 0.5                           # soffit lip, measured along the 45 deg axis = 0.64 m
EARS = {'lying': 0.3, 'seated': 0.9, 'standing': 1.6}             # same as tops/coverage/model.py EARS
DIST = np.round(np.arange(1.0, 6.5001, 0.25), 2)
TILTS = [0, -5, -10, -15, -20, -25]


def _curve(plane, f):
    """(angles, dB) support points for one frequency from the digitised contours; monotone."""
    t = DIG[plane][str(f)]; a, l = [0.0], [0.0]
    for L in (-12, -18, -24, -30, -36):
        v = t[str(L)]['mean']
        if v >= 179 or v <= a[-1]: break
        a.append(v); l.append(float(L))
    return np.array(a), np.array(l)


def att(f, theta, plane='vertical', shape='gauss'):
    """attenuation in dB at |theta| deg off axis. Inside the -12 dB contour the datasheet map gives no detail, so:
    shape 'gauss': -12*(theta/a12)^2  (smooth lobe)
    shape 'flat' : flat-topped lobe, -6 dB at 0.56*a12 then straight to -12 (gives ~55 deg at -6 dB where a12=49)"""
    th = np.abs(np.asarray(theta, float)); a, l = _curve(plane, f)
    if len(a) == 1: return np.zeros_like(th)                       # no control at this frequency (omni)
    out = np.interp(th, a, l)                                      # beyond last contour: hold last level
    a12 = a[1]; m = th < a12
    if shape == 'gauss':
        out = np.where(m, -12 * (th / a12) ** 2, out)
    else:
        a6 = 0.56 * a12
        out = np.where(th < a6, -6 * (th / a6) ** 2, np.where(m, -6 - 6 * (th - a6) / (a12 - a6), out))
    return out


def keele_att(f, theta, nominal=55.0, mouth=0.505):
    bv = min(300.0, max(nominal, 25300.0 / (mouth * f)))
    return np.maximum(-20.0, -6.0 * (np.asarray(theta, float) / (bv / 2)) ** 2)


def band_gain(band, theta, shape='gauss', mode='digitised', mouth=0.505, nominal=55.0):
    """energy gain (linear) at theta for an octave band"""
    if mode == 'keele':
        return 10 ** (keele_att(band, theta, nominal, mouth) / 10)
    return np.mean([10 ** (att(f, theta, 'vertical', shape) / 10) for f in BANDS[band]], axis=0)


def paths(hs, tilt, x, z, x_soffit=X_SOFFIT):
    """list of (name, r, off_axis_deg, energy_refl, valid_mask)"""
    x = np.asarray(x, float); z = np.asarray(z, float); out = []
    def one(name, zimg, refl, valid):
        r = np.maximum(np.hypot(x, zimg - hs), 0.35); el = np.degrees(np.arctan2(zimg - hs, x))
        out.append((name, r, el - tilt, refl, valid))
    one('direct', z, 1.0, np.ones_like(x, bool))
    one('floor', -z, R_FLOOR, np.ones_like(x, bool))
    zs = 2 * H_SOFFIT - z; xr = x * (H_SOFFIT - hs) / np.maximum((H_SOFFIT - hs) + (H_SOFFIT - z), 1e-6)
    one('soffit', zs, R_SOFFIT, (xr <= x_soffit) & (z < H_SOFFIT))
    zc = 2 * H_SLAB - z; xc = x * (H_SLAB - hs) / ((H_SLAB - hs) + (H_SLAB - z))
    one('ceiling', zc, R_CEIL, xc > x_soffit)                      # slab bounce only if it clears the soffit
    return out


def field(hs, tilt, x, z, **kw):
    """dict path -> array [band, n] of energy re on-axis 1 m"""
    dk = {k: kw[k] for k in ('shape', 'mode', 'mouth', 'nominal') if k in kw}
    E = {}
    for name, r, th, refl, valid in paths(hs, tilt, x, z, kw.get('x_soffit', X_SOFFIT)):
        E[name] = np.array([band_gain(b, th, **dk) * 10 ** (-AIR[b] * r / 10) / r ** 2 * refl * valid for b in BL])
    return E


def bb(Eb):
    return 10 * np.log10(np.tensordot(WBB, Eb, axes=1))


def tot(E, which=('direct', 'floor', 'soffit', 'ceiling')):
    return sum(E[k] for k in which)


def metrics(hs, tilt, ears=EARS, dist=DIST, zone=(1.5, 6.0), **kw):
    m = {'tilt': tilt, 'hs': hs, 'post': {}}
    zmask = (dist >= zone[0]) & (dist <= zone[1]); allL = []
    for p, h in ears.items():
        E = field(hs, tilt, dist, np.full(len(dist), h), **kw)
        T = tot(E); L = bb(T); Ld = bb(E['direct']); allL.append(L)
        d = 10 * np.log10(E['direct']); t = 10 * np.log10(T)
        treb_d = (d[4] + d[5]) / 2 - (d[1] + d[2]) / 2; treb_t = (t[4] + t[5]) / 2 - (t[1] + t[2]) / 2
        up = bb(E['soffit'] + E['ceiling'] + 1e-12)
        m['post'][p] = dict(L=L, Ld=Ld, bands_direct=d, bands_total=t, treble_direct=treb_d, treble_total=treb_t,
                            mean=float(10 * np.log10(np.mean(10 ** (L[zmask] / 10)))), ftb=float(L[zmask].max() - L[zmask].min()),
                            near_far=float(L[dist == zone[0]][0] - L[dist == zone[1]][0]),
                            treb_mean=float(treb_d[zmask].mean()), treb_min=float(treb_d[zmask].min()), treb_max=float(treb_d[zmask].max()),
                            d_over_up=float(np.mean((Ld - up)[zmask])), d_over_floor=float(np.mean((Ld - bb(E['floor']))[zmask])))
    A = np.array(allL)
    m['spread_all'] = float(A.max() - A.min()); m['std_all'] = float(A.std())
    Z = A[:, zmask]
    m['spread_zone'] = float(Z.max() - Z.min()); m['std_zone'] = float(Z.std())
    pd = Z.max(0) - Z.min(0)
    m['posture_diff_max'] = float(pd.max()); m['posture_diff_mean'] = float(pd.mean())
    means = {p: m['post'][p]['mean'] for p in ears}
    m['worst_posture'] = min(means, key=means.get); m['mean_zone'] = float(10 * np.log10(np.mean(10 ** (Z / 10))))
    tb = np.array([m['post'][p]['treble_direct'][zmask] for p in ears])
    m['treble_spread_zone'] = float(tb.max() - tb.min()); m['treble_worst'] = float(tb.min())
    return m


def up_fraction(tilt, band, shape='gauss'):
    """3-D share of radiated power going above horizontal, and above +33 deg (the soffit lip as seen from a horn at
    1.71 m). Directivity = vertical(el') + horizontal(az') in dB in the horn's own frame (product approximation)."""
    th = np.radians(np.arange(-89.5, 90, 1.0)); ph = np.radians(np.arange(-179.5, 180, 1.0))
    EL, AZ = np.meshgrid(th, ph, indexing='ij')                    # world elevation / azimuth (axis azimuth = 0)
    v = np.stack([np.cos(EL) * np.cos(AZ), np.cos(EL) * np.sin(AZ), np.sin(EL)])
    t = np.radians(tilt); x2 = np.cos(t) * v[0] + np.sin(t) * v[2]; z2 = -np.sin(t) * v[0] + np.cos(t) * v[2]
    elp = np.degrees(np.arcsin(np.clip(z2, -1, 1))); azp = np.degrees(np.arctan2(v[1], x2))
    g = np.mean([10 ** ((att(f, elp, 'vertical', shape) + att(f, azp, 'horizontal', shape)) / 10) for f in BANDS[band]], axis=0)
    w = np.cos(EL); P = (g * w).sum()
    return float((g * w)[EL > 0].sum() / P), float((g * w)[EL > np.radians(33)].sum() / P)


if __name__ == '__main__':
    pass
