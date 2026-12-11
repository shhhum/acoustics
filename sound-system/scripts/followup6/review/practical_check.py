"""Report 43 (practical review of reports 38-41): independent arithmetic. python3 + stdlib only.
Run: python3 practical_check.py > practical_check_out.txt   (also writes practical_check_results.json)
Datasheet values re-read from the web on 2026-12-10 (B&C 12NW100-8 page, B&C ME464 page, B&C DCX464 sheet,
Altec 828B drawing 3D438-03 as redrawn by M. Kay). Nothing is measured."""
import json, math
from math import sqrt, pi, log10, hypot, atan, degrees, cos, sin, radians
R = {}
C = 343.0
def P(*a): print(*a)

# ---------------- datasheet values (verified today) ----------------
OD, BC, CUT, DEPTH, FLANGE, KG, VOL, SD = 0.319, 0.299, 0.281, 0.137, 0.013, 8.2, 2.7, 0.0531
ETA0, RE, QMS_DS, BL_DS = 0.017, 5.1, 3.6, 28.0
ME464 = (0.575, 0.505, 0.460); ME464_KG = 4.75; DCX_OD, DCX_D, DCX_KG = 0.152, 0.078, 3.64
PLY = 0.018
W, H, D = 0.700, 0.420, 0.717
wi, hi, di = W - 2*PLY, H - 2*PLY, D - 2*PLY

P("== 0. CONTROLS (recorded -> reproduced) ==")
ctl = [("LM box gross L (174)", 174, wi*hi*di*1000, 1.0), ("stack m (1.975)", 1.975, 0.975+0.42+0.58, 1e-6),
       ("report 41 cell width mm (323)", 323, (wi-PLY)/2*1000, 0.5), ("report 41 legs m (1.422)", 1.422, sqrt(2*2*0.705*0.717), 0.001),
       ("report 41 ratio 2.34", 2.34, ((wi-PLY)/2*hi)/SD, 0.01), ("Keele 0.70 m 90 deg Hz (403)", 403, 25400/(90*0.70), 1)]
ok = True
for n, rec, got, tol in ctl:
    g = abs(rec-got) <= tol; ok &= g; P(f"  [{'OK' if g else 'FAIL'}] {n}: {got:.4g}")
R['controls_ok'] = ok

P("\n== 1. FACE: what actually fits ==")
P(f"  inside face {wi*1000:.0f} x {hi*1000:.0f} mm; two frames {2*OD*1000:.0f} mm -> {1000*(wi-2*OD):.0f} mm spare width, {1000*(hi-OD):.0f} mm spare height")
cell_w = (wi-PLY)/2
P(f"  cell with 18 mm centre wall {cell_w*1000:.0f} x {hi*1000:.0f} = {cell_w*hi:.4f} m2 (reports 38/39/40 used 0.33 x 0.40 = 0.132 m2: "
  f"{100*(0.132/(cell_w*hi)-1):+.0f} % area, {10*log10(0.132/(cell_w*hi)):+.2f} dB on the area-ratio bound)")
P(f"  0.40 m mouth height vs {hi*1000:.0f} mm inside: does NOT fit with 18 mm ply (needs <= 10 mm top+bottom walls)")
P(f"  centre wall 18 mm sits on the frames: frames need 638 mm + 18 = 656 <= 664 only if the wall is notched/ends at the flange;"
  f" gap between frames if centred: {1000*(wi-2*OD)/3:.1f} mm (three equal gaps) -> an 18 mm wall cannot pass between front-mounted frames")
R['cell_mm'] = [round(cell_w*1000), round(hi*1000)]
# fixed horn: driver must come out the front -> throat >= OD
P(f"  fixed horn, front-removable driver: throat >= {OD*1000:.0f} mm wide, cell {cell_w*1000:.0f}: horizontal flare {1000*(cell_w-OD)/2:.0f} mm per side (none); "
  f"vertical {(hi-OD)/2*1000:.1f} mm per side -> area ratio vs the frame circle {cell_w*hi/(pi*OD**2/4):.2f}")
P(f"  bolt-on insert covering the flange: throat = cut-out {CUT*1000:.0f}; flare {1000*(cell_w-CUT)/2:.0f} mm per side horiz, {1000*(hi-CUT)/2:.1f} vertical")

P("\n== 2. PORTS on the present FLAT baffle (pre-existing problem) ==")
def corner_circle(cx, cy, r, x0, y0):
    # largest circle tangent to walls x=x0? (corner at (0,y0) with walls x=0 and y=y0) and to circle (cx,cy,r)
    # centre (rho, y0-rho): (cx-rho)^2+(y0-cy-rho)^2=(r+rho)^2
    a, b = cx, y0-cy
    # rho^2 - 2(a+b+r) rho + a^2+b^2-r^2 = 0
    s = a+b+r; q = a*a+b*b-r*r
    return s - sqrt(s*s-q)
