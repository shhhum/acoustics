"""Port-layout enumeration for one half of the five-sided corner sub base. 2026-12-11. Geometry only:
port length from the classic Helmholtz estimate with the end correction that reproduces the recorded
rectangular design (control.py); port air speed scaled from the recorded simulator value by area
(and by net volume, slope from the lumped model). NOTHING MEASURED.
Fit rule (stated in the report): clear distance from the edge of the port's inner mouth to the nearest
panel >= max(100 mm, smaller side of the port cross-section) -> 'yes'; >= 100 mm only -> 'marginal';
else 'no'. Driver rule: >= 25 mm between any port panel and the cut-out circle / frame / motor."""
import json, math, os
import geom as G
from control import length_for, helmholtz_fb, end_corr, U_PK, V_REF, FB, C, A_REF
R2 = G.R2; TP = G.T_PLY; INN = G.INN; S = INN['S']; T0 = INN['t0']; Z0, Z1, HIN = G.Z0, G.Z1, G.H_IN
VOL = G.volumes(); AVAIL = VOL['avail']
TMIN, TMAX, ZMIN, ZMAX = G.driver_limits()
RK = G.RC + G.CLR                    # keep-out radius round the driver axis in the baffle plane (0.279)
SPEED_REF_HI = 17.3                  # recorded upper value for the rectangular design
VEXP = 0.67                          # port volume velocity ~ V^0.67 near 300 L (slope of the lumped model in control.py)
def speed(Atot, V): return U_PK * (V / V_REF) ** VEXP / Atot
def fitword(clear, minside):
    if clear >= max(0.100, minside) - 1e-9: return 'yes'
    if clear >= 0.100 - 1e-9: return 'marginal'
    return 'no'
def solve_equal(areas, wallvol, extra_air=0.0, coupled=False):
    """Shortest common physical length (1 mm scan) at which the ports tune the REMAINING air to 34 Hz.
    coupled=True: mouths are adjacent (thin shelf between) -> end correction of the combined opening.
    Returns (L, V); L = None if no length works (the port eats the volume faster than it lowers the tuning)."""
    A = sum(areas)
    for i in range(0, 1500):
        L = i / 1000.0
        V = AVAIL - A * L - wallvol(L) - extra_air
        if V <= 0.05: break
        fb = helmholtz_fb([A], [L], V) if coupled else helmholtz_fb(areas, [L] * len(areas), V)
        if fb <= FB: return L, V
    return None, None
def rect_circle_clear(t1, t2, z1, z2, tc, zc):
    """distance from rectangle (incl. its panels) to the cut-out circle (negative = overlap)."""
    dt = max(t1 - tc, 0, tc - t2); dz = max(z1 - zc, 0, zc - z2)
    return math.hypot(dt, dz) - G.RC
CANDS = []
def add(**k):
    k.setdefault('lengths_m', [k['length_m']] * k.get('n_ports', 1))
    if k.get('length_m') is not None and k['length_m'] < 0.10 and k['fits'] != 'no':
        k['fits'] = 'no'; k['note'] = (k.get('note', '') + ' (area too small: even a bare hole tunes at or below 34 Hz only with ~0 length)').strip()
    v_ = k['speed_ms']
    k['speed_class'] = 'n/a' if v_ is None else ('as rectangular (<=17.3)' if v_ <= SPEED_REF_HI + 0.05 else 'a little worse (17.3-20)' if v_ <= 20 else 'worse (20-25): likely audible on bass sine tones at full drive' if v_ <= 25 else 'chuffing (>25)')
    for key in ('area_m2', 'length_m', 'port_volume_used_L', 'net_air_L', 'speed_ms', 'inner_clear_mm', 'driver_clear_mm'):
        if k.get(key) is not None: k[key] = round(k[key], 4 if key == 'area_m2' else (3 if key == 'length_m' else 1))
    k['lengths_m'] = [round(x, 3) for x in k['lengths_m']]
    CANDS.append(k)
def verdict(fit, drv_clear, v, extra_ok=True):
    ok_geom = fit != 'no' and drv_clear >= G.CLR - 1e-9 and extra_ok
    if not ok_geom: return 'no'
    return fit   # 'yes' or 'marginal'
