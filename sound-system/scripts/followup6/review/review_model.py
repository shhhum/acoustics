"""Report 42 - independent physics check of reports 38-41 (short front horn on the 12-inch low-mid pair).
Reviewer's own model. Deliberately different methods from the analysts' code (none of it is imported):

  radiation : the radiating face (two cones, or two mouths, or one shared mouth) is cut into ~2 cm patches in an
              infinite baffle and the Rayleigh integral is summed patch-to-patch. That one matrix gives the
              radiation load INCLUDING the neighbour's help, the far-field pattern (beamwidth), and the directivity
              index, for the real rectangular / two-circle shapes (analysts: equal-area circular piston, or analytic
              Fraunhofer patterns).
  horn      : exact spherical-wave (conical horn) solution  p = (A e^-jkx + B e^+jkx)/x  solved for A, B per
              frequency (analysts: 150-240 thin cylindrical slices). Plus a three-element lumped estimate
              (horn-air spring against mouth air mass) as a hand check of the resonance.
  driver    : ordinary lumped moving-coil + vented box. Datasheet values re-typed here.
  headroom  : the study's stated rules (report 23) re-written from their description.

numpy only.  python3 review_model.py > review_model_out.txt
"""
import json, math, numpy as np
RHO, C, P0 = 1.20, 343.0, 20e-6
# B&C 12NW100-8 datasheet
RE, LE, BL, MMS, CMS, RMS, SD, XMAX, PE, ZNOM = 5.1, 1.9e-3, 28.0, 0.119, 1.124e-4, 9.04, 0.0531, 9e-3, 1000.0, 8.0
A12 = math.sqrt(SD / math.pi)
VB, FB, QL = 0.055, 52.0, 7.0          # per driver
OUT = {}

# ------------------------------------------------------------------ patch (Rayleigh) radiator
def rect_patches(cx, w, h, n=None, cz=0.0):
    nx = max(4, int(round(w / 0.02))); nz = max(4, int(round(h / 0.02)))
    xs = cx - w / 2 + (np.arange(nx) + 0.5) * w / nx; zs = cz - h / 2 + (np.arange(nz) + 0.5) * h / nz
    X, Z = np.meshgrid(xs, zs); return X.ravel(), Z.ravel(), np.full(X.size, w * h / (nx * nz))
def disc_patches(cx, a, cz=0.0):
    n = int(round(2 * a / 0.02)); d = 2 * a / n
    xs = -a + (np.arange(n) + 0.5) * d; X, Z = np.meshgrid(xs, xs); m = X ** 2 + Z ** 2 <= a * a
    X, Z = X[m], Z[m]; dS = np.full(X.size, math.pi * a * a / X.size); return X + cx, Z + cz, dS
