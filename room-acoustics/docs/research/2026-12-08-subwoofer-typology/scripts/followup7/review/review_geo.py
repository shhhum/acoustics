"""Report 48 (practical review of reports 44-46): independent footprint arithmetic.  python3 review_geo.py > review_geo_out.txt
Written from the stated dimensions only; does not import scripts/followup7/footprint/geo.py.
Frame: corner of the LEFT side wall (x = 0) and FRONT wall (y = 0). Right stack = mirror image.
Yaw 0 = baffle parallel to the front wall, 90 = baffle parallel to the side wall.
Areas of irregular regions are counted on a 1 cm raster (numpy only), so they carry about +-0.01 m2.
Nothing here is measured."""
import numpy as np, json, math

W, D = 6.24, 5.81
BW, BD, BH = 1.41, 0.717, 0.975          # sub base: two 0.705 x 0.717 x 0.975 boxes side by side
SUBW = 0.705
TOPW, TOPD = 0.70, 0.717                 # low-mid box / horn box footprint (README Addendum 4)
HORNW, HORND = 0.62, 0.50                # a box only just big enough for the 575 x 505 x 460 mm horn [E]
GAP = 0.02
RECESS0 = (W - 1.94) / 2                 # 2.15 m: recess 1.94 m wide, centred, 0.78-2.05 m high (report 17)
OPEN0, OPEN1 = 2.91, 3.88                # side opening span from the front wall
DOOR_W, DOOR_H = 0.97, 2.16              # opening size (report 17) - structural size, clear width may be less
R_PERSON = 0.25                          # a standing person as a 0.5 m disc


def rect(theta, w, d, gap=GAP, shift=(0.0, 0.0)):
    """rectangle w (baffle) x d (depth), baffle facing (sin t, cos t), pushed into the corner; returns corners
    [back-left, back-right, front-right, front-left] seen from behind the baffle, and the baffle centre."""
    t = math.radians(theta); f = np.array([math.sin(t), math.cos(t)]); u = np.array([math.cos(t), -math.sin(t)])
    pts = np.array([-w / 2 * u - d / 2 * f, w / 2 * u - d / 2 * f, w / 2 * u + d / 2 * f, -w / 2 * u + d / 2 * f])
    off = np.array([gap - pts[:, 0].min(), gap - pts[:, 1].min()]) + np.array(shift)
    pts = pts + off
    return pts, off + d / 2 * f


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def inside(p, X, Y):
    """convex polygon, any winding"""
    s = None; ok = np.ones(X.shape, bool); sg = np.sign(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))
    for a, b in zip(p, np.roll(p, -1, axis=0)):
        ok &= sg * ((b[0] - a[0]) * (Y - a[1]) - (b[1] - a[1]) * (X - a[0])) >= -1e-12
    return ok


def dist_poly(p, X, Y):
    d = np.full(X.shape, np.inf)
    for a, b in zip(p, np.roll(p, -1, axis=0)):
        ab = b - a; t = np.clip(((X - a[0]) * ab[0] + (Y - a[1]) * ab[1]) / (ab @ ab), 0, 1)
        d = np.minimum(d, np.hypot(X - a[0] - t * ab[0], Y - a[1] - t * ab[1]))
    d[inside(p, X, Y)] = 0.0
    return d


H = 0.01; N = 320
xs = (np.arange(N) + 0.5) * H; X, Y = np.meshgrid(xs, xs, indexing='ij')
rr = int(round(R_PERSON / H)); OFFS = [(i, j) for i in range(-rr, rr + 1) for j in range(-rr, rr + 1) if i * i + j * j <= rr * rr]


def person_floor(polys):
    """floor a 0.5 m person cannot use in the corner quadrant: box + everything a 0.5 m disc cannot reach from the room.
    Returns (unusable m2 incl. the boxes, of which sealed/too narrow)."""
    d = np.minimum(X, Y)
    for p in polys: d = np.minimum(d, dist_poly(p, X, Y))
    feas = d >= R_PERSON
    conn = np.zeros_like(feas); conn[-1, -1] = True               # flood from the open room
    while True:
        g = conn.copy()
        g[1:] |= conn[:-1]; g[:-1] |= conn[1:]; g[:, 1:] |= conn[:, :-1]; g[:, :-1] |= conn[:, 1:]
        g &= feas
        if g.sum() == conn.sum(): break
        conn = g
    cov = np.zeros_like(conn)
    pad = np.pad(conn, rr)
    for i, j in OFFS: cov |= pad[rr + i:rr + i + N, rr + j:rr + j + N]
    base = (1 - math.pi / 4) * R_PERSON ** 2                       # corner rounding of an empty room
    box = sum(area(p) for p in polys)
    un = (~cov).sum() * H * H - base
    return un, un - box