def nosol(layout, name, face, n, w, h, A, tc, zc, build, note):
    add(layout=layout, name=name, mouth_face=face, n_ports=n, mouth_w_x_h_mm=[round(w * 1e3), round(h * 1e3)], area_m2=A,
        length_m=None, lengths_m=[], port_volume_used_L=None, net_air_L=None, speed_ms=None, inner_clear_mm=None,
        driver_centre_t_z_mm=[round(tc * 1e3), round(zc * 1e3)], driver_clear_mm=None, fits='no', build_difficulty_1to5=build,
        note=(note + ' NO LENGTH TUNES 34 Hz: the ports eat the box volume faster than they lower the tuning').strip())
# ---------------------------------------------------------------- family A: straight ports from the
# front face along the dividing wall (rectangular cross-section w x h, n stacked/side by side)
def front_ports(name, w, h, n, tc, zc, rects, fullheight=False, build=2, note='', layout=''):
    """rects: list of (t1,t2,z1,z2) air openings; panels: 18 mm partition on the far-t side, shelf(s)."""
    a = w * h; areas = [a] * n
    part_h = HIN if fullheight else h + TP
    def wallvol(L):
        Li = L - G.T_BAFFLE
        return n * (TP * Li * (h if not fullheight else HIN) + (0 if fullheight else TP * Li * (w + TP)))
    L, V = solve_equal(areas, wallvol)
    if L is None: return nosol(layout, name, 'front face', n, w, h, sum(areas), tc, zc, build, note)
    tfar = max(r[1] for r in rects)                    # air edge furthest from the dividing wall
    clear = (S - tfar - L) / R2                        # perpendicular to the wall-side panel
    dc = min(rect_circle_clear(r[0], r[1] + TP, r[2] - (0 if r[2] <= Z0 + 1e-9 else TP), r[3] + (0 if r[3] >= Z1 - 1e-9 else TP), tc, zc) for r in rects)
    fit = fitword(clear, min(w, h))
    v = speed(sum(areas), V)
    add(layout=layout, name=name, mouth_face='front face', n_ports=n, mouth_w_x_h_mm=[round(w * 1e3), round(h * 1e3)],
        area_m2=sum(areas), length_m=L, port_volume_used_L=(AVAIL - V) * 1e3, net_air_L=V * 1e3, speed_ms=v,
        inner_clear_mm=clear * 1e3, driver_centre_t_z_mm=[round(tc * 1e3), round(zc * 1e3)], driver_clear_mm=dc * 1e3,
        fits=verdict(fit, dc, v), build_difficulty_1to5=build, note=note)
    return CANDS[-1]
# (8a) full-height slot beside the driver at the dividing-wall end; driver pushed to the outer end
w8 = TMAX - RK - TP - T0                       # widest slot that leaves 25 mm to the cut-out
w8 = math.floor(w8 * 1000) / 1000
front_ports('8a full-height slot at the dividing wall', w8, HIN, 1, TMAX, (Z0 + Z1) / 2,
            [(T0, T0 + w8, Z0, Z1)], fullheight=True, build=2, layout='8',
            note='one partition 18 mm, full height (doubles as a brace); driver moved 69 mm towards the outer end')
# (1) one narrow tall FLOOR port against the dividing wall (not full height): scan w,h for max area that fits
best = None
for zc in (ZMAX,):
    for wi in range(80, 360, 5):
        for hi in range(150, 760, 5):
            w, h = wi / 1e3, hi / 1e3
            dc = rect_circle_clear(T0, T0 + w + TP, Z0, Z0 + h + TP, TMAX, zc)
            if dc < G.CLR: continue
            a = w * h
            L, V = solve_equal([a], lambda L: TP * (L - .036) * h + TP * (L - .036) * (w + TP))
            if L is None: continue
            clear = (S - (T0 + w) - L) / R2
            if fitword(clear, min(w, h)) != 'yes': continue
            if best is None or a > best[0]: best = (a, w, h, zc)
a, w, h, zc = best
front_ports('1 narrow tall floor port at the dividing wall (largest that fits)', w, h, 1, TMAX, zc,
            [(T0, T0 + w, Z0, Z0 + h)], build=2, layout='1',
            note='driver raised to the top and moved to the outer end (layout 9) to make room; shelf + partition')
