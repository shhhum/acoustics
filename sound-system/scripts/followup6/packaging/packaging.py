#!/usr/bin/env python3
"""Packaging and practical limits of a waveguide/horn on the 2 x 12NW100 low-mid box,
and an independent check of the triangular corner sub base.

Report: reports/41-lowmid-waveguide-packaging-limits.md (2026-12-10).
Run:   python3 packaging.py > packaging_output.txt   (also writes packaging_results.json)
Pure geometry/arithmetic. Nothing here is a measurement. No acoustic simulation: the
"gain bound" printed is the area-ratio bound of a travelling-wave horn, an upper limit only.
"""
import json, math
import numpy as np

C = 343.0          # m/s
T = 0.018          # ply thickness, m
RHO_PLY = 680.0    # kg/m3, same value as reports 13 and 25
R = {}             # results for json

def sec(t): print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

# ----------------------------------------------------------------------------- data
# B&C 12NW100-8 datasheet (bcspeakers.com product page, read 2026-12-10)
DRV = dict(od=0.319, bolt_circle=0.299, cutout=0.281, depth=0.137, flange=0.013,
           mass=8.2, vol=0.0027, Sd=0.0531, xmax=0.009)
# Low-mid box now
W, H, D = 0.70, 0.42, 0.717
SUB_H, HORN_H, LIMIT, SOFFIT = 0.975, 0.58, 2.00, 2.13
V_NET = 0.110
SUBBOX = (0.705, 0.717, 0.975)

# ----------------------------------------------------------------------------- 0. controls
sec("0. CONTROLS (recorded number -> reproduced here)")
ctrl = []
def control(name, recorded, got, tol, unit=""):
    ok = abs(got - recorded) <= tol
    ctrl.append(dict(name=name, recorded=recorded, reproduced=round(got, 4), tol=tol, ok=bool(ok)))
    print(f"  [{'OK ' if ok else 'FAIL'}] {name}: recorded {recorded} {unit}, reproduced {got:.4g} {unit} (tol {tol})")

Wi, Hi, Di = W - 2*T, H - 2*T, D - 2*T
gross = Wi*Hi*Di
control("low-mid box gross internal volume (report 25: 'about 174 L')", 174, gross*1e3, 1.0, "L")
control("stack height 0.975+0.42+0.58 (task brief)", 1.975, SUB_H+H+HORN_H, 0.0005, "m")
# report 13: sub 705x717x975, 18 mm ply, 2x18 mm top and baffle -> 408 L gross internal
sw, sd, sh = SUBBOX
sub_gross = (sw-2*T)*(sd-T-2*T)*(sh-T-2*T)
control("sub box gross internal (report 13: 408 L)", 408, sub_gross*1e3, 1.0, "L")
# Addendum 4 corrections: 0.70 x 0.72 top toed in 45 deg, rear corners on the walls
t_back = 0.70/2; t_front = t_back + 0.72
control("top acoustic centre to each wall (Add. 4: 0.76 m)", 0.76, t_front/math.sqrt(2), 0.005, "m")
control("square needed in the corner (Add. 4: 1.0 m)", 1.0, (t_front+0.35)/math.sqrt(2), 0.01, "m")
control("overhang over a square-on 0.705 m sub (Add. 4: 0.30 m)", 0.30, (t_front+0.35)/math.sqrt(2)-0.705, 0.005, "m")
# Addendum 4 negative results: 100 Hz mouth needs 0.47 m2 in half space (circumference = wavelength)
def mouth_area(f, space=2.0):   # space: 1 full, 2 half, 4 quarter, 8 eighth
    lam = C/f
    return lam**2/(4*math.pi)/space
control("mouth for 100 Hz, half space (Add. 4: 0.47 m2)", 0.47, mouth_area(100, 2), 0.005, "m2")
# report 27 / 31: Keele rule, 0.70 m mouth holds 90 deg above 403 Hz
keele = 1e6/(90*(0.70/0.0254))
control("Keele: 0.70 m mouth holds 90 deg above (report 27/31: 403 Hz)", 403, keele, 1.0, "Hz")
# report 27 front-chamber volumes (0.62 m wide chamber; height 0.35 m inferred from 13 L / 60 mm)
for dep, rec in ((0.06, 13), (0.10, 21), (0.15, 32), (0.30, 63)):
    control(f"report 27 volume lost, {int(dep*1e3)} mm recess/flare as a 0.62x0.35 m slab", rec, 0.62*0.35*dep*1e3, 2.2, "L")
