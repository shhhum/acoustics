"""Builder's review of report 51 (five-sided corner sub, port design) -- independent fit arithmetic.
2026-12-11. Reviewer: Claude (adversarial practical reviewer, follow-up 8). NOTHING MEASURED.
Written from the owner's outline (README Addendum 9) and the B&C web page; does NOT import the designers' geometry
modules.  All mm, room frame: corner (0,0), room wall along x, wall-side panel outer face y=0.
Run:  python3 builder_fit.py   -> results/builder_fit.txt
"""
import math, io, sys
R2 = math.sqrt(2)
out = io.StringIO()
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")

# ---------- outline (owner) and panels (report 51 section 3)
OUT = [(0, 0), (1228, 0), (1228, 231), (729.5, 729.5)]
H = 975.0; T = 18.0; TB = 36.0; TTOP = 36.0; TBOT = 18.0
Hin = H - TTOP - TBOT
Mx, My = 729.5, 729.5
def td2xy(t, d): return (Mx + (t - d) / R2, My - (t + d) / R2)
def xy2td(x, y): return ((x - Mx - (y - My)) / R2, -((x - Mx) + (y - My)) / R2)
def area(p): return abs(sum(p[i][0]*p[(i+1) % len(p)][1] - p[(i+1) % len(p)][0]*p[i][1] for i in range(len(p)))) / 2
FACE = math.dist(OUT[2], OUT[3]); DIAG = math.dist(OUT[3], OUT[0])
P("== 0. outline ==")
P(f"front face {FACE:.1f}, dividing wall {DIAG:.1f}, plan area {area(OUT)/1e6:.4f} m2, outer volume {area(OUT)*H/1e6:.1f} L")
# inner outline: y>=18 ; x<=1210 ; x+y <= 1459-36*sqrt2 ; x-y >= 18*sqrt2
c_front = 1459 - TB * R2; c_div = T * R2
inner = [(c_div + T, T), (1228 - T, T), (1228 - T, c_front - (1228 - T)), ((c_front + c_div) / 2, (c_front - c_div) / 2)]
gross = area(inner) * Hin / 1e6
P(f"inner plan {area(inner)/1e6:.4f} m2, internal height {Hin:.0f}, gross internal {gross:.1f} L   (report 50/51: 402.6)")
P(f"inner end-face width {inner[2][1]-inner[1][1]:.1f} (report 50: 180)")

# ---------- 1. driver (B&C product page, re-fetched by this reviewer 2026-12-11)
OD, BC, CUT, DEPTH, FL, NHOLES = 547.0, 527.0, 508.0, 261.0, 16.0, 8
BACK = DEPTH - FL
P("\n== 1. driver, datasheet values re-fetched: OD 547, bolt circle 527, cut-out 508, depth 261, flange+gasket 16, 16 L, 18.5 kg; 8 holes (retailer listings) ==")
P(f"behind the outer baffle face {BACK:.0f}; behind the inner baffle face {BACK-TB:.0f}")
P(f"bolt centre to cut-out edge {(BC-CUT)/2:.1f}; flange beyond bolt centre {(OD-BC)/2:.1f}")

# ---------- 2. PRIMARY P-128S
W = 128.0; y_p0 = T + W; y_p1 = y_p0 + T      # partition 146..164
P("\n== 2. PRIMARY P-128S ==")
P(f"end face 231 = {T:.0f} + {W:.0f} + {T:.0f} + {231-y_p1:.0f}   (report: 18+128+18+67)")
P(f"pocket partition-to-baffle at the end-face inner plane x=1210: {c_front-1210-y_p1:.1f}  (report: 34); at the outer plane x=1228: {c_front-1228-y_p1:.1f}")
P(f"baffle end grain showing on the plane x=1228 (if the baffle is run through and bevelled 45 deg): y {c_front-1228:.1f}..231 = {231-(c_front-1228):.1f} wide")
tc = 352.5; zc = 478.5
P(f"driver centre t={tc}: flange to each outer baffle edge {tc-OD/2:.1f} / {FACE-tc-OD/2:.1f}; cut-out to outer edge {tc-CUT/2:.1f}; z: flange to bottom {zc-OD/2:.1f}, to top {H-zc-OD/2:.1f}")
for md in (230, 250, 280, 300):
    x, y = td2xy(tc + md / 2, BACK)
    P(f"  motor dia {md}: rear corner at x={x:.0f} y={y:.1f} -> clearance to partition {y-y_p1:.1f} mm; with an 18 mm strap/slider on the box side {y-y_p1-18:.1f}")