# (1b) the "obvious" wide floor port with the driver raised, same area as the old slot: does it fit?
h = ZMAX - RK - TP - Z0; w = round(A_REF / h, 3)
front_ports('1b wide floor port, old area, driver raised', w, h, 1, G.FACE / 2, ZMAX, [(T0, T0 + w, Z0, Z0 + h)],
            build=2, layout='1', note='negative result: inner end runs into the wall-side panel')
# (2) two ports: one below, one above the driver, in the baffle corners at the dividing wall
best = None
zc = (Z0 + Z1) / 2
for tc in (TMAX, G.FACE / 2):
    best = None
    for wi in range(80, 420, 5):
        w = wi / 1e3
        # tallest h such that the port corner (with panels) stays RK from the driver axis
        dt = tc - (T0 + w + TP)
        hmax = (zc - Z0 - TP) - (math.sqrt(max(RK ** 2 - dt ** 2, 0)) if dt > 0 else RK) if dt < RK else (zc - Z0 - TP - 0.02)
        h = math.floor(min(hmax, 0.42) * 200) / 200
        if h < 0.08: continue
        a = w * h
        L, V = solve_equal([a, a], lambda L: 2 * (TP * (L - .036) * h + TP * (L - .036) * (w + TP)))
        if L is None: continue
        clear = (S - (T0 + w) - L) / R2
        if fitword(clear, min(w, h)) != 'yes': continue
        if best is None or a > best[0]: best = (a, w, h)
    a, w, h = best
    front_ports('2 two ports, below + above the driver, at the dividing wall (driver %s)' % ('at outer end' if tc == TMAX else 'centred'),
                w, h, 2, tc, zc, [(T0, T0 + w, Z0, Z0 + h), (T0, T0 + w, Z1 - h, Z1)], build=3, layout='2',
                note='two shelves + two partitions; largest pair that passes the fit rule')
# (2b) same but pushed to the old total area: what breaks
w, h = 0.30, 0.175
front_ports('2b two ports below + above, old total area', w, h, 2, TMAX, zc, [(T0, T0 + w, Z0, Z0 + h), (T0, T0 + w, Z1 - h, Z1)],
            build=3, layout='2', note='negative result: two ports need ~0.77 m each (smaller end correction) and hit the wall-side panel')
# (8b) full-height slot at the OUTER end of the baffle, straight back
w = 0.10; tc = TMIN
t1 = INN['Dd'] + INN['d0'] - w                         # slot air from t1 to the baffle/end-face inner corner
Lmax = S - t1 - 0.100 * R2                              # longest straight port leaving 100 mm
a = w * HIN; V = AVAIL - a * Lmax - TP * Lmax * HIN
fb = helmholtz_fb([a], [Lmax], V)
aa = a
for _ in range(200):                                    # area that would tune 34 Hz at that length
    V2 = AVAIL - aa * Lmax - TP * Lmax * HIN
    if helmholtz_fb([aa], [Lmax], V2) > FB: aa *= 0.99
    else: break
add(layout='8', name='8b full-height slot at the outer end of the baffle, straight', mouth_face='front face', n_ports=1,
    mouth_w_x_h_mm=[round(aa / HIN * 1e3), round(HIN * 1e3)], area_m2=aa, length_m=Lmax, port_volume_used_L=(AVAIL - V2) * 1e3,
    net_air_L=V2 * 1e3, speed_ms=speed(aa, V2), inner_clear_mm=100.0, driver_centre_t_z_mm=[round(tc * 1e3), round(zc * 1e3)],
    driver_clear_mm=(t1 - TP - tc - G.RC) * 1e3, fits='no', build_difficulty_1to5=2,
    note='negative result: only %.0f mm of depth there; a %.0f mm wide slot at that length tunes %.0f Hz, and the area that does tune 34 Hz is far too small' % ((S - t1) * 1e3, w * 1e3, fb))
# (3) two floor ports side by side, different lengths (driver raised)
w = 0.15; g = 0.15; tc = G.FACE / 2
hcap = ZMAX - RK - TP - Z0
LA = S - (T0 + w) - g * R2; LB = S - (T0 + 2 * w + TP) - g * R2
h = hcap
for _ in range(400):
    a = w * h
    V = AVAIL - a * (LA + LB) - TP * ((LA + LB) * (w + TP) + (LA + LB) * h)
    if helmholtz_fb([a, a], [LA, LB], V) > FB: h -= 0.001
    else: break
