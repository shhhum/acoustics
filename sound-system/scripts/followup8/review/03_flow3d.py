"""3-D potential-flow cases for the review.  Usage: python3 03_flow3d.py CASE   -> results/flow3d_CASE.json
MODELLED, nothing measured.  See flow3d.py.  Reviewer's own geometry, built from README Addendum 9 and the
dimensions printed in report 51 (not from the designer's code).

Cases
  val16 / val8      validation: 128 x 928 mm slot (8 x 58 cells at 16 mm) at the end of a straight duct in a big flat
                    wall, half space; compare with the closed-form uniform-piston value
  P_pair            PRIMARY, both halves in the hard room corner, both driven, nothing above the 1.0 m base
  P_pair_top        same, the top speaker stack modelled as the same prism continued to 2.0 m
  P_alone           PRIMARY, other half present but its mouths closed and not driven
  P_pair_setback    PRIMARY pair, hard walls 0.16 m BEHIND the cabinet (rockwool layer taken as open air)
  P_alone_free      PRIMARY half standing alone on the floor in the open: no room walls, no partner [diagnostic lower bound]
  F_pair            FALLBACK F8-106S + corner panel, pair (symmetry plane on the dividing wall), hard room corner
  F_alone_nowall    FALLBACK half alone on a floor, no partner and no room walls                 [diagnostic]
"""
import sys, json, math, os, numpy as np, time
from flow3d import solve, in_poly
case = sys.argv[1]
# optional overrides (environment): NL = port length in cells, RFAR = far radius in m, TAG = suffix of the output file
NL_ENV = os.environ.get("NL"); R_ENV = os.environ.get("RFAR"); TAG = os.environ.get("TAG", "")
OUT = f"results/flow3d_{case}{TAG}.json"
lines = []
def P(s):
    print(s, flush=True); lines.append(s)
R2 = math.sqrt(2)
res = dict(case=case)

if case.startswith('val'):
    h = 0.016 if case == 'val16' else 0.008
    w, hh, Ld = 0.128, 0.928, 0.320
    Rf = 1.6 if h == 0.016 else 1.2
    nx = int(round((Ld + Rf) / h)); ny = int(round(2 * Rf / h)) + int(round(w / h)); nz = int(round(2 * Rf / h)) + int(round(hh / h))
    # x: duct from 0..Ld, half-space x > Ld.  slot centred in y, z
    xi = (np.arange(nx) + .5) * h; yj = (np.arange(ny) + .5) * h - ny * h / 2; zk = (np.arange(nz) + .5) * h - nz * h / 2
    X, Y, Z = np.meshgrid(xi, yj, zk, indexing='ij')
    duct = (X < Ld) & (np.abs(Y) < w / 2) & (np.abs(Z) < hh / 2)
    ext = X > Ld
    air = duct | ext
    rr = np.sqrt((X - Ld) ** 2 + Y ** 2 + Z ** 2)
    dirich = ext & (rr > Rf)
    src = np.zeros(air.shape); first = duct & (X < h); src[first] = 1.0 / first.sum()
    A = w * hh
    p, e, it = solve(air, src, dirich, h, log=P)
    E = e.sum(); Leff = E * A
    Lduct = Ld - h / 2              # source enters at the centre of the first cell layer (on average)
    tail = A / (2 * math.pi * Rf)
    # closed form, uniform piston in an infinite baffle
    a, b = w, hh; d = math.hypot(a, b)
    I = 2 * (a * a * b * math.asinh(b / a) + a * b * b * math.asinh(a / b)) - 2 / 3 * (d ** 3 - a ** 3 - b ** 3)
    dp = I / (2 * math.pi * A)
    P(f"{case}: h {h*1e3:.0f} mm, iterations {it}; L_eff {Leff*1e3:.1f} mm; duct part {Lduct*1e3:.1f}; end correction inside R {1e3*(Leff-Lduct):.1f} mm + tail {tail*1e3:.1f} = {1e3*(Leff-Lduct+tail):.1f} mm; energy outside the duct {e[ext].sum()*A*1e3:.1f} mm")
    P(f"   closed-form uniform-piston end correction for {w*1e3:.0f} x {hh*1e3:.0f}: {dp*1e3:.1f} mm (a real duct end is a few per cent below the piston value)")
    res.update(h=h, Leff=Leff, d_out=Leff - Lduct + tail, piston=dp)

