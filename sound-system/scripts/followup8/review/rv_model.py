"""Reviewer's own vented-box model (2026-12-11).  MODELLED, nothing measured.  Written from scratch from the
B&C 21SW152-4 datasheet (manufacturer's product page, re-fetched by the reviewer 2026-12-11):
  Re 3.3 ohm, Fs 32 Hz, Qes 0.31, Qms 7, Qts 0.3, Vas 200 L, Sd 1680 cm2, Xmax 15 mm, Mms 460 g, Bl 32.5 T m, Le 1.5 mH.
The datasheet is not self-consistent (Mms with the Vas compliance gives Fs 32.9 Hz, and Mms/Bl/Re give Qes 0.289),
so two parameter sets are carried:
  'MBL'  : Mms, Bl, Re, Cms from Vas, Rms from Qms and Fs   (what the 00 Simulator run embeds)
  'FQ'   : Fs, Qes, Qms, Vas, Re, Sd  -> Mms, Bl, Rms derived

Formulation (different from the reviewed code: direct solution of the three coupled equations per frequency):
  electrical   V = (Re + Rs + jw Le) i + Bl u
  mechanical   Bl i = (Rms + jw Mms + 1/(jw Cms)) u + Sd p
  box          p (jw Cab + 1/Rleak + sum_k 1/Zk) = Sd u
u cone velocity, p box pressure.  Each port k is given by its 2x2 chain matrix (inner end mass, duct of physical
length L as a lossless line, outer end mass, radiation resistance), or as one lumped mass.
Peak values for a sine of the stated rms voltage.
"""
import numpy as np
RHO, C = 1.2, 343.0
RHO_DS = 1.18          # air density implied by the datasheet/simulator Cms (5.104e-5 from Vas 200 L)

def driver(kind='MBL'):
    Re, Fs, Qes, Qms, Vas, Sd, Le = 3.3, 32.0, 0.31, 7.0, 0.200, 0.168, 1.5e-3
    Cms = Vas / (RHO_DS * C**2 * Sd**2)
    if kind == 'MBL':
        Mms, Bl = 0.460, 32.5
        Rms = np.sqrt(Mms / Cms) / Qms          # Qms at the resonance Mms and Cms actually give (32.85 Hz): 13.56
    else:
        Mms = 1 / ((2 * np.pi * Fs)**2 * Cms)
        Bl = np.sqrt(2 * np.pi * Fs * Mms * Re / Qes)
        Rms = 2 * np.pi * Fs * Mms / Qms
    return dict(Re=Re, Le=Le, Bl=Bl, Mms=Mms, Cms=Cms, Rms=Rms, Sd=Sd)

def bw4(f, fc):
    if not fc: return np.ones(len(f), complex)
    s = 1j * np.asarray(f) / fc
    out = 1.0
    for k in (1, 3):                         # two 2nd-order sections of a 4th-order Butterworth
        q = 1 / (2 * np.cos(k * np.pi / 8))
        out = out * s * s / (s * s + s / q + 1)
    return out

class Port:
    def __init__(s, A, L, d_in, d_out, line=True, rad=False):
        # rad=True adds the port's own radiation resistance (half space).  It is real, but the recorded simulator
        # run has none, so the control and all like-for-like figures use rad=False; rad=True lowers speeds ~3.5 %.
        s.A, s.L, s.d_in, s.d_out, s.line, s.rad = A, L, d_in, d_out, line, rad
    def leff(s): return s.L + s.d_in + s.d_out
    def zin_T(s, w):
        """box-side input impedance p/U_in and U_mouth/U_in."""
        A = s.A
        Zr = RHO * w**2 / (2 * np.pi * C) if s.rad else 0.0  # radiation resistance (half space, low frequency)
        if not s.line:
            return 1j * w * RHO * s.leff() / A + Zr, np.ones(len(w), complex)
        k = w / C; Z0 = RHO * C / A
        ZL = 1j * w * RHO * s.d_out / A + Zr                 # load at the mouth
        c_, s_ = np.cos(k * s.L), np.sin(k * s.L)
        Zline = Z0 * (ZL * c_ + 1j * Z0 * s_) / (Z0 * c_ + 1j * ZL * s_)
        T = 1 / (c_ + 1j * ZL / Z0 * s_)
        return 1j * w * RHO * s.d_in / A + Zline, T