class Face:
    """a set of flat, in-phase, equal-velocity patches in an infinite baffle; 'groups' = index arrays per driver"""
    def __init__(self, parts):
        self.x = np.concatenate([p[0] for p in parts]); self.z = np.concatenate([p[1] for p in parts])
        self.dS = np.concatenate([p[2] for p in parts]); self.S = float(self.dS.sum())
        self.R = np.hypot(self.x[:, None] - self.x[None, :], self.z[:, None] - self.z[None, :])
        self.ae = np.sqrt(self.dS / math.pi)
    def zrad(self, f):
        """acoustic radiation impedance seen by the whole face moving as one (Pa s/m3) = <p>/U_total"""
        k = 2 * math.pi * f / C; w = 2 * math.pi * f
        Rr = self.R + np.eye(len(self.x))               # dummy 1 on the diagonal, overwritten below
        G = 1j * w * RHO / (2 * math.pi) * np.exp(-1j * k * Rr) / Rr * self.dS[None, :]
        # self term: small baffled piston  rho c [ (ka)^2/2 + j 8ka/(3pi) ]  (pressure per unit velocity)
        np.fill_diagonal(G, RHO * C * ((k * self.ae) ** 2 / 2 + 1j * 8 * k * self.ae / (3 * math.pi)))
        p = G.sum(axis=1)                       # pressure on each patch for unit velocity everywhere
        return complex((p * self.dS).sum() / self.S / self.S)        # <p> / (S * 1 m/s)
    def pattern(self, f, ux, uz):
        k = 2 * math.pi * f / C
        ph = np.exp(1j * k * (np.multiply.outer(ux, self.x) + np.multiply.outer(uz, self.z)))
        return np.abs((ph * self.dS).sum(axis=-1)) / self.S
    def bw(self, f, plane='H'):
        th = np.linspace(0, 90, 901); s = np.sin(np.radians(th)); z0 = np.zeros_like(s)
        d = self.pattern(f, s, z0) if plane == 'H' else self.pattern(f, z0, s)
        i = np.nonzero(d < 10 ** (-6 / 20))[0]; return 180.0 if len(i) == 0 else float(2 * th[i[0]])
    def DI_pattern(self, f):
        th = np.radians(np.arange(0.5, 90, 1.0)); ph = np.radians(np.arange(1.5, 360, 3.0)); T, Pp = np.meshgrid(th, ph, indexing='ij')
        d = self.pattern(f, np.sin(T) * np.cos(Pp), np.sin(T) * np.sin(Pp))
        return 10 * math.log10(4 * math.pi / float(np.sum(d ** 2 * np.sin(T)) * math.radians(1.0) * math.radians(3.0)))
    def DI_power(self, f):
        """same quantity from the radiation resistance (energy balance) - cross-check of the patch sum"""
        R = self.zrad(f).real; return 10 * math.log10(4 * math.pi * RHO * f * f / (C * R) / 2) + 10 * math.log10(1.0)

def pair_cones(s): return Face([disc_patches(-s / 2, A12), disc_patches(+s / 2, A12)])
def pair_mouths(s, w, h): return Face([rect_patches(-s / 2, w, h), rect_patches(+s / 2, w, h)])
def one_mouth(w, h): return Face([rect_patches(0.0, w, h)])

# ------------------------------------------------------------------ analytic checks of the patch sum
def j1(z):
    t = (np.arange(4000) + 0.5) * math.pi / 4000; return float(np.cos(t - z * np.sin(t)).mean())
def struve1(z):
    t = (np.arange(4000) + 0.5) / 4000; return float(2 * z / math.pi * (np.sqrt(1 - t * t) * np.sin(z * t)).mean())
def z_piston(f, S):
    a = math.sqrt(S / math.pi); z = 2 * (2 * math.pi * f / C) * a
    return RHO * C / S * ((1 - 2 * j1(z) / z) + 1j * 2 * struve1(z) / z)

# ------------------------------------------------------------------ conical horn, exact
def conical(f, St, Sm, L, Zm):
    """returns (Z_throat, U_mouth/U_throat) for a conical horn (area ~ x^2) ended by acoustic impedance Zm."""
    k = 2 * math.pi * f / C; w = 2 * math.pi * f
    if abs(Sm / St - 1) < 1e-9:                       # straight pipe
        zc = RHO * C / St; c_, s_ = math.cos(k * L), math.sin(k * L)
        A, B, Cc, D = c_, 1j * zc * s_, 1j * s_ / zc, c_
        return (A * Zm + B) / (Cc * Zm + D), 1 / (Cc * Zm + D)
    r = math.sqrt(Sm / St); x1 = L / (r - 1); x2 = x1 + L
    def pU(x, S):      # p and U of the outgoing (A) and incoming (B) spherical waves at x
        ea, eb = np.exp(-1j * k * x), np.exp(1j * k * x)
        pa, pb = ea / x, eb / x
        ua = S / (1j * w * RHO) * ea * (1j * k * x + 1) / x ** 2
        ub = S / (1j * w * RHO) * eb * (-1j * k * x + 1) / x ** 2
        return pa, pb, ua, ub
    pa2, pb2, ua2, ub2 = pU(x2, Sm)
    Bc = -(pa2 - Zm * ua2) / (pb2 - Zm * ub2)         # A = 1
    pa1, pb1, ua1, ub1 = pU(x1, St)
    p1 = pa1 + Bc * pb1; U1 = ua1 + Bc * ub1; U2 = ua2 + Bc * ub2
    return p1 / U1, U2 / U1