def shadow_area(polys):
    """report 45's 'floor taken': the boxes plus everything between them and the two walls (perpendicular shadows)."""
    m = np.zeros(X.shape, bool)
    for p in polys:
        ins = inside(p, X, Y)
        m |= ins
        # shadow toward y = 0 and toward x = 0
        m |= np.maximum.accumulate(ins[:, ::-1], axis=1)[:, ::-1]
        m |= np.maximum.accumulate(ins[::-1, :], axis=0)[::-1, :]
    return m.sum() * H * H


def sealed_behind(p):
    """NOT USED in the tables: with a 20 mm gap the pocket is not literally sealed (a raster flood leaks through the gap).
    The pocket is given by formula instead: to the gap lines (BW^2 sin cos / 2) and to the wall surfaces."""
    free = ~inside(p, X, Y)
    conn = np.zeros_like(free); conn[-1, -1] = True
    while True:
        g = conn.copy()
        g[1:] |= conn[:-1]; g[:-1] |= conn[1:]; g[:, 1:] |= conn[:, :-1]; g[:, :-1] |= conn[:, 1:]
        g &= free
        if g.sum() == conn.sum(): break
        conn = g
    return (free & ~conn).sum() * H * H


def caliper(p):
    """minimum width of a convex polygon (rotating over edge normals) and the length across that direction"""
    best = (9, 0)
    for a, b in zip(p, np.roll(p, -1, axis=0)):
        e = (b - a) / np.linalg.norm(b - a); n = np.array([-e[1], e[0]])
        wn = np.ptp(p @ n); le = np.ptp(p @ e)
        if wn < best[0]: best = (wn, le)
    return best


def door(name, p, h):
    wmin, length = caliper(p)
    upright = wmin <= DOOR_W and h <= DOOR_H
    onside = h <= DOOR_W and wmin <= DOOR_H
    print(f'  {name:58s} min width {wmin:.3f} m x {length:.3f} m long x {h:.3f} m high | upright through {DOOR_W} m: {"YES" if upright else "NO "} (spare {DOOR_W - wmin:+.3f} m) | on its side: {"YES" if onside else "NO"}')
    return dict(min_width=round(wmin, 3), length=round(length, 3), upright=bool(upright), on_side=bool(onside))


OUT = {}
print('=== A. rectangular base 1.41 x 0.717 m, 20 mm gap: my arithmetic against report 45 section 2 ===')
print(' yaw | front wall | side wall | farthest | baffle plane | sealed, to gap lines | sealed, to wall surfaces | taken (shadow) | wasted | clear mid | recess margin | opening clr | mouth centre x,y | person-unusable | of which not box')
import os
R45 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'footprint', 'out', 'geometry_by_angle.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'footprint', 'out', 'geometry_by_angle.json')) else None
rows = []
for th in range(0, 91, 5):
    p, mouth = rect(th, BW, BD)
    t = math.radians(th); f = np.array([math.sin(t), math.cos(t)])
    fw, sw = p[:, 0].max(), p[:, 1].max()
    far = np.hypot(p[:, 0], p[:, 1]).max(); bpl = mouth @ f
    # triangle between the back face and the walls (to the wall surfaces): back corners are p[0], p[1]
    if 0 < th < 90:
        # line through p0,p1 intercepts
        (x0, y0), (x1, y1) = p[0], p[1]
        xi = x0 + (0 - y0) * (x1 - x0) / (y1 - y0); yi = y0 + (0 - x0) * (y1 - y0) / (x1 - x0)
        tri = 0.5 * xi * yi
    else:
        tri = 0.0
    sl = 0.5 * BW ** 2 * abs(math.sin(t) * math.cos(t)); sh = shadow_area([p]); un, nb = person_floor([p])
    rows.append(dict(yaw=th, front_wall=fw, side_wall=sw, farthest=far, baffle_plane=bpl, sealed=sl, sealed_formula=tri, taken=sh, wasted=sh - BW * BD,
                     clear_mid=W - 2 * fw, recess_margin=RECESS0 - fw, opening_clear=OPEN0 - sw, mouth=[float(mouth[0]), float(mouth[1])], person_unusable=un, person_not_box=nb))
    print(f' {th:3d} | {fw:.3f} | {sw:.3f} | {far:.3f} | {bpl:.3f} | {sl:.3f} | {tri:.3f} | {sh:.3f} | {sh - BW * BD:.3f} | {W - 2 * fw:.3f} | {RECESS0 - fw:.3f} | {OPEN0 - sw:.3f} | {mouth[0]:.3f},{mouth[1]:.3f} | {un:.3f} | {nb:.3f}')
