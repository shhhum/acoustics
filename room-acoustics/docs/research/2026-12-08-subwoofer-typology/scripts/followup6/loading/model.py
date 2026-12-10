"""Lumped driver + vented box + 1-D front horn model for the low-mid section (report 39).  numpy only.

One B&C 12NW100 (8 ohm) in its share of the vented box, radiating either
  (i)  directly from a large flat baffle, or
  (ii) through a front air chamber and a short horn (plane-wave / Webster horn cut into thin slices,
       chained transfer matrices, mouth terminated by the radiation impedance of a baffled piston of equal area).
N identical drivers side by side are handled by symmetry: each driver has its own horn, and the mouth load of
each is N x the radiation impedance of the COMBINED mouth (this includes the mutual coupling of adjacent mouths).

Not modelled: directivity, diffraction at the mouth edge, cross modes of the horn or front chamber,
cone break-up, finite baffle (baffle step), port pipe resonances, thermal compression, non-linearity.
Valid roughly up to c / (2 x largest cross dimension of the horn): ~260 Hz for a 0.66 m wide shared mouth acting
as one cavity, ~500 Hz if each driver has its own 0.33 m wide horn with a divider.
"""
import numpy as np
RHO, C, P0 = 1.20, 343.0, 20e-6

# B&C 12NW100 8 ohm.  Values are those embedded in the recorded 00 Simulator run (scripts/tops/lowmid/
# run1_lowmid_curves.json, config.driver), which carry the B&C datasheet figures [DS via 00 Bits catalogue].
DRV = dict(Re=5.1, Le=1.9e-3, Bl=28.0, Mms=0.119, Cms=1.124070076952642e-4, Rms=9.038040570009743,
           Sd=0.0531, Xmax=9e-3, Pe=1000.0, Znom=8.0, Fs=42.0, Qts=0.20, Vas=0.044)
RS = 0.1          # series resistance per driver; the simulator adds 0.1 ohm by default
A_CONE = np.sqrt(DRV['Sd'] / np.pi)
PAIR_SPACING = 0.335                                # centre-to-centre spacing of the two 12-inch drivers (report 36)
M_AIR_FRONT = 8.0 / 3.0 * RHO * A_CONE ** 3       # air-load mass of one side of a baffled piston (0.0070 kg)

# ---------- special functions (no scipy) ----------
def j1(z):
    z = np.atleast_1d(np.asarray(z, float)); t = (np.arange(1500) + 0.5) * np.pi / 1500
    return np.cos(t[None, :] - z[:, None] * np.sin(t)[None, :]).mean(axis=1)
def struve1(z):
    z = np.atleast_1d(np.asarray(z, float)); t = (np.arange(3000) + 0.5) / 3000
    return (2 * z / np.pi) * (np.sqrt(1 - t ** 2)[None, :] * np.sin(z[:, None] * t[None, :])).mean(axis=1)
def z_rad_baffled(f, S):
    """Acoustic radiation impedance (Pa s/m3) of a circular piston of area S in an infinite baffle."""
    a = np.sqrt(S / np.pi); z = 2 * (2 * np.pi * np.asarray(f, float) / C) * a
    return RHO * C / S * ((1 - 2 * j1(z) / z) + 1j * 2 * struve1(z) / z)

# ---------- horn profiles ----------
def profile(kind, St, Sm, L, n=240):
    x = np.linspace(0, L, n + 1)
    if kind == 'conical':        # straight sides in both planes (Altec 828 style): sqrt(area) linear
        S = (np.sqrt(St) + (np.sqrt(Sm) - np.sqrt(St)) * x / L) ** 2
    elif kind == 'exponential':
        S = St * np.exp(np.log(Sm / St) * x / L)
    elif kind == 'parabolic':    # two parallel walls, two straight flaring walls: area linear
        S = St + (Sm - St) * x / L
    elif kind == 'pipe':         # plain recess / tunnel of the throat area, then a step to nothing (Sm ignored)
        S = np.full_like(x, St)
    elif kind == 'tractrix-like':  # fast opening near the mouth: area = St + (Sm-St)*(x/L)^3
        S = St + (Sm - St) * (x / L) ** 3
    else:
        raise ValueError(kind)
    return x, S
def horn_volume(x, S): return float(np.sum(0.5 * (S[1:] + S[:-1]) * np.diff(x)))

def horn_matrix(f, x, S):
    """Chain matrix throat -> mouth: [p_t, U_t] = T [p_m, U_m]."""
    k = 2 * np.pi * np.asarray(f, float) / C
    A = np.ones_like(k, complex); B = np.zeros_like(A); Cc = np.zeros_like(A); D = np.ones_like(A)
    for i in range(len(x) - 1):
        l = x[i + 1] - x[i]; Sa = 0.5 * (S[i] + S[i + 1]); zc = RHO * C / Sa
        c_, s_ = np.cos(k * l), np.sin(k * l)
        a, b, c2, d = c_, 1j * zc * s_, 1j * s_ / zc, c_
        A, B, Cc, D = A * a + B * c2, A * b + B * d, Cc * a + D * c2, Cc * b + D * d
    return A, B, Cc, D