def run(f, Vb, ports, Vrms=90.0, hpf=27.0, QL=7.0, fb_ref=34.0, Rs=0.1, drv=None):
    drv = drv or driver()
    f = np.asarray(f, float); w = 2 * np.pi * f
    Cab = Vb / (RHO * C**2)
    Rleak = QL / (2 * np.pi * fb_ref * Cab)
    zz = [p.zin_T(w) for p in ports]
    Yb = 1j * w * Cab + 1 / Rleak + sum(1 / z for z, _ in zz)
    Ze = drv['Re'] + Rs + 1j * w * drv['Le']
    Zm = drv['Rms'] + 1j * w * drv['Mms'] + 1 / (1j * w * drv['Cms'])
    Sd, Bl = drv['Sd'], drv['Bl']
    V = Vrms * np.sqrt(2) * bw4(f, hpf)
    # eliminate: p = Sd u / Yb ; i = (V - Bl u)/Ze ;  Bl (V - Bl u)/Ze = Zm u + Sd^2 u / Yb
    u = Bl * V / Ze / (Zm + Bl**2 / Ze + Sd**2 / Yb)
    p = Sd * u / Yb
    i = (V - Bl * u) / Ze
    Uin = [p / z for z, _ in zz]
    Um = [ui * T for ui, (_, T) in zip(Uin, zz)]
    Uout = Sd * u - sum(Um)
    spl = 20 * np.log10(np.maximum(RHO * w * np.abs(Uout) / (2 * np.pi) / np.sqrt(2), 1e-30) / 2e-5)   # 1 m, half space
    Zel = Ze - Rs + Bl**2 / (Zm + Sd**2 / Yb)
    return dict(f=f, x=np.abs(u) / w, p=np.abs(p), v_in=[np.abs(a) / q.A for a, q in zip(Uin, ports)],
                v_mouth=[np.abs(a) / q.A for a, q in zip(Um, ports)], spl=spl, Zel=np.abs(Zel), Zbox=np.abs(1 / Yb))

def tuning(Vb, ports, **kw):
    """Tuning as an impedance test would read it: the impedance minimum between the two humps."""
    f = np.linspace(20, 60, 16001)
    r = run(f, Vb, ports, hpf=None, **kw)
    z = r['Zel']; m = (f > 24) & (f < 50)
    return float(f[m][np.argmin(z[m])])

def fb_formula(Vb, ports):
    return C / (2 * np.pi) * np.sqrt(sum(p.A / p.leff() for p in ports) / Vb)

def pipe_resonance(L, d_in, d_out):
    """First resonance of a duct of length L whose two ends carry end-correction masses (lengths d_in, d_out),
    both ends otherwise pressure-free:  tan(kL) = -k (d_in + d_out) / (1 - k^2 d_in d_out)."""
    ks = np.linspace(1e-3, 2 * np.pi / L, 400001)
    g = np.sin(ks * L) * (1 - ks**2 * d_in * d_out) + np.cos(ks * L) * ks * (d_in + d_out)
    i = np.where(np.sign(g[1:]) != np.sign(g[:-1]))[0]
    return C * ks[i[0]] / (2 * np.pi) if len(i) else float('nan')

def rect_piston(a, b):
    """Closed-form end correction of a uniform a x b piston in a big flat wall."""
    d = np.hypot(a, b)
    I = 2 * (a * a * b * np.arcsinh(b / a) + a * b * b * np.arcsinh(a / b)) - 2 / 3 * (d**3 - a**3 - b**3)
    return I / (2 * np.pi * a * b)