gap = (wi-2*OD)/3
for name, top_gap in (("drivers hard against the top (mounted high)", 0.0), ("drivers centred", (hi-OD)/2)):
    cx = gap + OD/2 if False else (wi-2*OD)/2/2 + OD/2   # 6.5 mm to the wall as report 41
    cx = 0.0065 + OD/2; cy = top_gap + OD/2
    rho = corner_circle(cx, cy, OD/2, 0, hi)
    strip = hi - OD - top_gap
    P(f"  {name}: bottom strip {strip*1000:.0f} mm; largest round port in a bottom corner (touching frame + 2 walls, no flange) {2*rho*1000:.0f} mm dia")
    R['port_corner_dia_mm_'+('high' if top_gap==0 else 'centred')] = round(2*rho*1000)
P("  -> 2 x 100 mm round ports (report 19) fit only with ZERO margin when the drivers are hard against the top; 2 x 140 mm (report 39) never fit on the front.")
P("     A slot 664 x 45 mm + 18 mm shelf = 63 mm uses the 65 mm strip exactly (report 41's 'today' layout).")
# report 39's 0.33 x 0.28 mouth with a 0.10 m strip
P(f"  report 39 '0.33 x 0.28 m mouth leaves a 0.10 m strip': inside height {hi*1000:.0f} - 280 = {1000*(hi-0.28):.0f} mm in total; mouth concentric with a driver whose "
  f"frame must stay inside the box -> largest single strip {1000*(hi-0.28-(OD-0.28)/2):.1f} mm. Not enough for 140 mm ports; 280 < 281 cut-out = no vertical flare; "
  f"driver (319) cannot pass a 280 mm opening.")

P("\n== 3. STACK HEIGHT and the cone-to-horn spacing ==")
sub, lm, hb = 0.975, 0.420, 0.580
P(f"  stack {sub+lm+hb:.3f} m: {1000*(2.0-sub-lm-hb):.0f} mm under 2.00 m. Feet/pads/strap brackets between three boxes must fit in that 25 mm.")
cone_max = sub + lm - PLY - OD/2; cone_mid = sub + lm/2
horn_c_model = 1.71
horn_min = sub + lm + PLY + ME464[1]/2
horn_min_rake = sub + lm + PLY + ME464[1]*cos(radians(10))/2
P(f"  highest possible 12-inch centre {cone_max:.4f} m (frame against the top panel); box centre {cone_mid:.3f} m")
P(f"  horn centre used by the models {horn_c_model} m; lowest possible {horn_min:.4f} m (upright) / {horn_min_rake:.4f} m (raked 10 deg)")
for hn, hc in (("model 1.71", horn_c_model), ("lowest, raked", horn_min_rake)):
    P(f"    horn at {hn}: spacing cones-high {hc-cone_max:.3f} m, mouth/cone centred {hc-cone_mid:.3f} m (difference {1000*(cone_max-cone_mid):.1f} mm)")
R['spacing_high_m'] = [round(horn_c_model-cone_max, 3), round(horn_min_rake-cone_max, 3)]
R['spacing_centred_m'] = [round(horn_c_model-cone_mid, 3), round(horn_min_rake-cone_mid, 3)]
P("  -> the recorded 'as built 0.41 m' needs the cone centre at 1.30 m = 95 mm below the box top; the frame radius + panel is 177.5 mm. 0.41 m is NOT buildable.")
def lr4_dip(f, fc, d, dist, ear, hc=1.71, ref=(3.0, 0.9)):
    g = lambda Dd, h: hypot(Dd, hc-d-h) - hypot(Dd, hc-h)
    dp = g(dist, ear) - g(*ref)
    q = (f/fc)**4
    re = 1/(1+q)*cos(2*pi*f*dp/C) + q/(1+q); im = -1/(1+q)*sin(2*pi*f*dp/C)
    return 20*log10(hypot(re, im))
P("  LR4 crossover dip at the crossover frequency, lying listener (ear 0.3 m) at 1.5 m, aligned at 3 m / 0.9 m  [control: 0.41 m -> -1.9 / -3.2 dB]")
dips = {}
for d in (0.41, 0.447, 0.4925, 0.525):
    a, b = lr4_dip(400, 400, d, 1.5, 0.3), lr4_dip(500, 500, d, 1.5, 0.3)
    dips[d] = (round(a, 2), round(b, 2)); P(f"    spacing {d:.4f} m: {a:+.2f} dB at 400 Hz, {b:+.2f} dB at 500 Hz")
R['lr4_dip_lying'] = {str(k): v for k, v in dips.items()}
P(f"  -> honest cost of centring the mouth: {dips[0.525][0]-dips[0.4925][0]:+.2f} dB at 400 Hz (0.4925 -> 0.525 m), not the -1.4 dB of report 40 (0.41 -> 0.525).")

