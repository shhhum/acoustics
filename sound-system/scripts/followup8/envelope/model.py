"""Vented-box model for the five-sided corner sub port study (follow-up 8, 'envelope' engineer, 2026-12-11).

MODELLED, nothing measured.  Own tooling, written to reproduce the study's recorded 00 Simulator run
(scripts/followup/corner-plinth-vented/run3_final.json, copied to results/control_recorded_run3_final_COPY.json).

Driver: B&C 21SW152-4, parameters exactly as embedded in that recorded run (datasheet values).
Air: rho 1.2 kg/m3, c 343 m/s (the simulator's values, back-solved from its 'cab' and 'map' outputs).

Box = compliance Cab + leak resistance Ral (QL) + any number of ports in parallel.
Each port is either
  'lumped'      : one acoustic mass rho*(L+d_in+d_out)/A   (what the recorded design used), or
  'distributed' : a lossless transmission line of physical length L with the end-correction masses at
                  its two ends (so the air in the port also has springiness and the port has pipe resonances).
Optional viscous wall loss (boundary-layer formula) and optional level-dependent 'exit loss'
(pressure drop K*rho/2*v|v|, first-harmonic equivalent resistance K*rho*4/(3*pi)*v_peak/A), iterated.
All amplitudes are PEAK values for a sine of the given rms voltage (as the simulator reports them).
"""
import numpy as np
RHO, C = 1.2, 343.0
MU = 1.81e-5
DRV = dict(Re=3.3, Le=0.0015, Bl=32.5, Mms=0.46, Cms=5.10435868518804e-05, Rms=13.56157978762061,
           Sd=0.168, Xmax=0.015, Pe=2000.0, Znom=4.0)
RS = 0.1            # series (cable) resistance the simulator adds
V_RATED = 90.0      # Vrms; 2025 W into the 4 ohm nominal ("about 2 kW per driver")
QL_FIT = None       # set by 01_control.py fit; default below
QL_DEFAULT = 7.0


def bw4_hp(f, fc):
    if not fc:
        return np.ones_like(f, dtype=complex)
    s = 1j * f / fc
    return s**4 / ((s**2 + 0.7653668647 * s + 1) * (s**2 + 1.8477590650 * s + 1))


def req(A):
    return np.sqrt(A / np.pi)


def port(A, L, d_in=None, d_out=None, kind='lumped', K=0.0, perim=None, n=1, name=''):
    """One port (or n identical ports, each of area A).  d_in/d_out are end-correction LENGTHS in metres.
    Default = study/simulator convention: 0.85*r inside + 0.6*r outside, r = sqrt(A/pi) of ONE port."""
    r = req(A)
    return dict(A=A, L=L, d_in=0.85 * r if d_in is None else d_in, d_out=0.6 * r if d_out is None else d_out,
                kind=kind, K=K, perim=perim, n=n, name=name)


def leff(p):
    return p['L'] + p['d_in'] + p['d_out']


def fb_lumped(Vb, ports):
    """Helmholtz tuning with parallel lumped port masses: 1/M = sum n*A/(rho*Leff)."""
    s = sum(p['n'] * p['A'] / leff(p) for p in ports)
    return C / (2 * np.pi) * np.sqrt(s / Vb)


def length_for_fb(Vb, A, fb, k_total=1.45, n=1):
    """Physical length of each of n identical lumped ports (area A each) for tuning fb."""
    Leff = n * A * C**2 / ((2 * np.pi * fb)**2 * Vb)
    return Leff - k_total * req(A)


def _port_two_port(p, w, vhat):
    """Return (Zin, T) for one port: Zin = p_box/U_in ; T = U_mouth/U_in.  vhat = peak air speed (for loss)."""
    A, L = p['A'], p['L']
    Rnl = p['K'] * RHO * 4 / (3 * np.pi) * vhat / A if p['K'] else 0.0
    if p['perim']:
        # boundary-layer wall loss per unit length (wide-duct approximation); also adds a little mass
        dv = np.sqrt(2 * MU / (RHO * w))
        zl = (1 + 1j) * w * RHO / A * (p['perim'] * dv / (2 * A))   # extra series impedance per metre
    else:
        zl = 0.0
    if p['kind'] == 'lumped':
        Z = 1j * w * RHO * leff(p) / A + zl * L + Rnl
        return Z, np.ones_like(w, dtype=complex)
    # distributed: series (inner end mass + half the exit loss) -> line -> (outer end mass + rad. resistance)
    Zs = 1j * w * RHO * p['d_in'] / A + Rnl / 2
    Zl = 1j * w * RHO * p['d_out'] / A + Rnl / 2 + RHO * w**2 / (2 * np.pi * C)   # half-space radiation R
    zser = 1j * w * RHO / A + zl
    ysh = 1j * w * A / (RHO * C**2)
    g = np.sqrt(zser * ysh); Z0 = np.sqrt(zser / ysh)
    ch, sh = np.cosh(g * L), np.sinh(g * L)
    Zt = Z0 * (Zl * ch + Z0 * sh) / (Z0 * ch + Zl * sh)
    T = 1 / (ch + Zl / Z0 * sh)
    return Zs + Zt, T