OUT['rect_by_yaw'] = rows
print(f' box area {BW * BD:.4f} m2; recess starts {RECESS0:.3f} m from the side wall; min recess margin {min(r["recess_margin"] for r in rows):.3f} m; min opening clearance {min(r["opening_clear"] for r in rows):.3f} m')

print('\n=== B. the five-sided box at 45 deg (same floor area, 1.41 m baffle) ===')
half = BW / math.sqrt(2)                                   # baffle projected on each wall
L = math.sqrt(BW * BD + half ** 2 / 2); e = L - half
print(f'  wall face L = sqrt(A + (1.41/sqrt2)^2/2) = {L:.3f} m, end face e = {e:.3f} m, baffle plane from corner {(L + e) / math.sqrt(2):.3f} m, farthest point {math.hypot(L, e):.3f} m (report 45: 1.23, 0.23, 1.03, 1.25)')
pent0 = np.array([[0, 0], [L, 0], [L, e], [e, L], [0, L]])
pent = pent0 + GAP
print(f'  area check {area(pent0):.4f} m2; perimeter {sum(np.linalg.norm(b - a) for a, b in zip(pent0, np.roll(pent0, -1, axis=0))):.3f} m (rectangle {2 * (BW + BD):.3f} m)')
halfp = np.array([[0, 0], [L, 0], [L, e], [(L + e) / 2, (L + e) / 2]])         # one 21-inch half, split on the diagonal
print(f'  half box: area {area(halfp):.4f} m2 (one rectangular sub {SUBW * BD:.4f}); sides {L:.3f} (wall), {e:.3f} (end), {np.linalg.norm(halfp[3] - halfp[2]):.3f} (baffle), {np.linalg.norm(halfp[3]):.3f} (party wall); corner angles 45 / 90 / 135 / 90 deg')
per_half = L + e + np.linalg.norm(halfp[3] - halfp[2]) + np.linalg.norm(halfp[3]); per_rect = 2 * (SUBW + BD)
print(f'  side-panel run per sub: {per_half:.3f} m against {per_rect:.3f} m rectangular (+{100 * (per_half / per_rect - 1):.0f} %); extra 18 mm ply volume about {(per_half - per_rect) * 0.018 * BH * 1000:.1f} L per box of {SUBW * BD * BH * 1000:.0f} L gross')
# depth behind the baffle for the 21-inch driver (frame about 0.55 m, cut-out radius about 0.26 m, depth about 0.25-0.30 m [M])
bc = (halfp[2] + halfp[3]) / 2; bu = (halfp[2] - halfp[3]) / np.linalg.norm(halfp[2] - halfp[3])
for nm, s in (('driver centre', 0.0), ('cut-out edge, outer (end-face side)', 0.26), ('cut-out edge, inner', -0.26)):
    q = bc + s * bu; print(f'  depth behind the baffle at {nm:38s}: {q[1] * math.sqrt(2):.3f} m (rectangular box: {BD:.3f} m)')
print('  door check (opening 0.97 x 2.16 m, report 17):')
OUT['door'] = dict(
    rect_sub=door('rectangular sub 0.705 x 0.717 x 0.975', np.array([[0, 0], [SUBW, 0], [SUBW, BD], [0, BD]]), BH),
    pent_whole=door('five-sided base in ONE piece (both 21s)', pent0, BH),
    pent_half=door('five-sided base, one half (one 21)', halfp, BH),
    tri_whole=door('pure triangle, legs 1.422, one piece', np.array([[0, 0], [1.422, 0], [0, 1.422]]), BH),
    tri_half=door('pure triangle, one half', np.array([[0, 0], [1.422, 0], [0.711, 0.711]]), BH),
    top_box=door('low-mid box 0.70 x 0.717 x 0.42', np.array([[0, 0], [TOPW, 0], [TOPW, TOPD], [0, TOPD]]), 0.42))
# lopsided versions (40 and 50 deg), split square to the baffle at its middle: are the two halves still one shape?
print('  off 45 deg the five-sided box is lopsided (report 45 table: end faces 0.34 / 0.13 m at 40 deg): the two halves are then different boxes,')
print('  and the left and right corners need mirror images of each: 4 different sub boxes instead of 2 mirror-image shapes at exactly 45 deg (or 1 shape for rectangles).')