# ------------------------------------------------------------------ driver + box (+ horn), one driver of the pair
def solve(f, V, zfront, hm=1.0, vfc=0.0, mmd_sub=0.007, bl=BL, mms=MMS, le=LE):
    """zfront: acoustic impedance on the cone front (per driver, with neighbour's help). hm: U_out/U_into_front.
    vfc: air volume between cone and throat (m3)."""
    w = 2 * math.pi * f
    Cab = VB / (RHO * C ** 2); Map = 1 / ((2 * math.pi * FB) ** 2 * Cab)
    Ycab = 1j * w * Cab + 1 / (QL / (2 * math.pi * FB * Cab)); Zcab = 1 / Ycab; Zport = 1j * w * Map
    Zrear = Zcab * Zport / (Zcab + Zport)
    split = 1.0
    if vfc > 0:
        Zfc = 1 / (1j * w * vfc / (RHO * C ** 2)); split = Zfc / (Zfc + zfront); zfront = Zfc * zfront / (Zfc + zfront)
    Zmech = 1j * w * (mms - mmd_sub) + RMS + 1 / (1j * w * CMS) + SD ** 2 * (zfront + Zrear)
    Ze = RE + 0.1 + 1j * w * le
    u = bl * V / Ze / (Zmech + bl ** 2 / Ze)
    Ud = SD * u; Up = -Ud * Zcab / (Zcab + Zport)
    Uout = Ud * split * hm + Up
    return dict(spl=20 * math.log10(RHO * f * abs(Uout) * 2 / P0), x=math.sqrt(2) * abs(u) / w, Uout=2 * Uout, Ud=2 * Ud * split * hm)

class Case:
    """flush pair or horn pair; caches the radiation impedance of its face on the frequency grid."""
    def __init__(self, name, face, horn=None, zm_scale=None, **kw):
        self.name, self.face, self.horn, self.kw, self.zm_scale = name, face, horn, kw, zm_scale; self._z = {}
    def zface(self, f):
        if f not in self._z: self._z[f] = self.face.zrad(f)
        z = self._z[f]
        if self.zm_scale: z = self.zm_scale[0] * z.real + 1j * self.zm_scale[1] * z.imag
        return z
    def run(self, f, V=2.83):
        Zm1 = 2 * self.zface(f)                       # per driver: own U is half the total
        if self.horn is None:
            r = solve(f, V, Zm1, **self.kw)
        else:
            Zt, h = conical(f, self.horn['St'], self.horn['Sm'], self.horn['L'], Zm1)
            r = solve(f, V, Zt, hm=h, vfc=self.horn.get('Vfc', 1.2e-3), **self.kw)
        r['Rface'] = self.zface(f).real
        # power level: same sound power spread over the front hemisphere (port ignored above 100 Hz)
        r['DI'] = 10 * math.log10(2 * math.pi * RHO * f * f / (C * r['Rface']))
        r['spl_pow'] = r['spl'] - r['DI']
        return r

# ------------------------------------------------------------------ headroom, study rules (report 23) re-written
REQ = {125: 124.8, 250: 126.6, 500: 124.3}; LO, HI = 100.0, 400.0; VPK = 2 * math.sqrt(PE * ZNOM)
def hs2ff(f): return -6.0 if f <= 150 else (0.0 if f >= 500 else -6.0 * math.log(500 / f) / math.log(500 / 150))
def octof(f): return min(REQ, key=lambda o: abs(math.log(o / f)))
def lr4(f, fc, hp):
    s = 1j * f / fc; d = s * s + math.sqrt(2) * s + 1; return abs((s * s / d) ** 2 if hp else (1 / d) ** 2)