R["controls"] = ctrl
print("  ALL CONTROLS OK" if all(c["ok"] for c in ctrl) else "  *** A CONTROL FAILED ***")

# ----------------------------------------------------------------------------- 1. face fit
sec("1. WHAT FITS ON THE 0.70 x 0.42 m FACE")
print(f"  internal face {Wi*1e3:.0f} x {Hi*1e3:.0f} mm = {Wi*Hi:.4f} m2 (external {W*H:.3f} m2)")
print(f"  12NW100 [datasheet]: OD {DRV['od']*1e3:.0f}, bolt circle {DRV['bolt_circle']*1e3:.0f}, cut-out {DRV['cutout']*1e3:.0f}, "
      f"depth {DRV['depth']*1e3:.0f}, flange {DRV['flange']*1e3:.0f} mm, {DRV['mass']} kg, Sd {DRV['Sd']*1e4:.0f} cm2")
side_spare = (Wi - 2*DRV['od'])
print(f"  two frames side by side: 2 x {DRV['od']*1e3:.0f} = {2*DRV['od']*1e3:.0f} mm in {Wi*1e3:.0f} mm -> {side_spare*1e3:.0f} mm spare in total")
print(f"     e.g. {side_spare/4*1e3:.1f} mm to each side wall and {side_spare/2*1e3:.1f} mm between the frames")
print(f"  height: {Hi*1e3:.0f} - {DRV['od']*1e3:.0f} = {(Hi-DRV['od'])*1e3:.0f} mm spare (today used by the port slot under the drivers)")
cell_w_nodiv = Wi/2; cell_w_div = (Wi - T)/2
print(f"  per-driver horn cell at the mouth: {cell_w_nodiv*1e3:.0f} x {Hi*1e3:.0f} mm without a centre wall, "
      f"{cell_w_div*1e3:.0f} x {Hi*1e3:.0f} mm with an 18 mm centre wall")
throat_circle = math.pi*(DRV['cutout']/2)**2
print(f"  throat = cut-out circle {throat_circle:.4f} m2; cone area Sd {DRV['Sd']:.4f} m2")
R["face"] = dict(Wi=Wi, Hi=Hi, spare_width_mm=side_spare*1e3, cell_w_div=cell_w_div, cell_w_nodiv=cell_w_nodiv)

# ----------------------------------------------------------------------------- 2. horn depth options
sec("2. SMALL WAVEGUIDE PER DRIVER, DEPTH 0.10-0.30 m (one variable: horn depth)")
# overhead that the 110 L net must carry
V_drv = 2*DRV['vol']
V_brace = 0.006      # guess: about 4 kg of ply braces in this box
def port(fb, vb, sv):
    leff = C**2*sv/(4*math.pi**2*fb**2*vb)
    a = math.sqrt(sv/math.pi)
    lphys = leff - 1.46*a          # one flanged end + one free end (0.85a + 0.61a)
    return leff, lphys
print("  reflex port for Fb 52 Hz in 110 L (Helmholtz, end correction 1.46 x equivalent radius):")
ports = {}
for name, sv in (("2 x 100 mm round (report 19's size)", 2*math.pi*0.05**2), ("slot 664 x 45 mm (under the drivers)", 0.664*0.045),
                 ("slot 664 x 30 mm", 0.664*0.030), ("2 x side slot 300 x 40 mm", 2*0.3*0.04)):
    le, lp = port(52, V_NET, sv)
    ports[name] = dict(area=sv, leff=le, lphys=lp, vol=sv*max(lp, 0))
    print(f"     {name:38s} area {sv*1e4:5.0f} cm2  physical length {lp*1e3:5.0f} mm  volume {sv*max(lp,0)*1e3:4.1f} L")