print('\n=== C. alternatives side by side (per corner; floor in m2) ===')
def layout(name, polys, mouth, sub_baffle_pts, note=''):
    P = np.vstack(polys); fw, sw = P[:, 0].max(), P[:, 1].max(); far = np.hypot(P[:, 0], P[:, 1]).max()
    box = sum(area(p) for p in polys); sh = shadow_area(polys); un, nb = person_floor(polys)
    sd = np.mean([min(q) for q in sub_baffle_pts]); sc = np.mean([np.hypot(*q) for q in sub_baffle_pts])
    r = dict(name=name, box=box, taken_shadow=sh, person_unusable=un, front_wall=fw, side_wall=sw, farthest=far, clear_mid=W - 2 * fw, recess_margin=RECESS0 - fw,
             opening_clear=OPEN0 - sw, mouth_from_walls=[float(mouth[0]), float(mouth[1])], sub_centre_to_nearest_wall=float(sd), sub_centre_to_corner=float(sc), note=note)
    print(f'  {name:46s} box {box:.2f} | taken(shadow) {sh:.2f} | person-unusable {un:.2f} | front wall {fw:.2f} side wall {sw:.2f} farthest {far:.2f} | clear front wall {W - 2 * fw:.2f} | recess margin {RECESS0 - fw:.2f} | opening clr {OPEN0 - sw:.2f} | mouth {mouth[0]:.2f},{mouth[1]:.2f} | 21s: to nearest wall {sd:.2f}, to corner {sc:.2f}  {note}')
    return r

def sub_pts(p_front_left, p_front_right, n=2):
    """centres of n drivers evenly on a baffle given its two ends"""
    a, b = np.array(p_front_left), np.array(p_front_right)
    return [a + (b - a) * (i + 0.5) / n for i in range(n)]

ALT = []
for th in (0, 40, 45, 50, 55, 90):
    p, m = rect(th, BW, BD); ALT.append(layout(f'rigid rectangular stack at {th} deg', [p], m, sub_pts(p[3], p[2])))
m5 = (pent[2] + pent[3]) / 2
ALT.append(layout('five-sided base at 45 deg, top flush with baffle', [pent], m5, sub_pts(pent[3], pent[2])))
# twisted: sub base flat on a wall, top (0.70 x 0.717) turned 45 deg, tucked into the corner
pb0, _ = rect(0, BW, BD); pb90, _ = rect(90, BW, BD)
pt, mt = rect(45, TOPW, TOPD)
ALT.append(layout('base flat on FRONT wall + whole top at 45 deg', [pb0], mt, sub_pts(pb0[3], pb0[2]), 'top overhangs, see D'))
ALT.append(layout('base flat on SIDE wall + whole top at 45 deg', [pb90], mt, sub_pts(pb90[3], pb90[2]), 'top overhangs, see D'))
ph, mh = rect(45, HORNW, HORND)
ALT.append(layout('all flat on front wall, only a 0.62x0.50 horn box at 45', [pb0], mh, sub_pts(pb0[3], pb0[2]), 'horn in the corner end; low-mid pair faces 0 deg - NOT modelled'))
# Addendum 5 arrangement: corner sub at 45 deg under the top, second sub flat on the front wall beside it
pc, mc = rect(45, SUBW, BD)
p2 = np.array([[pc[:, 0].max(), GAP], [pc[:, 0].max() + SUBW, GAP], [pc[:, 0].max() + SUBW, GAP + BD], [pc[:, 0].max(), GAP + BD]])
ALT.append(layout('Addendum 5: corner sub at 45 + second sub flat beside', [pc, p2], mc, sub_pts(pc[3], pc[2], 1) + sub_pts(p2[3], p2[2], 1), 'the layout before the 1.41 m base'))
OUT['alternatives'] = ALT

print('\n=== D. a top turned 45 deg on a base that stays flat on the wall: overhang ===')
for nm, (pp, mm), hgt in (('whole top 0.70 x 0.717 (low-mid + horn boxes)', (pt, mt), '0.975-1.975 m'), ('horn box only 0.62 x 0.50', (ph, mh), '1.395-1.975 m')):
    ins = inside(pp, X, Y); on = ins & inside(pb0, X, Y)
    ov = ins.sum() * H * H - on.sum() * H * H
    print(f'  {nm:46s}: footprint {area(pp):.3f} m2, reaches {pp[:, 1].max():.3f} m from the front wall; base front at {GAP + BD:.3f} m -> prow overhang {pp[:, 1].max() - GAP - BD:.3f} m, {ov:.3f} m2 ({100 * ov / area(pp):.0f} % of the box), at {hgt}; mouth centre {mm[0]:.3f} m from each wall')
    OUT.setdefault('overhang', {})[nm] = dict(prow=float(pp[:, 1].max() - GAP - BD), area=float(ov), mouth=float(mm[0]))