def headroom(case, V=2.83, curve='spl'):
    fb = np.geomspace(LO, HI, 25); fc = np.sqrt(fb[1:] * fb[:-1]); v2 = 0.0; byo = {o: 0.0 for o in REQ}
    for f in fc:
        s = case.run(float(f), V)[curve] + hs2ff(f); o = octof(f)
        e = (V * 10 ** ((REQ[o] + 10 * math.log10(1 / 12) - s) / 20)) ** 2; v2 += e; byo[o] += e
    xs = []
    for f in np.geomspace(60, 500, 90):
        r = case.run(float(f), V); need = REQ[octof(f)] + 20 * math.log10(lr4(f, LO, True) * lr4(f, HI, False)) - (r[curve] + hs2ff(f))
        xs.append((r['x'] * 10 ** (need / 20), float(f)))
    xm, fx = max(xs)
    return dict(V_need=math.sqrt(v2), thermal_dB=20 * math.log10(VPK / math.sqrt(v2)), by_oct={o: math.sqrt(v) for o, v in byo.items()},
                x_mm=xm * 1e3, x_f=fx, x_dB=20 * math.log10(XMAX / xm))

TH = [100, 125, 160, 200, 250, 315, 400, 500]
FINE = [float(x) for x in np.geomspace(60, 700, 150)]
def fmt(v, n=1): return ' '.join(f'{x:+6.{n}f}' for x in v)