elif case.startswith('P_'):
    h = 0.016
    setback = 0.16 if 'setback' in case else 0.0
    free = case == 'P_alone_free'
    R = 1.6 if free else 2.56
    if R_ENV: R = float(R_ENV)
    mg = int(round(setback / h))                       # margin cells behind the cabinet
    if free: mg = int(round(1.6 / h))
    off = -0.004                                       # grid line on the end-face plane x = 1.228 (index 77)
    n = int(round(((1.228 + R if free else R) + 0.1) / h)) + mg
    nz = int(round((R + 0.1) / h))
    ci = (np.arange(n) - mg + .5) * h + off            # cell-centre coordinate, room frame
    X2, Y2 = np.meshgrid(ci, ci, indexing='ij')
    # ---- plan masks of half A (wall-side panel along x, against the wall y = 0)
    outer = [(0, 0), (1.228, 0), (1.228, 0.231), (0.7295, 0.7295)]
    s = 0.018 * R2; sb = 0.036 * R2
    inner = [(0.018 + s, 0.018), (1.210, 0.018), (1.210, 1.459 - sb - 1.210), ((1.459 - sb + s) / 2, (1.459 - sb - s) / 2)]
    boxA = in_poly(outer, X2, Y2); cavA = in_poly(inner, X2, Y2)
    I = lambda v: int(round((v - off) / h)) + mg       # index of the cell whose lower edge is at v
    i_end = I(1.228)                                   # first exterior cell in x
    NL = int(NL_ENV) if NL_ENV else 31                 # port length in cells: 496 mm (report 51: 490)
    NS = 25                                            # shelf length 400 mm
    j0, j1 = I(0.016), I(0.144)                        # channel cells j0..j1-1  (y 16..144 mm, 128 wide; report: 18..146)
    chanA = np.zeros_like(boxA); chanA[i_end - NL:i_end, j0:j1] = True
    partA = np.zeros_like(boxA); partA[i_end - NL:i_end, j1] = True         # 16 mm partition (report: 18)
    shelfA = np.zeros_like(boxA); shelfA[i_end - NS:i_end, j0:j1] = True
    cavA &= ~chanA & ~partA
    k0, k1, ks = 3, 60, 31                             # interior air k0..k1-1 (48..960 mm above the floor), shelf cell ks
    kb = 62                                            # box top at 0.992 m
    ktop = int(round(2.0 / h)) if 'top' in case else kb
    shape = (n, n, nz)
    air = np.ones(shape, bool)
    cav = np.zeros(shape, bool); port = np.zeros(shape, bool)
    def add_half(box, cv, ch, sh, driven, open_mouth=True):
        air[box, :ktop] = False
        if not open_mouth: return
        for k in range(k0, k1):
            lay_c = cv; lay_p = ch & ~sh if k == ks else ch
            cav[:, :, k] |= lay_c if driven else False
            air[:, :, k] |= lay_c | lay_p
            port[:, :, k] |= lay_p
    add_half(boxA, cavA, chanA, shelfA, True)
    partner = not free
    if partner:
        add_half(boxA.T, cavA.T, chanA.T, shelfA.T, case != 'P_alone', open_mouth=(case != 'P_alone'))
    X, Y, Z = np.meshgrid(ci, ci, (np.arange(nz) + .5) * h, indexing='ij')
    rr = np.sqrt(X ** 2 + Y ** 2 + Z ** 2) if not free else np.sqrt((X - 1.228) ** 2 + Y ** 2 + Z ** 2)
    ext = air & ~cav & ~port
    dirich = ext & (rr > R)
    ndr = 1 if (case == 'P_alone' or free) else 2
    src = np.zeros(shape)
    if ndr == 2:
        cA = cav & (X > Y); cB = cav & (X < Y)
        src[cA] = 1.0 / cA.sum(); src[cB] = 1.0 / cB.sum()
    else:
        src[cav] = 1.0 / cav.sum()
    A_grid = (j1 - j0) * h * (k1 - k0 - 1) * h
    P(f"{case}: grid {shape}, h {h*1e3:.0f} mm, air cells {air.sum()}, cavity volume per half {cav.sum()*h**3/ndr*1e3:.1f} L, port area (grid) {A_grid:.4f} m2, port length {NL*h*1e3:.0f} mm")
    p, e, it = solve(air, src, dirich, h, log=P)
    Eh = e.sum() / ndr
    Om = math.pi / 2 if not free else 2 * math.pi
    if setback: Om = math.pi / 2
    tail = ndr * A_grid / (Om * R)
    Lin = e[cav].sum() / ndr * A_grid; Lp = e[port].sum() / ndr * A_grid; Lo = e[ext].sum() / ndr * A_grid
    P(f"{case}: iterations {it}; L_eff total inside R = {Eh*A_grid*1e3:.1f} mm  (cavity {Lin*1e3:.1f} + channel {Lp*1e3:.1f} + outside {Lo*1e3:.1f}); tail beyond R {tail*1e3:.1f} mm -> TOTAL {1e3*(Eh*A_grid+tail):.1f} mm")
    res.update(h=h, A_grid=A_grid, L_port=NL * h, Leff_inR=Eh * A_grid, tail=tail, Leff=Eh * A_grid + tail, cav=Lin, chan=Lp, out=Lo, V_cav=cav.sum() * h ** 3 / ndr)