P("\n== 4. VOLUME ==")
gross = wi*hi*di*1000
need = 110 + 2*VOL + 6 + 4
P(f"  gross {gross:.1f} L; needed for 110 L net {need:.1f} L (bracing 6, port 4 guessed) -> slack {gross-need:.1f} L (report 41: 48; report 39: 42; report 24: ~50; report 31: 64)")
def frustum(a1, a2, L): return L/3*(a1+a2+sqrt(a1*a2))
for L in (0.10, 0.15, 0.20, 0.30):
    air = 2*frustum(pi*CUT**2/4, cell_w*hi, L)*1000
    slab = wi*hi*L*1000
    P(f"  horn {L*1000:.0f} mm: air in both horns {air:.1f} L; whole slab (bolt-on insert) {slab:.1f} L -> slack left {gross-need-slab:+.1f} L (insert) / {gross-need-air-2*0.012*(2*(cell_w+hi))*L*1000:+.1f} L (fixed, 12 mm walls)")
P(f"  deepest bolt-on insert inside the slack: {(gross-need)/(wi*hi*1000)*1000:.0f} mm (report 41: about 170 mm). With slack 38 L: {38/(wi*hi*1000)*1000:.0f} mm.")
R['slack_L'] = round(gross-need, 1)

P("\n== 5. ME464 in the 0.58 m box ==")
hmouth = ME464[1]*cos(radians(10)); rise = ME464[2]*sin(radians(10))
P(f"  raked 10 deg: mouth projects {hmouth*1000:.0f} mm; throat end shifts {rise*1000:.0f} mm, driver {DCX_OD*1000:.0f} dia stays inside the mouth envelope: {rise+DCX_OD/2 < hmouth/2}")
P(f"  box inside height {1000*(hb-2*PLY):.0f} mm -> {1000*(hb-2*PLY-hmouth):.0f} mm spare (report 41: 'can give about 30 mm' after 15 mm for the flange: consistent)")
P(f"  horn depth {ME464[2]*1000:.0f} + driver {DCX_D*1000:.0f} = {1000*(ME464[2]+DCX_D):.0f} mm in a {1000*(D-2*PLY):.0f} mm deep box: {1000*(D-2*PLY-ME464[2]-DCX_D):.0f} mm for connectors")

P("\n== 6. ALTEC 828 from the drawing ==")
inch = 0.0254
mw, mh = 28.5*inch, 20.375*inch
depth = 14.625*inch*cos(radians(14))
r = 13.25/2; hw = 4.0
throat_in2 = 2*(hw*sqrt(r*r-hw*hw) + r*r*math.asin(hw/r))
P(f"  mouth {mw*1000:.0f} x {mh*1000:.0f} mm = {mw*mh:.3f} m2; horn floor 14-5/8 in at 14 deg -> depth {depth*1000:.0f} mm; throat (13-1/4 in hole cut to 8 in wide) {throat_in2*6.4516:.0f} cm2")
P(f"  mouth / cone (855 cm2 typical 15-inch) {mw*mh/0.0855:.2f}; mouth / throat {mw*mh/(throat_in2*6.4516e-4):.2f}; cabinet 30 x 42 x 24 in = {30*inch*1000:.0f} x {42*inch*1000:.0f} x {24*inch*1000:.0f} mm")
P(f"  report 38: 0.724 x 0.518, 0.375 m2, 0.36 m, 640 cm2, 4.4 / 5.9 -> CONFIRMED. Report 41: 0.36 m2 / 4.2 [memory] -> use report 38. Report 39: '0.4-0.6 m deep, 0.4 m2' -> depth is 0.36 m.")
R['altec'] = dict(mouth_m2=round(mw*mh, 3), depth_m=round(depth, 3), throat_cm2=round(throat_in2*6.4516), ratio_cone=round(mw*mh/0.0855, 2))
P(f"  ours: {2*cell_w*hi:.3f} m2 for two cones -> ratio {cell_w*hi/SD:.2f}; bound {10*log10(cell_w*hi/SD):+.1f} dB")

P("\n== 7. The 2.26 V vs 2.83 V finding (report 39 s.5), from the datasheet efficiency alone ==")
s1w = 112.1 + 10*log10(ETA0)          # half space, 1 W real into Re-referenced power, 1 m
v1 = sqrt(1*RE); s283 = s1w + 20*log10(2.83/v1)
P(f"  eta0 1.7 % -> {s1w:.1f} dB for 1 W; 1 W into Re 5.1 ohm = {v1:.3f} V; at 2.83 V: {s283:.1f} dB (B&C states 96 dB). Recorded single-driver peak 94.6 dB = the 1 W / 2.26 V figure.")
P(f"  -> CONFIRMED independently: curves labelled 'per 2.83 V' are {20*log10(2.83/v1):.2f} dB low. Voltage-limited margin +1.4 -> about {1.4+20*log10(2.83/v1):+.1f} dB (if the demand side is unchanged).")
R['v_offset_dB'] = round(20*log10(2.83/v1), 2)
P(f"  datasheet Bl {BL_DS} T.m, Qms {QMS_DS}; report 38 used Bl 29.1 (derived) and Qms 7 (assumed): Qes {2*pi*42*0.119*RE/BL_DS**2:.3f} (DS 0.21) vs {2*pi*42*0.119*RE/29.1**2:.3f}")