V_port = 0.004       # allowance used below (L): port air + its walls
need_gross = V_NET + V_drv + V_brace + V_port
print(f"  gross internal needed for 110 L net: 110 + {V_drv*1e3:.1f} (drivers) + {V_brace*1e3:.0f} (bracing, guess) + {V_port*1e3:.0f} (port, guess) = {need_gross*1e3:.1f} L")
print(f"  gross internal today {gross*1e3:.1f} L -> slack {1e3*(gross-need_gross):.1f} L (unassigned in reports 23/25)")
R["volume_budget"] = dict(gross_L=gross*1e3, need_gross_L=need_gross*1e3, slack_L=(gross-need_gross)*1e3)

def frustum(a1, a2, L): return L/3*(a1 + a2 + math.sqrt(a1*a2))
rows = []
print()
print("  L = horn depth. 'wedges kept' = the space between the horn walls and the box walls stays part of the")
print("  box (fixed horn, like the Altec). 'slab lost' = bolt-on horn insert in front of a flat sealed baffle.")
print("  gain bound = 10*log10(mouth area / cone area): the most a travelling-wave horn of this area ratio can add")
print("  on axis; it is only approached above about the quarter-wave frequency c/(4L) AND the mouth frequency.")
hdr = "  L mm | side/top wall angle | area ratio | gain bound | c/4L Hz | flare fc Hz | horn air L | ply m2 / kg | depth needed: wedges kept / slab lost | growth mm"
print(hdr)
mouth_cell = cell_w_div*Hi
ratio = mouth_cell/DRV['Sd']
f_mouth_cell_half = C/math.sqrt(8*math.pi*mouth_cell)        # half-space mouth rule, one cell
f_mouth_pair_half = C/math.sqrt(8*math.pi*2*mouth_cell)      # both cells acting as one mouth
for L in (0.10, 0.15, 0.20, 0.25, 0.30):
    ang_side = math.degrees(math.atan((cell_w_div/2 - DRV['cutout']/2)/L))
    ang_top = math.degrees(math.atan((Hi/2 - DRV['cutout']/2)/L))
    v_air = 2*frustum(throat_circle, mouth_cell, L)
    # horn walls: 4 trapezoids per cell, 12 mm ply
    per_t, per_m = 4*DRV['cutout'], 2*(cell_w_div+Hi)
    slant = math.hypot(L, (Hi/2-DRV['cutout']/2))
    a_walls = 2*(per_t+per_m)/2*slant + Hi*L          # two cells + centre divider
    v_walls = a_walls*0.012
    m_walls = v_walls*RHO_PLY
    fc_flare = math.log(mouth_cell/DRV['Sd'])/L*C/(4*math.pi)   # exponential horn of the same ratio and length
    # depth needed
    Di_wedge = (need_gross + v_air + v_walls)/(Wi*Hi)
    Di_slab = need_gross/(Wi*Hi) + L + T                       # extra inner baffle
    D_wedge, D_slab = Di_wedge + 2*T, Di_slab + 2*T
    rows.append(dict(L_mm=L*1e3, side_angle=ang_side, top_angle=ang_top, area_ratio=ratio, gain_bound_dB=10*math.log10(ratio),
                     quarter_wave_Hz=C/(4*L), flare_fc_Hz=fc_flare, horn_air_L=v_air*1e3, ply_m2=a_walls, ply_kg=m_walls,
                     depth_wedge_m=D_wedge, depth_slab_m=D_slab, growth_wedge_mm=(D_wedge-D)*1e3, growth_slab_mm=(D_slab-D)*1e3))
    print(f"  {L*1e3:4.0f} | {ang_side:4.1f} / {ang_top:4.1f} deg      | {ratio:4.2f}       | +{10*math.log10(ratio):.1f} dB    | {C/(4*L):5.0f}   | {fc_flare:5.0f}       |"
          f" {v_air*1e3:5.1f}      | {a_walls:.2f} / {m_walls:4.1f} | {D_wedge:.3f} / {D_slab:.3f} m                    | {(D_wedge-D)*1e3:+5.0f} / {(D_slab-D)*1e3:+5.0f}")