elif case.startswith('F_'):
    h = 0.106 / 6                                      # 17.67 mm: slot 106 = 6 cells, panel 1 cell, baffle 2 cells
    alone = case == 'F_alone_nowall'
    R = 2.5
    # baffle frame: t along the front face from the dividing plane, d behind the OUTER front face (towards the room corner)
    nt_neg = int(round((R + 0.1) / h)) if alone else 0
    nt = int(round((R + 0.1) / h)) + nt_neg
    nd_front = int(round((R + 0.1) / h)); nd_back = int(round(1.05 / h)) if not alone else int(round((R + 0.1) / h))
    nd = nd_front + nd_back; nz = int(round((R + 0.1) / h))
    tc = (np.arange(nt) - nt_neg + .5) * h; dc = (np.arange(nd) - nd_front + .5) * h
    T2, D2 = np.meshgrid(tc, dc, indexing='ij')
    outer = [(0, 0), (0.705, 0), (0.868, 0.163), (0, 1.032)]
    box = in_poly(outer, T2, D2)
    # inner outline: t >= 18, d >= 36, t + d <= 1.032 - 18*sqrt2, t - d <= 0.705 - 18*sqrt2 ; corner panel closes d > 0.698
    S = 1.032 - 0.018 * R2; Dd = 0.705 - 0.018 * R2
    cav2 = (T2 > 0.018) & (D2 > 0.036) & (T2 + D2 < S) & (T2 - D2 < Dd) & (D2 < 0.698)
    it0 = nt_neg + 1                                   # slot cells it0..it0+5  (t 17.7..123.7)
    id0 = nd_front                                     # d = 0 plane
    NLc = int(NL_ENV) if NL_ENV else 24                # 424 mm from the outer front face (report: 420)
    NSh = 17                                           # shelf 300 mm
    chan = np.zeros_like(box); chan[it0:it0 + 6, id0:id0 + NLc] = True
    part = np.zeros_like(box); part[it0 + 6, id0:id0 + NLc] = True
    shelf = np.zeros_like(box); shelf[it0:it0 + 6, id0:id0 + NSh] = True
    cav2 &= ~chan & ~part
    k0, k1, ks = 3, 56, 29                             # air 53..989 mm above the floor (report 43..964), shelf 1 cell
    kb = int(round(1.0 / h))
    shape = (nt, nd, nz)
    air = np.ones(shape, bool); cav = np.zeros(shape, bool); port = np.zeros(shape, bool)
    air[box, :kb] = False
    if not alone:
        room_out = (T2 + D2 > 1.032)                   # behind the room wall (the wall is the line t + d = 1.032)
        air[room_out, :] = False
    for k in range(k0, k1):
        lp = chan & ~shelf if k == ks else chan
        cav[:, :, k] = cav2; port[:, :, k] = lp; air[:, :, k] |= cav2 | lp
    T, D, Z = np.meshgrid(tc, dc, (np.arange(nz) + .5) * h, indexing='ij')
    rr = np.sqrt(T ** 2 + (D - 1.032) ** 2 + Z ** 2) if not alone else np.sqrt(T ** 2 + D ** 2 + Z ** 2)
    ext = air & ~cav & ~port
    dirich = ext & (rr > R)
    src = np.zeros(shape); src[cav] = 1.0 / cav.sum()
    A_grid = 6 * h * (k1 - k0 - 1) * h
    P(f"{case}: grid {shape}, h {h*1e3:.2f} mm, cavity {cav.sum()*h**3*1e3:.1f} L, port area (grid) {A_grid:.4f} m2, length {NLc*h*1e3:.0f} mm")
    p, e, it = solve(air, src, dirich, h, log=P)
    Eh = e.sum()
    # symmetric half-domain = pair: corner solid angle pi/2 shared by two halves -> per half pi/4
    tail = A_grid / ((math.pi / 4 if not alone else 2 * math.pi) * R)
    Lin = e[cav].sum() * A_grid; Lp = e[port].sum() * A_grid; Lo = e[ext].sum() * A_grid
    P(f"{case}: iterations {it}; L_eff inside R = {Eh*A_grid*1e3:.1f} mm (cavity {Lin*1e3:.1f} + channel {Lp*1e3:.1f} + outside {Lo*1e3:.1f}); tail {tail*1e3:.1f} -> TOTAL {1e3*(Eh*A_grid+tail):.1f} mm")
    res.update(h=h, A_grid=A_grid, L_port=NLc * h, Leff_inR=Eh * A_grid, tail=tail, Leff=Eh * A_grid + tail, cav=Lin, chan=Lp, out=Lo, V_cav=cav.sum() * h ** 3)

res['log'] = lines
json.dump(res, open(OUT, 'w'), indent=1, default=float)