# ---------- the system ----------
def solve(f, Vb=0.055, Fb=52.0, QL=None, Qp=None, horn=None, N=2, V=2.83, drv=DRV, front_mass_only=False):
    """Returns dict of arrays for N drivers in parallel, each in Vb litres-share (m3) of a box tuned to Fb.
    horn = None (direct radiator on a flat baffle) or dict(kind, L, St, Sm, Vfc[, n]) per driver.
    SPL is half space at 1 m: p = rho f |U_total| / r, on axis, far field."""
    f = np.asarray(f, float); w = 2 * np.pi * f; d = drv
    Cab = Vb / (RHO * C ** 2); Map = 1.0 / ((2 * np.pi * Fb) ** 2 * Cab)
    Zcab = 1.0 / (1j * w * Cab)
    if QL: Zcab = 1.0 / (1j * w * Cab + 1.0 / (QL / (2 * np.pi * Fb * Cab)))      # leak loss
    Zport = 1j * w * Map + ((2 * np.pi * Fb * Map / Qp) if Qp else 0.0)
    Zrear = Zcab * Zport / (Zcab + Zport)
    Sd = d['Sd']
    if horn is None:
        Zfront = z_rad_baffled(f, Sd)
        if front_mass_only: Zfront = 1j * w * M_AIR_FRONT / Sd ** 2
        Hm = np.ones_like(w, complex)              # U_out / U_cone
        zthroat = None
    else:
        x, S = profile(horn['kind'], horn['St'], horn['Sm'], horn['L'], horn.get('n', 240))
        Sm_tot = N * S[-1]
        Zm = N * z_rad_baffled(f, Sm_tot) if not horn.get('own_mouth') else z_rad_baffled(f, S[-1])
        if horn.get('zm_scale'):                   # sensitivity test only: mouth at the edge of a small box, not in a wall
            rs, xs = horn['zm_scale']; Zm = rs * np.real(Zm) + 1j * xs * np.imag(Zm)
        A, B, Cc, D = horn_matrix(f, x, S)
        zthroat = (A * Zm + B) / (Cc * Zm + D)
        Vfc = horn.get('Vfc', 0.0)
        if Vfc > 0:
            Zfc = 1.0 / (1j * w * Vfc / (RHO * C ** 2)); Zfront = Zfc * zthroat / (Zfc + zthroat); split = Zfc / (Zfc + zthroat)
        else:
            Zfront = zthroat; split = 1.0
        Hm = split / (Cc * Zm + D)                 # U_mouth / U_cone
    Mmd = d['Mms'] - M_AIR_FRONT                   # keep the rear air load, replace the front one by Zfront
    Zmech = 1j * w * Mmd + d['Rms'] + 1.0 / (1j * w * d['Cms']) + Sd ** 2 * (Zfront + Zrear)
    Ze = d['Re'] + RS + 1j * w * d['Le']
    u = d['Bl'] * V / Ze / (Zmech + d['Bl'] ** 2 / Ze)          # cone velocity, rms
    Ud = Sd * u
    Up = -Ud * Zcab / (Zcab + Zport)                            # port outflow
    Uout = Ud * Hm + Up
    Zin = Ze + d['Bl'] ** 2 / Zmech
    spl = 20 * np.log10(RHO * f * np.abs(Uout) * N / 1.0 / P0)
    # Directivity index of the radiating aperture (on-axis level minus the level averaged over the front hemisphere).
    # spl is ON AXIS assuming the aperture moves as a flat, in-phase piston; spl_pow = spl - DI is the level of the
    # same sound power spread evenly over the hemisphere (what 00 Simulator reports for horns).
    if horn is None:
        R11 = np.real(z_rad_baffled(f, Sd)); kd = w / C * PAIR_SPACING
        R12 = (RHO * C / Sd) * (w / C * A_CONE) ** 2 / 2 * np.sinc(kd / np.pi) if N == 2 else 0.0   # low-ka mutual term [approx.]
        Rtot = (R11 + R12) / N
    else:
        Rtot = np.real(Zm) / N
    DI = 10 * np.log10(2 * np.pi * RHO * f ** 2 / (C * Rtot))
    out = dict(f=f, spl=spl, DI=DI, spl_pow=spl - DI, x_pk=np.sqrt(2) * np.abs(u) / w, Zin=Zin, u=u, Uout=Uout * N, Up=Up * N,
               Pin=V ** 2 * np.real(1 / Zin), Hm=Hm, zthroat=zthroat, Fb=Fb, Vb=Vb)
    if horn is not None:
        out['Vhorn'] = horn_volume(x, S); out['x'] = x; out['S'] = S
    return out

FGRID = np.geomspace(30, 2000, 1 + int(round(96 * np.log10(2000 / 30))))