print(f"  mouth rule (circumference = wavelength, half space): one cell {mouth_cell:.3f} m2 -> {f_mouth_cell_half:.0f} Hz; both cells together {2*mouth_cell:.3f} m2 -> {f_mouth_pair_half:.0f} Hz")
print(f"  horizontal flare available per side: ({cell_w_div*1e3:.0f} - {DRV['cutout']*1e3:.0f})/2 = {(cell_w_div-DRV['cutout'])/2*1e3:.0f} mm; vertical: {(Hi-DRV['cutout'])/2*1e3:.0f} mm")
print(f"  to pull the driver out through the throat the opening must pass the {DRV['od']*1e3:.0f} mm frame: cell is {cell_w_div*1e3:.0f} mm wide -> {(cell_w_div-DRV['od'])*1e3:.0f} mm total side clearance, no horizontal flare at all")
R["horn_options"] = rows
R["mouth_rule_Hz"] = dict(one_cell=f_mouth_cell_half, pair=f_mouth_pair_half)

# shared-mouth and V-front variants (geometry only)
sec("2b. VARIANTS IN THE SAME FACE (geometry only, not simulated)")
shared = Wi*Hi
print(f"  one shared mouth, no centre wall: {shared:.3f} m2 / (2 Sd = {2*DRV['Sd']:.4f}) = ratio {shared/(2*DRV['Sd']):.2f} -> bound +{10*math.log10(shared/(2*DRV['Sd'])):.1f} dB")
slot_w = 0.20
wall_len = DRV['od'] + 0.02
half = (Wi - slot_w)/2
ang = math.degrees(math.asin(half/wall_len)); depth_v = wall_len*math.cos(math.radians(ang))
v_front = (slot_w+Wi)/2*depth_v*Hi
print(f"  V-front (each 12\" on one wall of a wedge, slot throat {slot_w*1e3:.0f} mm): wall half-angle {ang:.0f} deg, wedge depth {depth_v*1e3:.0f} mm,")
print(f"     throat {slot_w*Hi:.3f} m2 (compression {2*DRV['Sd']/(slot_w*Hi):.2f}:1), mouth {shared:.3f} m2, ratio {shared/(slot_w*Hi):.2f} -> bound +{10*math.log10(shared/(slot_w*Hi)):.1f} dB, air in the wedge {v_front*1e3:.0f} L")
print(f"     path difference across the wedge about {wall_len*1e3:.0f} mm = half a wavelength at {C/(2*wall_len):.0f} Hz (so usable only to roughly half of that)")
# sealed alternative frees volume
need_sealed = 0.080 + V_drv + V_brace
print(f"  sealed 80 L alternative (report 19): needs {need_sealed*1e3:.0f} L gross -> frees {1e3*(gross-need_sealed):.0f} L for a horn, no port needed")
R["variants"] = dict(shared_ratio=shared/(2*DRV['Sd']), vfront_depth_mm=depth_v*1e3, vfront_ratio=shared/(slot_w*Hi), sealed_free_L=1e3*(gross-need_sealed))

# ----------------------------------------------------------------------------- 3. real Altec
sec("3. THE 'REAL ALTEC' ALTERNATIVE: A HORN THAT LOADS TO 150-200 Hz")
print("  mouth area by the circumference = wavelength rule:")
for f in (100, 150, 200, 250):
    print(f"     {f} Hz: full space {mouth_area(f,1):.3f}  half space {mouth_area(f,2):.3f}  quarter space {mouth_area(f,4):.3f} m2")
print(f"  face available now: internal {Wi*Hi:.3f} m2 -> meets the half-space rule down to {C/math.sqrt(8*math.pi*Wi*Hi):.0f} Hz. The mouth is NOT the limit.")
print("  the limit is the area ratio (two 12-inch cones are already 42 % of the face) and the length:")
alt_mouth, alt_sd = 0.36, 0.0855
print(f"  Altec 828 [from memory, +-20 %]: mouth about {alt_mouth} m2 for one 15-inch (Sd {alt_sd} m2): ratio {alt_mouth/alt_sd:.1f} -> bound +{10*math.log10(alt_mouth/alt_sd):.1f} dB")
altec = []
for ratio_t in (2.40, 3.0, 4.0, 4.2):
    Sm = ratio_t*2*DRV['Sd']
    h_int = Sm/Wi; h_box = h_int + 2*T
    stack = SUB_H + h_box + HORN_H
    for fc in (150, 200):
        Lh = math.log(ratio_t)/(4*math.pi*fc/C)
        altec.append(dict(ratio=ratio_t, mouth_m2=Sm, box_h=h_box, stack=stack, fc=fc, L_exp=Lh, L_quarter=C/(4*fc)))
    print(f"     ratio {ratio_t:.1f}: mouth {Sm:.3f} m2 = {Wi*1e3:.0f} x {h_int*1e3:.0f} mm -> box {h_box:.3f} m tall -> stack {stack:.3f} m "
          f"({(stack-LIMIT)*1e3:+.0f} mm vs 2.00, {(stack-SOFFIT)*1e3:+.0f} mm vs soffit); exp. horn length {math.log(ratio_t)/(4*math.pi*150/C)*1e3:.0f} mm (150 Hz) / "
          f"{math.log(ratio_t)/(4*math.pi*200/C)*1e3:.0f} mm (200 Hz); quarter wave {C/600*1e3:.0f} / {C/800*1e3:.0f} mm")
