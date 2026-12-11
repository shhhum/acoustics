"""1-D horn + compression-driver model (plane-wave / Webster, transfer matrices).  numpy only.

What it is: the horn is cut into thin slices; each slice is a short tube of the local cross-section area.
Chaining the slice matrices from the mouth (terminated by the radiation impedance of a piston of the same area
in a large baffle) back to the throat gives the acoustic impedance the driver sees.  The driver is a lumped
moving-coil model: Re, Le, Bl, moving mass, suspension, front air chamber, phase-plug channel.
What it is NOT: it knows nothing about directivity, wavefront curvature, diffraction at a slot, or higher-order
modes.  It is valid for loading / sensitivity / excursion roughly below c/(mouth width) ... in practice we use
it for 200 Hz - 2 kHz only.
"""
import numpy as np
RHO, C = 1.20, 343.0

# ---------- special functions (no scipy) ----------
def _j1(z):
    z = np.atleast_1d(np.asarray(z, float)); t = (np.arange(2000) + 0.5) * np.pi / 2000
    return np.cos(t[None, :] - z[:, None] * np.sin(t)[None, :]).mean(axis=1)
def _struve1(z):
    z = np.atleast_1d(np.asarray(z, float)); t = (np.arange(4000) + 0.5) / 4000
    return (2 * z / np.pi) * (np.sqrt(1 - t ** 2)[None, :] * np.sin(z[:, None] * t[None, :])).mean(axis=1)
def z_rad_piston(f, S):
    """Radiation impedance (acoustic, Pa s/m3) of a circular piston of area S in an infinite baffle."""
    a = np.sqrt(S / np.pi); z = 2 * (2 * np.pi * np.asarray(f, float) / C) * a
    return RHO * C / S * ((1 - 2 * _j1(z) / z) + 1j * 2 * _struve1(z) / z)

# ---------- area profiles: return x (m from throat), S (m2) ----------
def profile(kind, St, Sm, L, n=300, T=1.0, mouth_wh=None, slot=None):
    x = np.linspace(0, L, n + 1); rt, rm = np.sqrt(St / np.pi), np.sqrt(Sm / np.pi)
    if kind == 'exponential':
        S = St * np.exp(np.log(Sm / St) * x / L)
    elif kind == 'hypex':                       # Salmon family; T=1 exponential, T=0 catenoidal, T>1 towards conical
        g = lambda x0: (np.cosh(L / x0) + T * np.sinh(L / x0)) ** 2 * St - Sm
        lo, hi = L / 50, L * 50
        for _ in range(200):
            mid = np.sqrt(lo * hi)
            if g(mid) > 0: lo = mid
            else: hi = mid
        S = St * (np.cosh(x / mid) + T * np.sinh(x / mid)) ** 2
    elif kind == 'conical':
        S = np.pi * (rt + (rm - rt) * x / L) ** 2
    elif kind == 'os':                          # oblate-spheroid waveguide (Geddes): r^2 = rt^2 + (x tan(theta))^2
        S = np.pi * (rt ** 2 + (rm ** 2 - rt ** 2) * (x / L) ** 2)
    elif kind == 'tractrix':                    # true tractrix has a fixed length for a given mouth; if the box is
        nat = lambda R: R * np.log((R + np.sqrt(R * R - rt * rt)) / rt) - np.sqrt(R * R - rt * rt)   # too shallow we
        R = rm                                                                                        # shrink the mouth
        if nat(R) > L:
            lo, hi = rt * 1.001, rm
            for _ in range(200):
                R = 0.5 * (lo + hi)
                if nat(R) > L: hi = R
                else: lo = R
        Ln = nat(R); r = np.linspace(rt, R * 0.9999, 4000)
        xr = Ln - (R * np.log((R + np.sqrt(R * R - r * r)) / r) - np.sqrt(R * R - r * r))
        x = np.linspace(0, Ln, n + 1); S = np.pi * np.interp(x, xr, r) ** 2
    elif kind == 'cd_slot':                     # ME464-type: throat section to a vertical slot, then straight-sided bell
        ls, ws, hs = slot; W, H = mouth_wh
        S = np.where(x <= ls, St * np.exp(np.log(ws * hs / St) * np.minimum(x, ls) / ls),
                     (ws + (W - ws) * (x - ls) / (L - ls)) * (hs + (H - hs) * (x - ls) / (L - ls)))
    else:
        raise ValueError(kind)
    return x, S