a = w * h; sA = a / (LA + end_corr(a)); sB = a / (LB + end_corr(a))
U = U_PK * (V / V_REF) ** VEXP
vA = U * sA / (sA + sB) / a; vB = U * sB / (sA + sB) / a
add(layout='3', name='3 two floor ports side by side, different lengths', mouth_face='front face', n_ports=2,
    mouth_w_x_h_mm=[round(w * 1e3), round(h * 1e3)], area_m2=2 * a, length_m=(LA + LB) / 2, lengths_m=[LA, LB],
    port_volume_used_L=(AVAIL - V) * 1e3, net_air_L=V * 1e3, speed_ms=vB, speed_each_ms=[round(vA, 1), round(vB, 1)],
    inner_clear_mm=g * 1e3, driver_centre_t_z_mm=[round(tc * 1e3), round(ZMAX * 1e3)],
    driver_clear_mm=(ZMAX - (Z0 + h + TP) - G.RC) * 1e3, fits='yes', build_difficulty_1to5=3,
    note='acts as ONE port, not two tunings; air takes the short port: %.1f m/s in the short one vs %.1f in the long one' % (vB, vA))
# (4) floor slot with the inner end cut on the slant (trapezoid in plan), driver raised
for w, g in ((0.45, 0.15), (0.45, 0.20), (0.30, 0.15)):
    L1 = S - T0 - g * R2; L2 = S - (T0 + w) - g * R2          # long side / short side
    Lh = w / math.log(L1 / L2)                                 # width-averaged (harmonic) length, strip model
    h = hcap
    for _ in range(400):
        a = w * h; dl = end_corr(a)
        Lh_eff = w / math.log((L1 + dl) / (L2 + dl))
        V = AVAIL - a * (L1 + L2) / 2 - TP * ((w + TP) * (L1 + L2) / 2 + h * L2)
        fb = C / (2 * math.pi) * math.sqrt(a / (Lh_eff * V))
        if fb > FB: h -= 0.001
        else: break
    vmean = speed(a, V); vshort = vmean * Lh_eff / (L2 + dl)
    add(layout='4', name='4 floor slot %d wide, inner end cut on the slant, %d mm gap' % (w * 1e3, g * 1e3), mouth_face='front face', n_ports=1,
        mouth_w_x_h_mm=[round(w * 1e3), round(h * 1e3)], area_m2=a, length_m=Lh, lengths_m=[L1, L2],
        port_volume_used_L=(AVAIL - V) * 1e3, net_air_L=V * 1e3, speed_ms=vshort, speed_each_ms=[round(vmean, 1), round(vshort, 1)],
        inner_clear_mm=g * 1e3, driver_centre_t_z_mm=[round(tc * 1e3), round(ZMAX * 1e3)],
        driver_clear_mm=(ZMAX - (Z0 + h + TP) - G.RC) * 1e3, fits=fitword(g, min(w, h)), build_difficulty_1to5=3,
        note='lengths %.0f mm at the dividing wall to %.0f mm at the short side; strip model puts %.1f m/s at the short side (mean %.1f)' % (L1 * 1e3, L2 * 1e3, vshort, vmean))
# ---------------------------------------------------------------- family B: port along the wall-side panel
S_CORNER = (G.FACE - T0 + (S - T0)) / R2            # distance along the channel from the OUTER end face to the sharp inner corner
def wall_channel(name, w, h, n, tc, L_extra_air=0.0, mouth='short end face', build=2, note='', layout='5', bend_len=None):
    """Channel of perpendicular width w against the wall-side panel, n ports stacked (n=2: one shelf)."""
    a = w * h; areas = [a] * n
    def wallvol(L):
        return TP * (L - TP) * HIN + (n - 1) * TP * w * (L - TP)
    L, V = solve_equal(areas, wallvol, L_extra_air, coupled=(n > 1))
    if L is None: return None
    s_in = L if bend_len is None else L - bend_len[0] + bend_len[1]   # channel position of the inner mouth
    clear = (S_CORNER - s_in - w) / R2                # partition-side mouth edge to the dividing wall (perpendicular)
    escape = (S_CORNER - s_in) - w - TP               # opening between partition end and dividing wall
    dw, de = G.driver_panel_clear(tc)
    dc = dw - (w + TP)
    fit = fitword(clear, min(w, h))
    v = speed(sum(areas), V)
    add(layout=layout, name=name, mouth_face=mouth, n_ports=n, mouth_w_x_h_mm=[round(w * 1e3), round(h * 1e3)],
        area_m2=sum(areas), length_m=L, port_volume_used_L=(AVAIL - V) * 1e3, net_air_L=V * 1e3, speed_ms=v,
        inner_clear_mm=clear * 1e3, escape_gap_mm=round(escape * 1e3), driver_centre_t_z_mm=[round(tc * 1e3), round((Z0 + Z1) / 2 * 1e3)],
        driver_clear_mm=dc * 1e3, fits=verdict(fit, dc, v), build_difficulty_1to5=build, note=note)
    return CANDS[-1]