x, y = td2xy(tc - 55 + 150, BACK)
P(f"  motor 300 and driver moved 55 towards the dividing wall: {y-y_p1:.1f}")
for L in (400, 490, 550, 650, 700):
    xe = 1228 - L
    dd = ((xe - y_p0) - c_div) / R2          # perpendicular distance from the inner end (port side corner) to the dividing-wall inner face
    db = (c_front - xe - y_p1) / R2          # from the box-side corner to the baffle inner face
    P(f"  port length {L}: inner end x={xe:.0f}; to dividing wall {dd:.0f}, to baffle inner face {db:.0f}")
# reach from the driver hole centre (on the outer baffle face) to things on the partition
hx, hy = td2xy(tc, 0)
P(f"driver hole centre in plan ({hx:.0f},{hy:.0f}); hole spans z {zc-CUT/2:.1f}..{zc+CUT/2:.1f}")
for lab, xx in (("strip joint (x=828)", 828), ("inner end at 490 (x=738)", 738), ("inner end at 700 (x=528)", 528)):
    plan = math.hypot(hx - xx, hy - y_p1)
    P(f"  reach to {lab}: plan {plan:.0f}; to the same at z=40 or z=915: {math.hypot(plan, zc-40):.0f}")
ix, iy = inner[0]
P(f"  reach to the acute inner corner ({ix:.0f},{iy:.0f}): {math.hypot(hx-ix, hy-iy):.0f}  (arm from shoulder ~650-700)")
# can a full-height strip be stood up inside a closed box?
P(f"max height of an 18 mm strip that can be tilted upright inside {Hin:.0f} (thickness direction): {math.sqrt(Hin**2-18**2):.1f}; rotated in its own plane, 50 wide {math.sqrt(Hin**2-50**2):.1f}, 100 wide {math.sqrt(Hin**2-100**2):.1f}, 250 wide {math.sqrt(Hin**2-250**2):.1f}")
P(f"a partition housed 6 mm top and bottom is {Hin+12:.0f} high: cannot be fitted after the top is glued")
# strap coverage
P("strap 120 wide over strip joints: 50+100 -> joints at 0 and 50 from the fixed partition: covered (35 lap each side). 50+100+100 (650) -> joints at 0, 50, 150: span 150 + 2x35 lap = 220 > 120: NOT covered by one 120 strap")

# ---------- 3. FALLBACK F8-106S
P("\n== 3. FALLBACK F8-106S ==")
tcf = 421.5; s0, s1 = 18.0, 124.0; p1 = 142.0
P(f"slot t {s0}..{s1}; partition to {p1}; cut-out edge at t={tcf-CUT/2:.1f}; ply between mouth and driver hole {tcf-CUT/2-s1:.1f} (of which {p1-s1:.0f} is backed by the partition edge; free {tcf-CUT/2-p1:.1f})")
P(f"bolt at 9 o'clock: centre t={tcf-BC/2:.1f}, {tcf-BC/2-s1:.1f} from the mouth edge, {tcf-BC/2-p1:.1f} from the partition face (T-nut flange radius ~10)")
P(f"bolts straddling (8 holes, +-22.5 deg): centre t={tcf-BC/2*math.cos(math.radians(22.5)):.1f}, {tcf-BC/2*math.cos(math.radians(22.5))-p1:.1f} from the partition face")
P(f"flange edge to mouth edge {tcf-OD/2-s1:.1f}; flange to outer baffle edge {FACE-tcf-OD/2:.1f}; cut-out to outer baffle corner {FACE-tcf-CUT/2:.1f}; outer bolt centre to corner {FACE-tcf-BC/2:.1f}")
# end-face inner line t-d = FACE - 18*sqrt2
Dd = FACE - T * R2
P(f"cut-out edge (t={tcf+CUT/2:.1f}, d=36) to the end-face panel inner face {(Dd-(tcf+CUT/2-TB))/R2:.1f}  (report: 28)")
S_in = DIAG - T * R2
P(f"inner port end (t=142, d=420) to wall-side panel {(S_in-(p1+420))/R2:.0f} (report 314); to corner panel {698-420} (report 278)")
P(f"corner panel width at d=698: {S_in-698-T:.0f} (report 290); void closed {0.5*(S_in-698-T)**2*Hin/1e6:.1f} L + panel {(S_in-698-T)*18*Hin/1e6:.1f} L (report 45)")
P(f"baffle left attached to the dividing wall beside the mouths: top rail {H-939:.0f} mm, shelf nose 18 mm, bottom rail 0 (the bottom panel edge only)")
P(f"motor (250) to partition {tcf-125-p1:.1f}")

# ---------- 4. door
P("\n== 4. door ==")
def width_perp(edge):
    (x1, y1), (x2, y2) = edge; L = math.dist(edge[0], edge[1])
    return max(abs((x2-x1)*(py-y1) - (y2-y1)*(px-x1)) / L for px, py in OUT)