R["altec"] = altec
print("  what would have to give for ratio 4 (box 0.68 m tall, +0.256 m):")
dh = (4.0*2*DRV['Sd']/Wi + 2*T) - H
new_sub_h = SUB_H - (dh - (LIMIT - 1.975))
lost = (sw-2*T)*(sd-3*T)*(SUB_H-new_sub_h)
print(f"     (a) sub height {SUB_H:.3f} -> {new_sub_h:.3f} m: loses {lost*1e3:.0f} L of {sub_gross*1e3:.0f} L gross per box ({lost/sub_gross*100:.0f} %) unless the footprint grows by x{SUB_H/new_sub_h:.2f}")
print(f"     (b) or the 2.00 m limit: stack {SUB_H+H+dh+HORN_H:.3f} m is above even the 2.13 m soffit")
mouth_v = 0.505*math.cos(math.radians(10))
print(f"     (c) or the horn box: the ME464 mouth raked 10 deg is {mouth_v*1e3:.0f} mm tall; + 2 x 18 mm ply = {mouth_v*1e3+36:.0f} mm, so the 0.58 m box can give")
print(f"         at most about {(HORN_H-(mouth_v+0.036+0.015))*1e3:.0f} mm (15 mm kept for the flange and the raked baffle) - not 256 mm")
R["altec_give"] = dict(extra_height_m=dh, new_sub_h=new_sub_h, sub_loss_L=lost*1e3)

# ----------------------------------------------------------------------------- 5. triangular base
sec("5. TRIANGULAR-PRISM SUB BASE: INDEPENDENT ARITHMETIC CHECK")
A_pair = 2*sw*sd
leg = math.sqrt(2*A_pair); face = leg*math.sqrt(2); proj = leg/math.sqrt(2)
print(f"  two boxes {sw} x {sd}: footprint {A_pair:.4f} m2, outer volume {A_pair*sh:.4f} m3")
print(f"  right-isosceles triangle of the same area: legs {leg:.4f} m (claimed 1.42), front face {face:.4f} m (claimed 2.0), depth on the diagonal {proj:.4f} m (claimed 1.0)")
print(f"  each half: legs {proj:.4f} m, wall side {leg:.4f} m, area {A_pair/2:.4f} m2, outer volume {A_pair/2*sh:.4f} m3 (one box: {sw*sd*sh:.4f})")
# rectangular pair side by side, turned 45 deg, back corners on the walls
pw = 2*sw
t_b = pw/2; t_f = t_b + sd
x_wall = (t_f + pw/2)/math.sqrt(2)
hull = 0.5*pw*t_b + pw*sd
print(f"  rectangular pair side by side turned 45 deg: back at {t_b:.3f} m, front at {t_f:.3f} m on the diagonal (claimed about 1.42);")
print(f"     reaches {x_wall:.3f} m along each wall; floor taken incl. the dead triangle behind {hull:.3f} m2 (dead {0.5*pw*t_b:.3f} m2)")
print(f"  triangle: {leg:.3f} m along each wall, {A_pair:.3f} m2, no dead space -> saves {hull-A_pair:.3f} m2 and {t_f-proj:.3f} m of projection per corner")
ROOM_W, ROOM_D = 6.24, 5.81
print(f"  room: front wall free between the two triangles {ROOM_W-2*leg:.2f} m (Addendum 5 corner-pair layout: 2.82 m); recess 1.94 m wide is clear by {(ROOM_W-1.94)/2-leg:.2f} m each side;")
print(f"     side-wall openings start 2.91 m from the front wall: clear by {2.91-leg:.2f} m; floor for two corners {2*A_pair:.2f} m2 (Addendum 5: about 2.4 m2)")
for gap in (0.05, 0.10):
    print(f"  if the prism must stand {gap*1e3:.0f} mm off both walls (report 13 kept 100 mm to the rockwool): front face at {proj+gap*math.sqrt(2):.3f} m on the diagonal, reaches {leg+gap:.3f} m along each wall... ")