END_IN = G.seglen(INN['poly'][1], INN['poly'][2])   # 0.180 inner width of the end face
w5 = round(A_REF / HIN, 3)
wall_channel('5a end-face mouth, full-height channel along the wall-side panel', w5, HIN, 1, G.FACE / 2, build=1,
             note='ONE flat partition parallel to the wall-side panel; inner end opens into the sharp-corner pocket (this is also layout 7 done the short way)')
h2 = (HIN - TP) / 2; w52 = round(A_REF / (2 * h2), 3)
wall_channel('5b TWO ports: 5a split by a mid-height shelf', w52, h2, 2, G.FACE / 2, build=2,
             note='answers "two ports": same channel with one horizontal shelf (a brace). Mouths are adjacent so they act as one opening; if they acted independently the length would be ~0.81 m (upper bound) - cut long, trim')
TRADE = []
for wi in range(90, 161, 5):
    w_ = wi / 1e3; a_ = w_ * HIN
    r = solve_equal([a_], lambda L: TP * (L - TP) * HIN)
    if r[0] is None: TRADE.append((w_, a_, None, None, None, None)); continue
    cl = (S_CORNER - r[0] - w_) / R2
    TRADE.append((w_, a_, r[0], r[1], speed(a_, r[1]), cl))
# 11a: mouth on the FRONT face at the outer end, 45-degree bend, then along the wall-side panel
tc = TMIN; w = w5
t_a = INN['Dd'] + INN['d0'] - w                      # mouth air from t_a to the baffle/end-face inner corner
tm = t_a + w / 2
d_turn = S - w * R2 / 2 - tm                         # centre line reaches the channel centre line here
s_turn = (G.FACE - tm + d_turn) / R2                 # channel coordinate of that point
pocket = 0.5 * END_IN * END_IN * HIN * 0.5           # rough extra air in the end pocket beside the bend
c = wall_channel('11a front-face mouth at the outer end, 45 deg bend, along the wall-side panel', w, HIN, 1, tc, L_extra_air=pocket,
                 mouth='front face', build=3, layout='11', bend_len=(d_turn, s_turn),
                 note='mouth faces the room like the driver; bend adds +/-5 % length uncertainty; driver moved 56 mm towards the dividing wall')
c['driver_clear_mm'] = round(min(c['driver_clear_mm'], (t_a - TP - tc - G.RC) * 1e3), 1)
c['fits'] = c['fits'] if c['driver_clear_mm'] >= 25 else 'no'
# 11b: two ports per half: one front slot at the dividing wall + one end-face channel, equal lengths
a_each = A_REF / 2; w = round(a_each / HIN, 3)
L, V = solve_equal([w * HIN] * 2, lambda L: 2 * TP * L * HIN)
assert L is not None
clear_front = (S - (T0 + w) - L) / R2; clear_end = (S_CORNER - L - w) / R2
# the two inner mouths must not run into each other: front slot inner end at d=L against the dividing wall,
# channel inner end at s=L along the wall panel -> gap between partition ends
p_front = G.td_to_xy((T0 + w + TP, L)); 
t_ch = (S + G.FACE - L * R2) / 2 - (w + TP) / R2; d_ch = S - (w + TP) * R2 - t_ch
gap = math.hypot(t_ch - (T0 + w + TP), d_ch - L)
add(layout='11', name='11b TWO ports: front slot at the dividing wall + end-face channel', mouth_face='front face + short end face', n_ports=2,
    mouth_w_x_h_mm=[round(w * 1e3), round(HIN * 1e3)], area_m2=2 * w * HIN, length_m=L, port_volume_used_L=(AVAIL - V) * 1e3, net_air_L=V * 1e3,
    speed_ms=speed(2 * w * HIN, V), inner_clear_mm=min(clear_front, clear_end, gap) * 1e3, driver_centre_t_z_mm=[round(G.FACE / 2 * 1e3), round((Z0 + Z1) / 2 * 1e3)],
    driver_clear_mm=min(G.driver_panel_clear(G.FACE / 2)[0] - (w + TP), G.FACE / 2 - G.RC - (T0 + w + TP)) * 1e3,
    fits=fitword(min(clear_front, clear_end, gap), w), build_difficulty_1to5=3,
    note='negative result: two half-area ports must each be ~0.93 m long; their inner ends meet near the sharp corner and the channel partition comes within 4 mm of the motor. Also 58 mm slots at 16:1 aspect add wall friction')