ws = [width_perp((OUT[i], OUT[(i+1) % 4])) for i in range(4)]
P("caliper widths resting on each side (wall-side, end face, front, dividing wall):", [round(w, 1) for w in ws])
P(f"narrowest {min(ws):.1f} < 970: passes upright; height {H:.0f} + 25 feet = {H+25:.0f} > 970, so it cannot go through lying on a side panel")
P("bar handles standing proud would add to the 729.5: recessed handles only; spare width (970-729.5) = %.1f" % (970 - 729.5))

# ---------- 5. top box on the pair
P("\n== 5. top box (0.70 wide x 0.717 deep, centred on the pair, front flush) ==")
tw, td_ = 350.0, 717.0
P(f"base depth behind the front face at t=350: {DIAG-350:.1f} -> top is {td_-(DIAG-350):.1f} proud in d  (README: 35)")
x, y = td2xy(tw, td_)
P(f"top's rear corner in the room frame: ({x:.1f},{y:.1f}) -> {-y:.1f} mm BEYOND the wall plane (y=0) unless the base stands that far off both walls or the top is chamfered")
xa, ya = td2xy(tw, 0); xb, yb = td2xy(tw, DIAG - 350)
P(f"top's side wall line t=350 runs in plan from ({xa:.0f},{ya:.0f}) to ({xb:.0f},{yb:.0f}); driver axis is t={tc} (2.5 mm away)")
# where does it cross the port channel y in 18..146 and the partition?
xc0 = xb + (146 - yb); xc1 = xb + (18 - yb)
P(f"  it crosses the channel zone (y 18..146) between x={xc1:.0f} and x={xc0:.0f}; the port occupies x >= {1228-490} at 490 (>= {1228-700} at 700)")
P(f"  free span of the 36 mm sub top under that line: baffle inner face (d=36) to wall-side panel inner face (d={S_in-350:.0f}) = {S_in-350-36:.0f}")
D36 = 9e9 * 0.036**3 / 12
qtop = 82 * 9.81 / 4 / 0.62   # quarter of the top on one side-wall line per half, N/m, as a UDL on a 150 mm wide strip
w = 5 * qtop * 0.62**4 / (384 * D36 * 0.15)
P(f"  82 kg top [R]: a quarter of it ({82*9.81/4:.0f} N) spread along that line, on a 150 mm strip of 36 mm ply alone, simply supported: sag {w*1e3:.2f} mm (plate action and the dividing wall make it smaller)")

# ---------- 6. mass, centre of mass, feet
P("\n== 6. mass and feet (one half, primary) ==")
rho = 680e-9  # kg/mm3 birch ply
plan = area(OUT); cx = sum((OUT[i][0]+OUT[(i+1)%4][0])*(OUT[i][0]*OUT[(i+1)%4][1]-OUT[(i+1)%4][0]*OUT[i][1]) for i in range(4))/(6*plan)
cy = sum((OUT[i][1]+OUT[(i+1)%4][1])*(OUT[i][0]*OUT[(i+1)%4][1]-OUT[(i+1)%4][0]*OUT[i][1]) for i in range(4))/(6*plan)
wood_shell = (area(OUT) * H - area(inner) * Hin) * rho
m_part = 490 * Hin * 18 * rho; m_shelf = 128 * 400 * 18 * rho; m_brace = 5e6 * rho; m_drv = 18.5; m_hw = 3.0
tot = wood_shell + m_part + m_shelf + m_brace + m_drv + m_hw
P(f"shell {wood_shell:.1f} kg, partition {m_part:.1f}, shelf {m_shelf:.1f}, braces (5 L) {m_brace:.1f}, driver {m_drv}, hardware {m_hw} -> about {tot:.0f} kg per half")
dx, dy = td2xy(tc, 120)   # driver c.o.m. ~120 behind the front face (guess)
# shell c.o.m. approximated by the plan centroid, shifted to the baffle by the doubled baffle
bx, by = td2xy(FACE / 2, 18); m_baf2 = FACE * H * 18 * rho
gx = (wood_shell * cx + m_baf2 * 0 + m_drv * dx + (m_part + m_shelf) * 980 + m_brace * cx + m_hw * cx) / tot
gy = (wood_shell * cy + m_drv * dy + (m_part + m_shelf) * 155 + m_brace * cy + m_hw * cy) / tot
P(f"plan centroid ({cx:.0f},{cy:.0f}); centre of mass about ({gx:.0f},{gy:.0f}) [estimate]")
feet = {'A acute corner': (190, 70), 'B wall/end, under the partition line': (1175, 155), 'C baffle/end corner': (1150, 265), 'D baffle/dividing-wall corner': (745, 660)}
def dist_to_line(p, a, b):
    return ((b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])) / math.dist(a, b)