print('  centre of the turned top lies over the base in both cases (no tipping moment from the overhang itself).')

print('\n=== E. sight line to the front-wall recess (1.94 m wide, 0.78-2.05 m high): share of the recess width hidden, averaged over the floor ===')
def hidden(polys_left, eye_note):
    """2-D occlusion by the given footprints (left + mirrored right). viewers: 0.25 m grid, >= 0.5 m from walls and 0.3 m from a box."""
    polys = list(polys_left) + [np.column_stack([W - p[:, 0], p[:, 1]]) for p in polys_left]
    vx = np.arange(0.5, W - 0.49, 0.25); vy = np.arange(0.5, D - 0.49, 0.25)
    rx = np.linspace(RECESS0, W - RECESS0, 41)
    tot = []; anyh = 0
    for x in vx:
        for y in vy:
            pt_ = (np.array([[x]]), np.array([[y]]))
            if min(dist_poly(p, *pt_)[0, 0] for p in polys) < 0.3: continue
            hid = 0
            for r in rx:
                blocked = False
                for p in polys:
                    for a, b in zip(p, np.roll(p, -1, axis=0)):
                        # segment (x,y)-(r,0) against edge a-b
                        d1 = np.array([r - x, -y]); d2 = b - a; den = d1[0] * d2[1] - d1[1] * d2[0]
                        if abs(den) < 1e-12: continue
                        s = ((a[0] - x) * d2[1] - (a[1] - y) * d2[0]) / den; u = ((a[0] - x) * d1[1] - (a[1] - y) * d1[0]) / den
                        if 0 < s < 1 and 0 <= u <= 1: blocked = True; break
                    if blocked: break
                hid += blocked
            tot.append(hid / len(rx)); anyh += hid > 0
    tot = np.array(tot)
    return float(tot.mean()), float(np.mean(tot > 0)), float(np.mean(tot > 0.25))

SL = {}
def top_on(theta, basepoly_fn=None):
    """footprint of the 0.70 m wide top standing flush with the baffle centre of a rigid rectangular stack at theta"""
    p, m = rect(theta, BW, BD); t = math.radians(theta); f = np.array([math.sin(t), math.cos(t)]); u = np.array([math.cos(t), -math.sin(t)])
    return np.array([m - TOPW / 2 * u - TOPD * f, m + TOPW / 2 * u - TOPD * f, m + TOPW / 2 * u, m - TOPW / 2 * u])
t5 = np.array([m5 - TOPW / 2 * np.array([1, -1]) / math.sqrt(2) - TOPD * np.array([1, 1]) / math.sqrt(2), m5 + TOPW / 2 * np.array([1, -1]) / math.sqrt(2) - TOPD * np.array([1, 1]) / math.sqrt(2),
               m5 + TOPW / 2 * np.array([1, -1]) / math.sqrt(2), m5 - TOPW / 2 * np.array([1, -1]) / math.sqrt(2)])
cases = [('rigid rectangle 0 deg', rect(0, BW, BD)[0], top_on(0)), ('rigid rectangle 40 deg', rect(40, BW, BD)[0], top_on(40)), ('rigid rectangle 45 deg', rect(45, BW, BD)[0], top_on(45)),
         ('rigid rectangle 50 deg', rect(50, BW, BD)[0], top_on(50)), ('rigid rectangle 55 deg', rect(55, BW, BD)[0], top_on(55)), ('rigid rectangle 90 deg', rect(90, BW, BD)[0], top_on(90)),
         ('five-sided base 45 deg', pent, t5), ('base flat on front wall + top at 45 deg', pb0, pt)]
print('  case | TOP only (above 0.975 m; blocks every eye height): mean hidden, share of floor with any / >25 % hidden | whole BASE footprint (upper bound; lying and seated eyes): same three')
for nm, base, top in cases:
    a = hidden([top], ''); b = hidden([base, top], '')
    SL[nm] = dict(top=a, base=b)
    print(f'  {nm:42s} | {100 * a[0]:4.1f} %  {100 * a[1]:4.0f} %  {100 * a[2]:4.0f} % | {100 * b[0]:4.1f} %  {100 * b[1]:4.0f} %  {100 * b[2]:4.0f} %')
OUT['sightline'] = SL

json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'review_geo.json'), 'w'), indent=1, default=float)