def solve(f, Vb, ports, V=V_RATED, hpf=27.0, QL=None, fb_for_QL=None, drv=DRV, Rs=RS, pr=None, iters=60):
    """Returns dict of arrays (peak values).  ports=[] and pr=None -> sealed box.
    pr = dict(Sd, Mmp, Cmp, Rmp, n) passive radiator(s)."""
    f = np.asarray(f, float); w = 2 * np.pi * f
    QL = QL if QL is not None else (QL_FIT or QL_DEFAULT)
    Ze = drv['Re'] + Rs + 1j * w * drv['Le']
    Sd = drv['Sd']
    Vin = V * np.sqrt(2) * bw4_hp(f, hpf)
    pg = drv['Bl'] * Vin / (Ze * Sd)
    Zd = drv['Bl']**2 / (Ze * Sd**2) + (drv['Rms'] + 1j * w * drv['Mms'] + 1 / (1j * w * drv['Cms'])) / Sd**2
    Cab = Vb / (RHO * C**2)
    if fb_for_QL is None:
        fb_for_QL = fb_lumped(Vb, ports) if ports else 34.0
    Ral = QL / (2 * np.pi * fb_for_QL * Cab)          # leak: QL = Ral*wb*Cab
    vhat = [np.zeros_like(f) for _ in ports]
    for it in range(iters if any(p['K'] for p in ports) else 1):
        Yb = 1j * w * Cab + 1 / Ral
        tp = [_port_two_port(p, w, vhat[i]) for i, p in enumerate(ports)]
        for (Zin, T), p in zip(tp, ports):
            Yb = Yb + p['n'] / Zin
        if pr:
            Zpr = (pr['Rmp'] + 1j * w * pr['Mmp'] + 1 / (1j * w * pr['Cmp'])) / pr['Sd']**2 / pr['n']
            Yb = Yb + 1 / Zpr
        Zb = 1 / Yb
        Ud = pg / (Zd + Zb)               # cone volume velocity (into box = out of front)
        pb = Ud * Zb
        new = [np.abs(pb / Zin) / p['A'] for (Zin, T), p in zip(tp, ports)]   # speed at inner end, per port
        if not any(p['K'] for p in ports):
            vhat = new; break
        vhat = [0.5 * a + 0.5 * b for a, b in zip(vhat, new)]
    Uin = [pb / Zin for (Zin, T) in tp]                    # per single port
    Umouth = [u * T for u, (Zin, T) in zip(Uin, tp)]
    Uports = sum(p['n'] * u for p, u in zip(ports, Umouth)) if ports else 0.0
    Upr = pb / Zpr if pr else 0.0
    Utot = Ud - Uports - Upr                               # radiated (leak flow treated as lost)
    spl = 20 * np.log10(np.maximum(RHO * w * np.abs(Utot) / (2 * np.pi) / np.sqrt(2), 1e-12) / 2e-5)
    out = dict(f=f, spl=spl, x=np.abs(Ud) / (w * Sd), pb=np.abs(pb), Ud=Ud, Utot=Utot,
               v_in=[np.abs(u) / p['A'] for u, p in zip(Uin, ports)],
               v_mouth=[np.abs(u) / p['A'] for u, p in zip(Umouth, ports)],
               Uport=Umouth, Zbox=np.abs(Zb),
               Zel=np.abs(Ze + (drv['Bl']**2 / Sd**2) / ((drv['Rms'] + 1j * w * drv['Mms'] + 1 / (1j * w * drv['Cms'])) / Sd**2 + Zb)))
    if pr:
        out['x_pr'] = np.abs(Upr) / (w * pr['Sd'] * pr['n'])
    return out


def fb_actual(Vb, ports, **kw):
    """Tuning as it would be MEASURED: frequency of the cone-excursion (and impedance) minimum between the
    two impedance peaks, found with a fine sweep, linear (K ignored)."""
    f = np.linspace(20, 60, 8001)
    lin = [dict(p, K=0.0) for p in ports]
    r = solve(f, Vb, lin, hpf=None, **kw)
    return f[np.argmax(r['Zbox'])]