names = list(feet); pts = [feet[n] for n in names]
for n in names: P(f"  foot {n}: {feet[n]}")
margins = [dist_to_line((gx, gy), pts[i], pts[(i+1) % 4]) for i in range(4)]
P("  distance from the centre of mass to each edge of the foot polygon (A-B, B-C, C-D, D-A):", [round(abs(m)) for m in margins], "(all same sign = inside:", len({m > 0 for m in margins}) == 1, ")")
P("  the port floor is x 738..1228, y 18..146: feet B is placed under the partition/glue-block line so no insert enters the port")

# ---------- 7. panels that need braces (simply-supported / clamped first plate mode, 18 mm birch, E 9 GPa)
P("\n== 7. unbraced panel modes (hand formula; E 9 GPa, 680 kg/m3; simply supported .. about 1.9x that if rigidly glued) ==")
def f_ss(a, b, t=0.018, E=9e9, r=680):
    D = E * t**3 / 12; return math.pi / 2 * math.sqrt(D / (r * t)) * (1 / a**2 + 1 / b**2)
for lab, a, b, t in (("wall-side panel, part not backed by the port (x 43..738)", 0.695, 0.921, 0.018),
                     ("dividing wall", 0.952, 0.921, 0.018),
                     ("dividing wall with a mid-height brace", 0.952, 0.4515, 0.018),
                     ("wall-side panel with a mid-height brace", 0.695, 0.4515, 0.018),
                     ("bottom (roughly 0.70 x 0.95 equivalent)", 0.70, 0.95, 0.018),
                     ("partition without shelf (strip, 921 span)", 9.9, 0.921, 0.018),
                     ("partition with shelf (strip, 451.5 span)", 9.9, 0.4515, 0.018),
                     ("baffle 36 mm (ignoring the hole)", 0.698, 0.921, 0.036)):
    P(f"  {lab}: {f_ss(a, b, t):.0f} Hz")
# horizontal window brace at shelf height behind the motor: region t>=18, d>=280, t+d<=~800 (partition line) -> triangle
leg = 800 - 18 - 280
P(f"mid-height window brace behind the motor (d >= 280): right triangle with legs {leg:.0f} -> {0.5*leg*leg/1e6:.3f} m2; half cut away, 18 mm: {0.5*leg*leg*0.5*18/1e6:.1f} L")
P(f"post 44x44x921: {44*44*921/1e6:.1f} L; acute-corner fillet (60 mm legs along both panels, 45 deg wedge) {0.5*60*60*math.sin(math.radians(45))*921/1e6:.1f} L; allowance in the design 10.1 L")

# ---------- 8. mouth end: what holds the baffle's outer edge now the end-face panel is gone
P("\n== 8. baffle outer edge at the mouth (primary) ==")
pb = 3883.0
q = pb * 0.20           # N/m, tributary ~0.2 m of baffle
for lab, EI, L in (("partition edge alone, 150 mm strip of 18 mm ply, span 451.5 (shelf to top)", 9e9*0.15*0.018**3/12, 0.4515),
                   ("with a full-height glued block making a 60 x 52 solid section, span 451.5", 9e9*0.06*0.052**3/12, 0.4515),
                   ("same block but NO shelf, span 921", 9e9*0.06*0.052**3/12, 0.921)):
    w = 5 * q * math.sin(math.radians(45)) * L**4 / (384 * EI)
    P(f"  {lab}: {w*1e3:.2f} mm peak at {pb:.0f} Pa (hand estimate, simply supported)")
P(f"  peak force on the baffle at full drive: {pb*0.698*0.921 - pb*math.pi*0.254**2:.0f} N on the wood + cone reaction (designer's 3.9 kPa)")

# ---------- 9. hardware fits
P("\n== 9. hardware ==")
P(f"recessed bar handle cup depth 65-90 typical vs port channel clear width {W:.0f} behind the wall-side panel for x >= {1228-700}..{1228-490}: a cup there would block the port -> no handles in the wall-side panel beyond x = {1228-700}")
P(f"closed strip pocket 34 wide at the end face, designer fills it with a block: an NL4 chassis socket (24 hole, 26x31 flange, ~45-55 behind) would sit 17 mm from the port mouth edge -> not there")
bx_, bz_ = 610, 100
P(f"NL4 in the baffle at t={bx_}, z={bz_}: {math.hypot(bx_-tc, bz_-zc):.0f} from the driver centre, {math.hypot(bx_-tc, bz_-zc)-OD/2:.0f} outside the flange")
open('results/builder_fit.txt', 'w').write(out.getvalue())