P("\n== 8. COST AND WEIGHT arithmetic ==")
for L, a_k, a_s, h in ((100, 0.32, 0.42, (5, 8)), (300, 1.03, 1.42, (8, 12))):
    lo = a_k*45 + h[0]*40; hi_ = a_s*75 + h[1]*60
    P(f"  horn {L} mm: {lo:.0f}-{hi_:.0f} EUR (report 41: {'220-520' if L==100 else '380-860'}); 12 mm birch {a_k*0.012*680:.1f} kg (wedges kept)")
P(f"  share of EUR 1.84k: {220/1840*100:.0f}-{860/1840*100:.0f} %")
P("  not in report 41's cost: mouth guard (0.25 m2 hex sheet + frame, per top), gasket, T-nuts, paint, second ply sheet minimum order, a measurement microphone.")
horn_box_ply = 2*(W*hb + W*D + hb*D) - ME464[0]*ME464[1]
P(f"  horn box: {horn_box_ply:.2f} m2 x 18 mm = {horn_box_ply*PLY*680:.0f} kg + horn {ME464_KG} + driver {DCX_KG} = {horn_box_ply*PLY*680+ME464_KG+DCX_KG:.0f} kg (report 41: 35 kg)")
lm_ply = 2*(W*H + W*D + H*D)
P(f"  low-mid box: {lm_ply:.2f} m2 -> {lm_ply*PLY*680:.1f} kg + drivers {2*KG} + braces 4 = {lm_ply*PLY*680+2*KG+4:.0f} kg (report 41: 46 kg)")

P("\n== 9. TRIANGULAR BASE ==")
A = 2*0.705*0.717; leg = sqrt(2*A); face = leg*sqrt(2); dep = leg/sqrt(2)
P(f"  footprint {A:.3f} m2 -> legs {leg:.3f}, face {face:.3f}, depth on diagonal {dep:.3f} m (owner: 1.42 / 2.0 / 1.0) CONFIRMED")
P(f"  LM box 0.70 wide toed 45 deg: rear at {W/2:.3f} m, front at {W/2+D:.3f} -> overhang {1000*(W/2+D-dep):.0f} mm")
for off in (0.0, 0.05, 0.10):
    P(f"  stand-off {off*1000:.0f} mm from both walls: face at {dep+off*sqrt(2):.3f} m on the diagonal, reaches {leg+off*(1+sqrt(2)) if False else leg+off:.3f}+ m along each wall")
tri_in_leg = 1.335; P(f"  undivided first mode c/(2a) = {C/2/tri_in_leg:.0f} Hz (a = {tri_in_leg} m); half: {C/2/0.926:.0f} Hz")
P(f"  sheet check: leg panel {leg*1000:.0f} x 975 mm and half-face {dep*1000:.0f} x 975 mm both cut from 2440 x 1220 sheets")
P(f"  sideways horn (s.7): mouth {face:.2f} x {hi:.3f} = {face*hi:.2f} m2, ratio {face*hi/(2*SD):.1f}; mouth aspect {face/hi:.1f}:1; "
  f"side-to-side cross mode of a 2.0 m mouth {C/2/face:.0f} Hz (in band), report 41 quoted only the 447 Hz floor-roof mode")

P("\n== 10. CHEAPER ROUTES to the same headroom ==")
P(f"  third 12-inch in one row: 3 x 319 = {3*319} mm > {wi*1000:.0f} mm: does not fit. Second row: box >= {2*OD+2*PLY+0.02:.3f} m tall -> stack {sub+2*OD+2*PLY+0.02+hb:.3f} m (> 2.00)")
P(f"  one 15-inch (frame 387-393 mm) in a {hi*1000:.0f} mm inside height: does not fit either; and report 19: one woofer is 2-3 dB short")
P(f"  sub crossover 100 -> 120 Hz: +1.2 dB (report 25), no woodwork. 2.83 V correction: +{20*log10(2.83/v1):.1f} dB already in hand. 4-point: about 4 dB less demand per top.")
P(f"  box 30 mm taller (0.42 -> 0.445 m, stack 2.000): nothing gained acoustically; no margin for pads.")
json.dump(R, open(__file__.replace('.py', '_results.json'), 'w'), indent=1)