# (6) folded L-shape: wide floor duct (driver raised) + riser against the slanted wall-side panel
h = hcap; w = round(A_REF / h, 3)
d0 = (S - T0 + S - (T0 + w)) / 2 - A_REF / w          # partition position giving the riser the same area
Lgeo = d0 + (S - T0 - w / 2 - d0) / 2 + h / 2 + 0.10   # floor leg + to riser centre + up past the shelf (min 100 mm riser wall)
Vp = A_REF * Lgeo + TP * (w + TP) * d0 + TP * w * 0.3 + TP * h * d0
V = AVAIL - Vp
fb6 = helmholtz_fb([A_REF], [Lgeo], V)
add(layout='6', name='6 folded (L) port: floor duct + riser up the wall-side panel', mouth_face='front face', n_ports=1,
    mouth_w_x_h_mm=[round(w * 1e3), round(h * 1e3)], area_m2=A_REF, length_m=Lgeo, port_volume_used_L=Vp * 1e3, net_air_L=V * 1e3,
    speed_ms=speed(A_REF, V), inner_clear_mm=None, driver_centre_t_z_mm=[round(G.FACE / 2 * 1e3), round(ZMAX * 1e3)],
    driver_clear_mm=25.0, fits='no', build_difficulty_1to5=4, tunes_hz=round(fb6, 1),
    note='negative result: the shortest fold is already %.2f m on the centre line -> tunes %.1f Hz with %.0f L net; bringing it back to 34 Hz needs more area and leaves < 270 L. Riser has a trapezoid section (angled cuts)' % (Lgeo, fb6, V * 1e3))
# (7) duct along the dividing wall into the sharp corner, hairpin back along the wall-side panel
w = w8; a = w * HIN
Lgeo = (S - T0 - w * (1 + R2)) + w * 1.2 + 0.25      # leg along the dividing wall + 135 deg turn + min return leg
Vp = a * Lgeo + TP * HIN * (Lgeo - 0.1)
V = AVAIL - Vp; fb7 = helmholtz_fb([a], [Lgeo], V)
add(layout='7', name='7 duct along the dividing wall, hairpin in the sharp corner', mouth_face='front face', n_ports=1,
    mouth_w_x_h_mm=[round(w * 1e3), round(HIN * 1e3)], area_m2=a, length_m=Lgeo, port_volume_used_L=Vp * 1e3, net_air_L=V * 1e3,
    speed_ms=speed(a, V), inner_clear_mm=None, driver_centre_t_z_mm=[round(TMAX * 1e3), round((Z0 + Z1) / 2 * 1e3)],
    driver_clear_mm=25.0, fits='no', build_difficulty_1to5=4, tunes_hz=round(fb7, 1),
    note='negative result: reaching the corner makes the port >= %.2f m long -> tunes %.1f Hz; the corner is better used as the pocket the 5a port breathes into' % (Lgeo, fb7))