def flare_cutoff(x, S):
    """Local 'flare cutoff' c*m/(4 pi) with m = dlnS/dx, at the throat end (first 15 % of the length)."""
    k = max(2, len(x) // 7); m = np.log(S[k] / S[0]) / (x[k] - x[0]); return C * m / (4 * np.pi)

# ---------- transfer matrices ----------
def chain(f, x, S, loss=0.0):
    """ABCD matrix (p,U) from x[0] to x[-1] for all f.  Returns A,B,Cc,Dd arrays."""
    f = np.atleast_1d(np.asarray(f, float)); k = 2 * np.pi * f / C * (1 - 1j * loss)
    A = np.ones(len(f), complex); B = np.zeros(len(f), complex); Cc = np.zeros(len(f), complex); Dd = np.ones(len(f), complex)
    for i in range(len(x) - 1):
        dx = x[i + 1] - x[i]; Sm = np.sqrt(S[i] * S[i + 1]); z0 = RHO * C / Sm
        c_, s_ = np.cos(k * dx), np.sin(k * dx)
        a, b, c2, d = c_, 1j * z0 * s_, 1j * s_ / z0, c_
        A, B, Cc, Dd = A * a + B * c2, A * b + B * d, Cc * a + Dd * c2, Cc * b + Dd * d
    return A, B, Cc, Dd

def z_rad_free(f, S):
    """Approximate radiation impedance of an UNBAFFLED mouth (horn standing free, as on a datasheet measurement) [E]:
    baffled-piston values scaled so that R -> (ka)^2/4 and X -> 0.613 ka at low ka (Levine-Schwinger limits) and
    -> the baffled values at high ka."""
    a = np.sqrt(S / np.pi); ka = 2 * np.pi * np.asarray(f, float) / C * a; w = 1 / (1 + (ka / 1.2) ** 2); z = z_rad_piston(f, S)
    return z.real * (1 - 0.5 * w) + 1j * z.imag * (1 - 0.277 * w)
RAD = {'baffled': z_rad_piston, 'free': z_rad_free}
def horn_throat(f, x, S, loss=0.0, rad='free'):
    """Throat impedance Zt (acoustic), the ratio U_mouth/U_throat and the mouth radiation impedance."""
    A, B, Cc, Dd = chain(f, x, S, loss); zr = RAD[rad](f, S[-1])
    return (A * zr + B) / (Cc * zr + Dd), 1 / (Cc * zr + Dd), zr

# ---------- driver ----------
DRIVER0 = dict(Re=5.05, Le=0.21e-3, Bl=13.5, Mms=6e-3, Cms=7e-5, Rms=4.0, Sd=90e-4, CR=9.0, Vf=6e-6, Lint=0.06,
               St=np.pi * 0.018 ** 2)
def run(f, drv, x=None, S=None, V=2.83, loss=0.0, pre=None, rad='free'):
    """Returns dict of arrays: Ze (ohm), v (diaphragm velocity m/s rms for V rms), xpk_mm, Pac (W), rt (throat
    resistance normalised to rho c / St), xt (reactance).  pre = horn_throat(f, x, S) may be passed to save time."""
    f = np.atleast_1d(np.asarray(f, float)); w = 2 * np.pi * f
    Zt, um_ut, zr = pre if pre is not None else horn_throat(f, x, S, loss, rad)
    Spp = drv['Sd'] / drv['CR']; xi = np.linspace(0, drv['Lint'], 25); Si = Spp * np.exp(np.log(drv['St'] / Spp) * xi / drv['Lint'])
    A, B, Cc, Dd = chain(f, xi, Si)
    Zpp = (A * Zt + B) / (Cc * Zt + Dd); ut_upp = 1 / (Cc * Zt + Dd)
    Zc = 1 / (1j * w * drv['Vf'] / (RHO * C ** 2)); Za = Zc * Zpp / (Zc + Zpp)
    Zm = drv['Rms'] + 1j * w * drv['Mms'] + 1 / (1j * w * drv['Cms']) + drv['Sd'] ** 2 * Za
    Ze = drv['Re'] + 1j * w * drv['Le'] + drv['Bl'] ** 2 / Zm
    I = V / Ze; v = drv['Bl'] * I / Zm; Ud = drv['Sd'] * v
    Um = Ud * Zc / (Zc + Zpp) * ut_upp * um_ut
    Pac = np.abs(Um) ** 2 * zr.real
    return dict(Ze=Ze, v=v, xpk_mm=np.abs(v) / w * np.sqrt(2) * 1e3, Pac=Pac, rt=(Zt * drv['St'] / (RHO * C)).real,
                xt=(Zt * drv['St'] / (RHO * C)).imag, Pel=(V ** 2 * (1 / Ze).real))

def keele_bw(f, nominal, mouth):
    """-6 dB beamwidth: nominal above the Keele frequency, widening as 25300/(mouth f) below (same rule and constant
    as scripts/tops/coverage/model.py); capped at 180 deg (horn mouth is in a box face = half space)."""
    return np.minimum(180.0, np.maximum(nominal, 25300.0 / (mouth * np.asarray(f, float))))
def molloy_di(bh, bv):
    return 10 * np.log10(180.0 / np.degrees(np.arcsin(np.sin(np.radians(bh / 2)) * np.sin(np.radians(bv / 2)))))
def spl_1m(Pac, di):
    return 10 * np.log10(np.maximum(Pac, 1e-30) / 1e-12) - 10.99 + di