tip = 0.15
print(f"  cutting the two sharp wall-end tips back by {tip*1e3:.0f} mm (square to the wall) costs {tip*tip/2*sh*1e3:.0f} L outer each and shortens the wall run to {leg-tip:.2f} m")
R["triangle"] = dict(leg=leg, face=face, proj=proj, area=A_pair, pair45_front=t_f, pair45_wall=x_wall, pair45_hull=hull,
                     front_wall_free=ROOM_W-2*leg)

# net volume of a half vs the rectangular box (18 mm ply, double baffle, double top - as report 13)
def tri_inner_leg(Lo, d_face, d_split, d_hyp): return Lo - d_face - d_split - d_hyp*math.sqrt(2)
a_half = tri_inner_leg(proj, 2*T, T, T)
h_in = sh - 3*T
v_half = 0.5*a_half**2*h_in
a_full = leg - T - T - 2*T*math.sqrt(2)      # undivided triangle: legs are the wall sides, hyp is the double baffle
print(f"  half prism inside (18 mm walls, 36 mm baffle and top): legs {a_half:.3f} m, height {h_in:.3f} m, gross {v_half*1e3:.0f} L vs {sub_gross*1e3:.0f} L rectangular ({(v_half/sub_gross-1)*100:+.1f} %)")
per_rect = 2*(sw+sd); per_half = 2*proj+leg
ply_rect = per_rect*sh + 2*sw*sd + sw*sh + sw*sd          # + second baffle + second top
ply_half = per_half*sh + 2*A_pair/2 + proj*sh + A_pair/2
print(f"  ply per box: rectangular {ply_rect:.2f} m2, half prism {ply_half:.2f} m2 ({(ply_half/ply_rect-1)*100:+.0f} %), i.e. {ply_half*T*RHO_PLY:.0f} kg vs {ply_rect*T*RHO_PLY:.0f} kg of panels")
R["triangle"].update(half_inner_leg=a_half, half_gross_L=v_half*1e3, rect_gross_L=sub_gross*1e3, ply_rect=ply_rect, ply_half=ply_half)

# standing waves: right-isosceles triangle with rigid walls
def tri_modes(a, h, fmax=400):
    out = []
    for m in range(0, 6):
        for n in range(0, m+1):
            for p in range(0, 4):
                if m == n == p == 0: continue
                if m == n and False: pass
                f = C/2*math.sqrt((m*m+n*n)/a**2 + (p/h)**2)
                # (m,n) with m==n: only the symmetric combination exists; m!=n: one mode per unordered pair with the
                # sign fixed by (-1)^(m+n) for a triangle cut along x+y=a
                if f <= fmax: out.append((f, m, n, p))
    return sorted(out)
print("\n  standing waves, rigid right-isosceles prism: f = c/2 * sqrt((m^2+n^2)/a^2 + (p/h)^2), a = inner leg")
for name, a in (("full triangle, no centre wall", a_full), ("one half", a_half)):
    ms = tri_modes(a, h_in)
    print(f"     {name}: inner leg {a:.3f} m -> " + ", ".join(f"{f:.0f} Hz ({m}{n}{p})" for f, m, n, p in ms[:6]))
    R["triangle"]["modes_"+("full" if "full" in name else "half")] = [dict(f=f, m=m, n=n, p=p) for f, m, n, p in ms[:8]]
rect_modes = sorted([C/2/x for x in (sw-2*T, sd-3*T, h_in)])
print(f"     rectangular box now: {', '.join(f'{f:.0f} Hz' for f in rect_modes)} (height, depth, width)")
R["triangle"]["modes_rect"] = rect_modes