if __name__ == '__main__':
    print('=== 0. CHECKS OF MY OWN TOOLS (before any result) ===')
    disc = Face([disc_patches(0.0, A12)])
    for f in (100, 400, 800):
        za, zp = z_piston(f, SD), disc.zrad(f)
        print(f'  patch sum vs analytic piston, 12-inch, {f} Hz: R {zp.real/za.real:.3f}  X {zp.imag/za.imag:.3f}  (1.000 = exact)')
    print(f'  DI of one 12-inch piston at 400 Hz: from pattern {disc.DI_pattern(400):.2f} dB, from radiation resistance {10*math.log10(2*math.pi*RHO*400**2/(C*disc.zrad(400).real)):.2f} dB')
    zt, h = conical(200.0, 0.05, 0.05 * 1.0000001, 0.3, RHO * C / 0.05)
    print(f'  conical solver, matched pipe: |Zt|/(rho c/S) = {abs(zt)/(RHO*C/0.05):.4f} (1), |U2/U1| = {abs(h):.4f} (1)')
    # conical vs brute-force 2000 slices, one case
    St, Sm, L = SD, 0.132, 0.15; Zm = z_piston(250.0, Sm)
    zt, h = conical(250.0, St, Sm, L, Zm)
    A, B, Cc, D = 1, 0, 0, 1; k = 2 * math.pi * 250 / C; n = 2000
    for i in range(n):
        Sa = (math.sqrt(St) + (math.sqrt(Sm) - math.sqrt(St)) * (i + 0.5) / n) ** 2; zc = RHO * C / Sa; l = L / n
        a, b, c2, d = math.cos(k * l), 1j * zc * math.sin(k * l), 1j * math.sin(k * l) / zc, math.cos(k * l)
        A, B, Cc, D = A * a + B * c2, A * b + B * d, Cc * a + D * c2, Cc * b + D * d
    print(f'  conical exact vs 2000 slices at 250 Hz: |Zt| ratio {abs(zt)/abs((A*Zm+B)/(Cc*Zm+D)):.4f}, |U2/U1| ratio {abs(h)*abs(Cc*Zm+D):.4f}')
    r1 = solve(200.0, 2.83, z_piston(200.0, SD))
    print(f'  one 12NW100 alone, 2.83 V, half space, 200 Hz: {r1["spl"]-6.02:.1f} dB  (textbook mass-controlled figure 96.4 dB; B&C datasheet 96 dB)')

    print('\n=== 1. CONTROL: the flush pair (vented 110 L, 52 Hz), cones 0.335 m apart ===')
    flush = Case('flush pair', pair_cones(0.335))
    for V, lab in ((2.83, 'true 2.83 V'), (math.sqrt(RE), '2.258 V = sqrt(1 W x 5.1 ohm)')):
        m = np.mean([flush.run(float(f), V)['spl'] for f in np.geomspace(100, 500, 40)])
        print(f'  mean level 100-500 Hz, half space, {lab}: {m:.2f} dB   [recorded "per 2.83 V": 99.1 dB]')
        print('     at 100/125/160/200/250/315/400/500: ' + ' '.join(f'{flush.run(float(f), V)["spl"]:.1f}' for f in TH))
    for V, lab in ((math.sqrt(RE), 'study convention (2.258 V curve treated as 2.83 V)'), (2.83, 'true 2.83 V')):
        # study convention: curve at 2.258 V but voltage scaled from 2.83 V
        class Conv:
            def __init__(s, c, V): s.c, s.V = c, V
            def run(s, f, V=2.83): return s.c.run(f, s.V)
        hr = headroom(Conv(flush, V))
        print(f'  headroom, {lab}: needs {hr["V_need"]:.0f} V of {VPK:.0f} V -> {hr["thermal_dB"]:+.2f} dB; by octave ' + ' / '.join(f'{v:.0f}' for v in hr['by_oct'].values()) +
              f' V; travel {hr["x_mm"]:.2f} mm at {hr["x_f"]:.0f} Hz -> {hr["x_dB"]:+.2f} dB   [recorded +1.4 dB, 153 V; +5.7 dB]')
        OUT[f'control_{V:.3f}'] = hr
    hr0 = headroom(flush)

    print('\n=== 2. HORN GAIN (a)(b): straight-sided horn per driver, throat = cone area, 1.2 L front air ===')
    print('      gain = horn minus flush pair, same volts, on axis, dB.  Then the same as sound power.')
    res = {}
    def horn_case(name, L, w=0.33, h=0.40, s=None, St=SD, Vfc=1.2e-3, **kw):
        s = s if s is not None else w + 0.0
        face = pair_mouths(s, w, h) if s > w + 1e-9 or True else one_mouth(2 * w, h)
        return Case(name, face, horn=dict(St=St, Sm=w * h, L=L, Vfc=Vfc), **kw)
    def report(case, ref=flush, tag=None):
        g = [case.run(f)['spl'] - ref.run(f)['spl'] for f in TH]; gp = [case.run(f)['spl_pow'] - ref.run(f)['spl_pow'] for f in TH]
        gf = np.array([case.run(f)['spl'] - ref.run(f)['spl'] for f in FINE]); i = int(np.argmax(gf))
        below = [f for f, x in zip(FINE, gf) if x < 1.0 and f < FINE[i]]; f1 = max(below) if below else float('nan')
        hr = headroom(case); hp = headroom(case, curve='spl_pow'); hp0 = headroom(ref, curve='spl_pow')
        print(f'  {case.name:46s} on-axis {fmt(g)} | peak {gf[i]:+.1f} dB at {FINE[i]:.0f} Hz | <1 dB below {f1:.0f} Hz')
        if case.zm_scale: gp = [float('nan')] * len(TH)      # power comparison is meaningless when only the horn's load is rescaled
        print(f'  {"":46s} power   {fmt(gp)} | thermal {hr["thermal_dB"]-hr0["thermal_dB"]:+.2f} dB (power basis {float('nan') if case.zm_scale else hp["thermal_dB"]-hp0["thermal_dB"]:+.2f}) | travel {hr["x_dB"]-hr0["x_dB"]:+.2f} dB ({hr["x_mm"]:.2f} mm at {hr["x_f"]:.0f} Hz)')
        res[tag or case.name] = dict(on_axis=dict(zip(TH, np.round(g, 2))), power=dict(zip(TH, np.round(gp, 2))), peak_dB=round(float(gf[i]), 2), peak_Hz=round(FINE[i]),
                                     below_1dB_Hz=round(f1), thermal_gain=round(hr['thermal_dB'] - hr0['thermal_dB'], 2),
                                     thermal_gain_power=round(hp['thermal_dB'] - hp0['thermal_dB'], 2), travel_gain=round(hr['x_dB'] - hr0['x_dB'], 2))
    print('  ' + ' ' * 46 + '          ' + ' '.join(f'{f:6d}' for f in TH))
    print(' -- depth ladder, mouth 0.33 x 0.40 m per driver (the analysts\' size)')
    for L in (0.05, 0.10, 0.15, 0.20, 0.30): report(horn_case(f'depth {L:.2f} m, mouth 0.33x0.40', L))
    print(' -- same with the mouth that actually fits (cell 0.323 x 0.384 m, centres 0.341 m; report 41)')
    for L in (0.10, 0.15, 0.30): report(horn_case(f'depth {L:.2f} m, mouth 0.323x0.384', L, 0.323, 0.384, 0.341))
    print(' -- sensitivity of the 0.10 / 0.15 m cases (one thing changed each)')
    for L in (0.10, 0.15):
        report(horn_case(f'{L:.2f} m, no front air volume', L, Vfc=0.0))
        report(Case(f'{L:.2f} m, mouth at a box edge (R x0.5, X x0.72)', pair_mouths(0.33, 0.33, 0.40), horn=dict(St=SD, Sm=0.132, L=L, Vfc=1.2e-3), zm_scale=(0.5, 0.72)))
    print(' -- "real" gain if the 1-D figure is an upper bound: thermal gain with the dB gain scaled to 50 %')
    for L in (0.10, 0.15):
        c = horn_case('x', L)
        class Half:
            def run(s, f, V=2.83):
                a, b = c.run(f, V), flush.run(f, V); r = dict(b); r['spl'] = b['spl'] + 0.5 * (a['spl'] - b['spl']); r['x'] = a['x']; return r
        hr = headroom(Half()); print(f'     depth {L:.2f} m at half the dB gain: thermal {hr["thermal_dB"]-hr0["thermal_dB"]:+.2f} dB')
        res[f'half_gain_{L}'] = round(hr['thermal_dB'] - hr0['thermal_dB'], 2)
    print(' -- Altec 828 as drawn (report 38: mouth 0.724 x 0.518 m, 0.36 m deep, throat 640 cm2) on ONE 12-inch pair is not a fit; shown: one horn per driver of that size')
    report(Case('828-size horn per driver (does not fit)', pair_mouths(0.724, 0.724, 0.518), horn=dict(St=SD, Sm=0.375, L=0.36, Vfc=1.2e-3)))
    report(Case('report 39 "Altec-size" 0.70x0.60, 0.60 m deep', pair_mouths(0.70, 0.70, 0.60), horn=dict(St=SD, Sm=0.42, L=0.60, Vfc=1.2e-3)))

    print('\n=== 3. LUMPED HAND CHECK of the resonance (horn-air spring on mouth air mass) ===')
    for L in (0.05, 0.10, 0.15, 0.20, 0.30):
        Sm = 0.132; Vh = L / 3 * (SD + Sm + math.sqrt(SD * Sm)) + 1.2e-3
        am = math.sqrt(2 * Sm / math.pi); Mm = 2 * 8 * RHO / (3 * math.pi ** 2 * am)          # per driver, pair mouth
        x1 = L / (math.sqrt(Sm / SD) - 1); Md = RHO * (1 / x1 - 1 / (x1 + L)) * x1 * x1 / SD    # duct mass, conical
        # compliance sits on average half-way along the duct mass
        f0 = 1 / (2 * math.pi * math.sqrt((Mm + 0.5 * Md) * Vh / (RHO * C * C)))
        g = lambda f: -20 * math.log10(abs(1 - (f / f0) ** 2))
        print(f'  depth {L:.2f} m: f0 ~ {f0:.0f} Hz; gain 100 / 125 / 160 Hz ~ {g(100):+.1f} / {g(125):+.1f} / {g(160):+.1f} dB; under 1 dB below ~ {0.33*f0:.0f} Hz; quarter-wave c/4L = {C/4/L:.0f} Hz')

    print('\n=== 4. DIRECTIVITY (d): -6 dB horizontal width and DI, patch model, infinite baffle ===')
    faces = {'two 12-inch cones, 0.335 m centres (report 36)': pair_cones(0.335), 'two cones, 0.332 m (two 319 mm frames + 13 mm)': pair_cones(0.332),
             'two cones, 0.341 m (cells with 18 mm divider)': pair_cones(0.341), 'two cones, 0.35 m (report 40 "as built")': pair_cones(0.35),
             'two mouths 0.33x0.40, 0.35 m (report 40)': pair_mouths(0.35, 0.33, 0.40), 'two mouths 0.323x0.384, 0.341 m (fits)': pair_mouths(0.341, 0.323, 0.384),
             'one mouth 0.68x0.40 (report 38/40)': one_mouth(0.68, 0.40), 'one mouth 0.664x0.384 (fits)': one_mouth(0.664, 0.384)}
    dd = {}
    for n, fc_ in faces.items():
        bwv = [fc_.bw(f) for f in (315, 400, 500)]; di = [10 * math.log10(2 * math.pi * RHO * f * f / (C * fc_.zrad(f).real)) for f in (100, 200, 315, 400, 500)]
        print(f'  {n:50s} H width 315/400/500 Hz: {bwv[0]:5.0f} {bwv[1]:5.0f} {bwv[2]:5.0f} deg | V 400: {fc_.bw(400,"V"):4.0f} | DI 100/200/315/400/500: ' + ' '.join(f'{x:.1f}' for x in di) + f' | DI(pattern) 400: {fc_.DI_pattern(400):.1f}')
        dd[n] = dict(bw=bwv, DI=di)
    OUT['directivity'] = dd
    A_eq = lambda S, f: 10 * math.log10(2 * math.pi * RHO * f * f / (C * z_piston(f, S).real))
    print(f'  report 38 method (equal-area circles): DI 400 Hz flush {A_eq(2*SD,400):.1f}, mouth {A_eq(0.264,400):.1f} -> change {A_eq(0.264,400)-A_eq(2*SD,400):+.1f} dB'
          f'   (true shapes above: {dd["two mouths 0.33x0.40, 0.35 m (report 40)"]["DI"][3]-dd["two 12-inch cones, 0.335 m centres (report 36)"]["DI"][3]:+.1f} dB)')

    print('\n=== 5. CROSSOVER DIP vs vertical spacing (40 section 3): LR4, aligned for seated at 3 m ===')
    def dip(f, d, dist=1.5, ear=0.3, HH=1.71):
        g = lambda D, h: math.hypot(D, HH - d - h) - math.hypot(D, HH - h)
        dp = g(dist, ear) - g(3.0, 0.9); return 20 * math.log10(abs(0.5 * np.exp(-2j * math.pi * f * dp / C) + 0.5))
    for d, lab in ((0.41, 'recorded "as built" (reports 23/24/36)'), (0.4925, 'cone as high as a 319 mm frame allows in the 384 mm chamber'),
                   (0.525, 'cone or mouth centred in the box'), (0.44, 'cones high AND horn 50 mm lower in its box')):
        print(f'  spacing {d:.3f} m ({lab}): lying 1.5 m, 400 / 450 / 500 Hz: ' + ' / '.join(f'{dip(f, d):+.1f}' for f in (400, 450, 500)) + ' dB')
    OUT['dip'] = {str(d): [round(dip(f, d), 2) for f in (400, 450, 500)] for d in (0.41, 0.4925, 0.525, 0.44)}
    OUT['horn'] = res
    json.dump(OUT, open('review_model_results.json', 'w'), indent=1, default=float)