# (10) round tubes. Typical inner diameters of PVC pipe DN100/150/200/250 (check the pipe actually bought)
def tubes(name, n, idm, od, pos, tc, zc, note=''):
    a = math.pi * idm ** 2 / 4
    L, V = solve_equal([a] * n, lambda L: n * math.pi * (od ** 2 - idm ** 2) / 4 * L)
    if L is None: return nosol('10', name, 'front face', n, idm, idm, n * a, tc, zc, 1, note)
    tfar = max(p[0] for p in pos) + idm / 2
    clear = (S - tfar - L) / R2
    dc = min(math.hypot(p[0] - tc, p[1] - zc) - od / 2 - G.RC for p in pos)
    fit = fitword(clear, idm)
    add(layout='10', name=name, mouth_face='front face', n_ports=n, mouth_w_x_h_mm=[round(idm * 1e3), round(idm * 1e3)],
        area_m2=n * a, length_m=L, port_volume_used_L=(AVAIL - V) * 1e3, net_air_L=V * 1e3, speed_ms=speed(n * a, V),
        inner_clear_mm=clear * 1e3, driver_centre_t_z_mm=[round(tc * 1e3), round(zc * 1e3)], driver_clear_mm=dc * 1e3,
        fits=verdict(fit, dc, 0), build_difficulty_1to5=1, note=note)
zc = (Z0 + Z1) / 2
c1 = T0 + 0.085; 
tubes('10a 2 x 152 mm tubes (DN150), baffle corners at the dividing wall', 2, 0.152, 0.160, [(c1, Z0 + .085), (c1, Z1 - .085)], G.FACE / 2, zc, 'far too little area')
tubes('10b 4 x 152 mm tubes (DN150), two in each corner at the dividing wall', 4, 0.152, 0.160, [(c1, Z0 + .085), (c1, Z0 + .26), (c1, Z1 - .085), (c1, Z1 - .26)], TMAX, zc, 'fits, but only 0.073 m2')
tubes('10c 6 x 152 mm tubes (DN150), three in each corner', 6, 0.152, 0.160, [(c1, Z0 + .085), (c1, Z0 + .26), (c1 + .175, Z0 + .085), (c1, Z1 - .085), (c1, Z1 - .26), (c1 + .175, Z1 - .085)], TMAX, zc, 'area is right but six tubes need 0.8 m each')
tubes('10d 2 x 237 mm tubes (DN250), corners at the dividing wall', 2, 0.237, 0.250, [(T0 + .13, Z0 + .13), (T0 + .13, Z1 - .13)], TMAX, zc, 'round equivalent of layout 2')
tubes('10e 3 x 190 mm tubes (DN200)', 3, 0.190, 0.200, [(T0 + .105, Z0 + .105), (T0 + .105, Z1 - .105), (T0 + .105, Z0 + .32)], TMAX, ZMAX, '')
# ---------------------------------------------------------------- output
def score(c):
    f = {'yes': 0, 'marginal': 1, 'no': 2}[c['fits']]
    if c['speed_ms'] is None: return (3, 0)
    if c['speed_ms'] > 25 and f < 2: f = 1.5
    return (f, c['speed_ms'] + 0.5 * c['build_difficulty_1to5'] + 0.05 * abs(c['net_air_L'] - 300))
CANDS.sort(key=score)
for i, c in enumerate(CANDS): c['rank'] = i + 1
meta = dict(date='2026-12-11', status='MODELLED GEOMETRY + Helmholtz estimate; nothing measured',
            box=dict(outer_L=round(VOL['outer'] * 1e3, 1), gross_internal_L=round(VOL['gross'] * 1e3, 1), driver_L=16.0,
                     bracing_L=round(VOL['bracing'] * 1e3, 1), available_for_air_and_port_L=round(AVAIL * 1e3, 1),
                     panels_mm=dict(walls=18, baffle=36, top=36, bottom=18), internal_height_m=round(HIN, 3)),
            driver=G.DRV, driver_centre_range_mm=dict(t=[round(TMIN * 1e3, 1), round(TMAX * 1e3, 1)], z=[round(ZMIN * 1e3, 1), round(ZMAX * 1e3, 1)]),
            control=dict(recorded_area_m2=A_REF, recorded_length_m=0.650, recorded_speed_ms=[16.6, 17.3], end_correction='1.45 x sqrt(A/pi) per port'),
            fit_rule='inner-mouth edge to nearest panel >= max(100 mm, smaller side of port section) = yes; >= 100 mm = marginal; else no. Driver clearance >= 25 mm.',
            speed_rule='peak m/s at 90 Vrms = 17.0 x 0.1068 / area x (net volume / 300 L)^0.67; recorded range 16.6-17.3 -> +/-2 %; model-to-model +/-20-30 %')