# independent numerical check of the triangle formula: finite-difference Neumann Laplacian on a staircase grid
def fd_triangle(a, N):
    idx = {}
    for i in range(N):
        for j in range(N - i):
            idx[(i, j)] = len(idx)
    n = len(idx); Lm = np.zeros((n, n)); hgrid = a/N
    for (i, j), k in idx.items():
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = idx.get((i+di, j+dj))
            if q is not None:
                Lm[k, k] += 1; Lm[k, q] -= 1
    ev = np.linalg.eigvalsh(Lm/hgrid**2)
    return C/(2*math.pi)*np.sqrt(np.clip(ev[:5], 0, None))
print("  numerical check (finite differences, cell-centred, rigid walls) of the full-triangle in-plane modes:")
for N in (30, 60):
    f = fd_triangle(a_full, N)
    print(f"     N={N}: " + ", ".join(f"{x:.1f}" for x in f[1:5]) + " Hz")
f60, f30 = fd_triangle(a_full, 60), fd_triangle(a_full, 30)
rich = 2*f60 - f30
print(f"     extrapolated (first order): {rich[1]:.1f}, {rich[2]:.1f}, {rich[3]:.1f} Hz; formula: {C/(2*a_full):.1f}, {C/(2*a_full)*math.sqrt(2):.1f}, {C/(2*a_full)*2:.1f} Hz")
R["triangle"]["fd_check"] = dict(fd_extrap=[float(x) for x in rich[1:4]], formula=[C/(2*a_full), C/(2*a_full)*math.sqrt(2), C/a_full])
# symmetry of the lowest mode about the split plane (x = y): psi = cos(pi x/a) - cos(pi y/a) is antisymmetric
xs = np.linspace(0, a_full, 201); 
psi_on_split = np.cos(math.pi*xs/a_full) - np.cos(math.pi*xs/a_full)
print(f"     lowest full-triangle mode on the split plane: max |psi| = {np.abs(psi_on_split).max():.1e} (a node: two drivers moving together do not drive it; a centre wall removes it)")

# top on the triangle
sec("5b. DOES THE 0.70 x 0.717 m LOW-MID BOX FIT ON THE TRIANGLE?")
def fit(depth, width=W, front_limit=proj):
    back = width/2                      # rear corners on the walls
    front = back + depth
    over = front - front_limit          # overhang past the sub face if not chamfered
    cham = max(over, 0.0)               # 45 deg chamfer leg on each rear corner to pull the box back flush
    return back, front, over, cham
fits = []
for label, dep in (("now, flat baffle", D),):
    b, f, o, c = fit(dep)
    print(f"  {label}: depth {dep:.3f} m -> rear at {b:.3f}, front at {f:.3f} m on the diagonal; sub face at {proj:.4f} m -> overhang {o*1e3:.0f} mm")
    print(f"     to sit flush: chamfer both rear vertical corners {c*1e3:.0f} x {c*1e3:.0f} mm (loses {2*0.5*c*c*H*1e3:.1f} L outer) or shorten the box by {o*1e3:.0f} mm (loses {o*Wi*Hi*1e3:.1f} L)")
    fits.append(dict(label=label, depth=dep, overhang_mm=o*1e3, chamfer_mm=c*1e3, chamfer_loss_L=2*0.5*c*c*H*1e3))
for r in rows:
    for key, lab in (("depth_wedge_m", "wedges kept"), ("depth_slab_m", "slab lost")):
        dep = max(r[key], D) if key == "depth_wedge_m" else r[key]
        b, f, o, c = fit(dep)
        # flush with the sub face and chamfered: chamfer leg c = o + c^2/Wi (the chamfer volume is put back as depth)
        if o <= 0:
            c2, dep2, txt = 0.0, dep, "fits flush, no chamfer"
        elif 1 - 4*o/Wi >= 0:
            c2 = Wi/2*(1 - math.sqrt(1 - 4*o/Wi)); dep2 = dep + c2*c2/Wi
            txt = f"or flush with {c2*1e3:.0f} mm chamfers and depth {dep2:.3f} m"
        else:
            c2, dep2, txt = float("nan"), float("nan"), "NO chamfered 0.70 m box fits flush (the rear would come to a point); it overhangs or must be wider"
        fits.append(dict(label=f"horn {r['L_mm']:.0f} mm, {lab}", depth=dep, overhang_mm=o*1e3, chamfer_mm=c2*1e3, depth_with_chamfer=dep2))
        print(f"  horn {r['L_mm']:.0f} mm, {lab}: box depth {dep:.3f} m -> overhang {o*1e3:.0f} mm; {txt}")
