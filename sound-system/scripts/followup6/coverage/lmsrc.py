"""Source models for the low-mid section of one top (report 40, 2026-12-10). Everything here is COMPUTED [C] from
stated assumptions; nothing is measured.

Frame: axis of the box = straight ahead. A direction is given by its direction cosines
  ux = sideways (horizontal, along the 0.70 m width), uz = up, uy = forward.  ux = cos(el) sin(az), uz = sin(el).

Models (all are Rayleigh / Fraunhofer far-field patterns of a source distribution in the baffle plane):
  'pistons'  two rigid circular pistons (radius from Sd 531 cm2 [DS 12NW100]) side by side          -> as built
  'points'   two point sources at the same centres (no piston factor)                               -> lower bound on directivity
  'rect'     n rectangular mouths (w x h) side by side, each with uniform amplitude and a wavefront of radius
             Rh / Rv in the mouth (None = flat wavefront = most directive the mouth can be)
Phase assumption for a short straight-sided horn of depth L from a throat t to a mouth m (per plane): the wavefront in
the mouth is a circular arc centred on the point where the two walls would meet, R = L * m / (m - t) (conical horn).
Rear hemisphere: 'sym' = pattern mirrored front/back (box much smaller than the wavelength: no shadow);
                 'obl' = times (1 + uy)/2 (Kirchhoff obliquity: cardioid-like shadow, -6 dB at 90 deg, null straight behind).
The truth for a 0.70 m wide box on a 0.70 m wide stack lies between the two; neither includes the corner walls
(those are handled by the image sources in room.py).
"""
import numpy as np
from dataclasses import dataclass

C = 343.0
A12 = float(np.sqrt(531e-4 / np.pi))          # 0.130 m effective piston radius, 12NW100 [DS Sd]
CONE = 2 * A12                                # 0.26 m effective cone diameter = "throat" of a per-driver waveguide


def jinc(x):
    """2 J1(x)/x by power series (exact to 1e-12 for |x| < 12; the largest argument used here is < 6)."""
    x = np.asarray(x, float); q = -(x / 2) ** 2; term = np.ones_like(x); s = np.ones_like(x)
    for m in range(1, 40):
        term = term * q / (m * (m + 1)); s = s + term
    return s


def line(k, w, u, R=None, n=161):
    """|normalised far-field| of a line aperture of width w with wavefront radius R (None = flat), direction cosine u"""
    u = np.asarray(u, float)
    if R is None:
        return np.abs(np.sinc(k * w * u / (2 * np.pi)))
    x = (np.arange(n) + 0.5) / n * w - w / 2
    a = np.exp(-1j * k * (np.sqrt(R * R + x * x) - R))
    out = np.empty(u.shape, complex); flat = u.ravel(); res = np.empty(flat.shape, complex)
    for i in range(0, flat.size, 20000):
        res[i:i + 20000] = np.exp(1j * k * np.outer(flat[i:i + 20000], x)) @ a
    return np.abs(res.reshape(u.shape)) / np.abs(a.sum())


@dataclass(frozen=True)
class Src:
    name: str
    kind: str = 'pistons'
    n: int = 2                       # number of elements side by side
    s: float = 0.35                  # centre spacing (m)
    w: float = 0.33; h: float = 0.40 # mouth of one element (rect)
    Rh: float = None; Rv: float = None
    a: float = A12
    rear: str = 'sym'
    floor_db: float = -40.0

    def amp(self, f, ux, uz, uy=None):
        k = 2 * np.pi * f / C; ux = np.asarray(ux, float); uz = np.asarray(uz, float)
        if self.kind == 'pistons':
            d = np.abs(jinc(k * self.a * np.sqrt(ux ** 2 + uz ** 2)))
        elif self.kind == 'points':
            d = np.ones(np.broadcast(ux, uz).shape)
        else:
            d = line(k, self.w, ux, self.Rh) * line(k, self.h, uz, self.Rv)
        if self.n == 2:
            d = d * np.abs(np.cos(k * self.s / 2 * ux))
        if self.rear == 'obl' and uy is not None:
            d = d * (1 + np.asarray(uy, float)) / 2
        return d

    def att(self, f, az, el):
        """dB re on-axis; az / el in degrees, same convention as hmodel.Horn.att (drop-in for hmodel.components)"""
        a = np.radians(az); e = np.radians(el)
        d = self.amp(f, np.cos(e) * np.sin(a), np.sin(e), np.cos(e) * np.cos(a))
        return np.maximum(self.floor_db, 20 * np.log10(np.maximum(d, 1e-9)))

    def bw(self, f, plane):
        """-6 dB full beamwidth in degrees; 180 = never reaches -6 dB in front of the baffle"""
        th = np.linspace(0, 90, 1801); s = np.sin(np.radians(th)); z = np.zeros_like(s)
        d = self.amp(f, s, z) if plane == 'H' else self.amp(f, z, s)
        i = np.nonzero(d < 10 ** (-6 / 20))[0]
        return 180.0 if len(i) == 0 else float(2 * th[i[0]])

    def off(self, f, deg, plane):
        s = np.sin(np.radians(deg)); z = np.zeros_like(s)
        d = self.amp(f, s, z) if plane == 'H' else self.amp(f, z, s)
        return 20 * np.log10(np.maximum(d, 1e-9))

    def DI(self, f):
        """directivity index re full sphere for radiation into the front half-space only (baffled): 3.0 dB = no control"""
        th = np.radians(np.arange(0.25, 90, 0.5)); ph = np.radians(np.arange(1.0, 360, 2.0)); T, P = np.meshgrid(th, ph, indexing='ij')
        d = self.amp(f, np.sin(T) * np.cos(P), np.sin(T) * np.sin(P))
        return float(10 * np.log10(4 * np.pi / np.sum(d ** 2 * np.sin(T) * np.radians(0.5) * np.radians(2.0))))


def cone_R(L, mouth, throat):
    return None if mouth <= throat else L * mouth / (mouth - throat)


def options(spacing=0.35, rear='sym'):
    """the cases of report 40. One variable at a time against 'as built'."""
    o = {}
    o['as built: two 12-inch pistons, flat baffle'] = Src('built', 'pistons', 2, spacing, rear=rear)
    o['(bound) two point sources, same centres'] = Src('points', 'points', 2, spacing, rear=rear)
    for L in (0.10, 0.20, 0.30):
        o[f'waveguide per driver 0.33x0.40, depth {L:.2f}'] = Src(f'wg{int(L*100)}', 'rect', 2, spacing, 0.33, 0.40,
                                                                  cone_R(L, 0.33, CONE), cone_R(L, 0.40, CONE), rear=rear)
    o['waveguide per driver 0.33x0.40, flat wavefront (most directive)'] = Src('wgflat', 'rect', 2, spacing, 0.33, 0.40, rear=rear)
    for L in (0.10, 0.20, 0.30):   # shared horn: throat = both cones, 0.35 + 0.26 = 0.61 m wide, 0.26 m tall
        o[f'one shared mouth 0.68x0.40, depth {L:.2f}'] = Src(f'sh{int(L*100)}', 'rect', 1, 0.0, 0.68, 0.40,
                                                             cone_R(L, 0.68, spacing + CONE), cone_R(L, 0.40, CONE), rear=rear)
    o['one shared mouth 0.68x0.40, flat wavefront (most directive)'] = Src('shflat', 'rect', 1, 0.0, 0.68, 0.40, rear=rear)
    return o