os.makedirs('results', exist_ok=True)
hdr = "%2s %-78s %-9s %-11s %7s %-13s %5s %5s %6s %6s %5s %-8s %s" % ('#', 'layout', 'mouth', 'w x h mm', 'A m2', 'length m', 'used', 'net L', 'm/s', 'clear', 'drv', 'fits', 'build')
lines = [hdr]
for c in CANDS:
    if c['speed_ms'] is None:
        lines.append("%2d %-78s %-9s %-11s %7.4f  no length tunes 34 Hz" % (c['rank'], c['name'][:78], 'front', '%dx %dx%d' % (c['n_ports'], *c['mouth_w_x_h_mm']), c['area_m2'])); continue
    ln = '/'.join('%.2f' % x for x in sorted(set(c['lengths_m']), reverse=True))
    c['pipe_resonance_hz'] = round(C / (2 * max(c['lengths_m'])), 0) if c['lengths_m'] else None
    lines.append("%2d %-78s %-9s %-11s %7.4f %-13s %5.0f %5.0f %6.1f %6s %5.0f %-8s %d" % (
        c['rank'], c['name'][:78], 'end' if c['mouth_face'].startswith('short') else ('both' if '+' in c['mouth_face'] else 'front'),
        '%dx %dx%d' % (c['n_ports'], *c['mouth_w_x_h_mm']), c['area_m2'], ln, c['port_volume_used_L'], c['net_air_L'], c['speed_ms'],
        '-' if c['inner_clear_mm'] is None else '%.0f' % c['inner_clear_mm'], c['driver_clear_mm'], c['fits'], c['build_difficulty_1to5']))
open('results/layouts.txt', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
json.dump(dict(meta=meta, candidates=CANDS), open('results/candidates.json', 'w'), indent=1)
tl = ["\nTRADE: end-face channel (layout 5a family), full height, width varied: area vs length vs net air vs speed"]
for w_, a_, L_, V_, v_, cl in TRADE:
    tl.append("  w %3.0f mm  A %.4f m2: " % (w_ * 1e3, a_) + ("no length tunes 34 Hz (port eats the box)" if L_ is None else "L %.2f m, net %3.0f L, %.1f m/s, inner clearance %3.0f mm%s" % (L_, V_ * 1e3, v_, cl * 1e3, '' if cl >= max(.1, w_) else '  (clearance fails)')))
print('\n'.join(tl)); open('results/layouts.txt', 'a').write('\n'.join(tl) + '\n')
meta_trade = [dict(width_mm=round(w_ * 1e3), area_m2=round(a_, 4), length_m=L_, net_air_L=None if V_ is None else round(V_ * 1e3, 1), speed_ms=None if v_ is None else round(v_, 1)) for w_, a_, L_, V_, v_, cl in TRADE]
d_ = json.load(open('results/candidates.json')); d_['trade_end_face_channel'] = meta_trade; json.dump(d_, open('results/candidates.json', 'w'), indent=1)
print("\nlayout 9 (moving the driver): centre may move t %.0f..%.0f mm (centred %.0f), z %.0f..%.0f mm (centred %.0f)" % (TMIN * 1e3, TMAX * 1e3, G.FACE / 2 * 1e3, ZMIN * 1e3, ZMAX * 1e3, (Z0 + Z1) / 2 * 1e3))
print("  driver centred vertically: floor band free under it %.0f mm (port height after an 18 mm shelf)" % (((Z0 + Z1) / 2 - RK - TP - Z0) * 1e3))
print("  driver at the top: floor band %.0f mm" % ((ZMAX - RK - TP - Z0) * 1e3))
print("  driver at the outer end: strip free at the dividing wall %.0f mm (after an 18 mm partition)" % ((TMAX - RK - TP - T0) * 1e3))
print("  driver at the dividing-wall end: strip free at the outer end of the baffle %.0f mm" % ((INN['Dd'] + INN['d0'] - TMIN - RK - TP) * 1e3))
print("  end-face inner width %.0f mm; channel distance outer end face -> sharp corner %.0f mm" % (END_IN * 1e3, S_CORNER * 1e3))