R["fit_on_triangle"] = fits
print(f"  width of the triangle at the rear of the box: at the wall it is exactly the box width (0.70 m at {W/2:.2f} m from the corner); the platform is {face:.2f} m wide at the front")

# corner-wide horn on the platform
sec("5c. UNREVIEWED LEAD: LOW-MID HORN USING THE WIDTH OF THE TRIANGULAR PLATFORM (geometry only)")
t_baffle = W/2 + 0.02
Lh = proj - t_baffle
mouth = 2*proj*Hi
rear_tri = 0.5*(2*(t_baffle-0.137-0.03))*(t_baffle-0.137-0.03)*Hi   # crude: triangle behind the magnets
rear_all = (t_baffle - T)**2*Hi
print(f"  baffle across the corner at {t_baffle:.2f} m from the corner, both 12-inch on it; side walls run along the room walls at 45 deg")
print(f"  horn length {Lh:.2f} m (quarter wave at {C/(4*Lh):.0f} Hz); mouth {2*proj:.2f} x {Hi:.3f} m = {mouth:.2f} m2; ratio to 2 Sd {mouth/(2*DRV['Sd']):.1f} -> bound +{10*math.log10(mouth/(2*DRV['Sd'])):.1f} dB;")
print(f"     ratio to the baffle area {mouth/(Wi*Hi):.1f}; first floor-to-roof cross mode {C/(2*Hi):.0f} Hz")
print(f"  rear chamber left behind the baffle: about {rear_all*1e3:.0f} L gross (sealed only; 110 L vented does not fit)")
print(f"     12NW100 pair (Vas 2 x 44 L) in {1e3*(rear_all-2*DRV['vol']):.0f} L: closed-box resonance about {42*math.sqrt(1+88/((rear_all-2*DRV['vol'])*1e3)):.0f} Hz, Qtc about {0.2*math.sqrt(1+88/((rear_all-2*DRV['vol'])*1e3)):.2f}")
R["corner_horn"] = dict(L=Lh, mouth_m2=mouth, ratio=mouth/(2*DRV['Sd']), rear_L=rear_all*1e3)

# ----------------------------------------------------------------------------- 4. weight and cost
sec("3b. EXTRA PLY, WEIGHT, COST (prices are guesses)")
base_ply = 2*W*D + 2*Hi*D + 2*Wi*Hi
print(f"  low-mid box now: {base_ply:.2f} m2 of 18 mm ply = {base_ply*T*RHO_PLY:.1f} kg + 2 drivers {2*DRV['mass']:.1f} kg + braces about 4 kg = {base_ply*T*RHO_PLY+2*DRV['mass']+4:.0f} kg")
PLY_EUR = (45, 75)     # EUR per m2, 18 mm birch, European retail 2025-26 [guess]
LAB_EUR = (40, 60)     # EUR per hour, joiner [guess]
cost = []
for r, hours in zip(rows, ((5, 8), (6, 9), (6, 10), (7, 11), (8, 12))):
    for key, lab in (("depth_wedge_m", "wedges kept"), ("depth_slab_m", "slab lost")):
        dep = max(r[key], D) if key == "depth_wedge_m" else r[key]
        extra_box = 2*W*(dep-D) + 2*Hi*(dep-D) + (Wi*Hi if key == "depth_slab_m" else 0)
        extra = extra_box + r["ply_m2"]
        kg = extra_box*T*RHO_PLY + r["ply_kg"]
        lo = extra*1.3*PLY_EUR[0] + hours[0]*LAB_EUR[0]; hi = extra*1.3*PLY_EUR[1] + hours[1]*LAB_EUR[1]
        cost.append(dict(L_mm=r["L_mm"], mode=lab, extra_m2=extra, extra_kg=kg, eur_lo=lo, eur_hi=hi))
        print(f"  horn {r['L_mm']:.0f} mm, {lab:11s}: +{extra:.2f} m2 ply, +{kg:4.1f} kg, {hours[0]}-{hours[1]} h -> EUR {lo:.0f}-{hi:.0f} per top")
R["cost"] = cost
json.dump(R, open(__file__.replace("packaging.py", "packaging_results.json"), "w"), indent=1, default=float)
