"""Reviewer's minimal coverage sweep versus whole-stack yaw (report 47). Independent of reports 44 and 46:
own geometry (rgeom.py), own directivity assumption, DIRECT FIELD ONLY by default (optional floor bounce).
Run: python3 rcov.py > rcov_out.txt   (writes rcov_out.json).  Everything is COMPUTED. Nothing is measured. 2026-12-10.

Directivity (reviewer's assumption, frequency-independent broadband lobe):
  rho = sqrt((aH/hH)^2 + (aV/hV)^2), aH = atan2(y', x'), aV = atan2(z', x') in the horn frame, hH/hV = -6 dB half-angles.
  'skirt'  : -6 rho^2 inside rho<=1, then straight lines in dB through (1,-6) (1.6,-12) (2.1,-18) (2.8,-24) (4,-30)  [wide skirts]
  'gauss'  : -6 rho^2, floor -30                                                                                     [steep skirts]
  'linear' : -6 rho,   floor -30                                                                                     [pointed, slow]
"""
import numpy as np, json, os
import rgeom as G

HS, TILT = 1.70, 10.0
EARS = (0.3, 0.9, 1.6)
STEP = 0.1
ANG = list(range(0, 91, 5))


def lobe_db(rho, kind):
    if kind == 'gauss':
        return np.maximum(-30.0, -6.0 * rho ** 2)
    if kind == 'linear':
        return np.maximum(-30.0, -6.0 * rho)
    xp = [1.0, 1.6, 2.1, 2.8, 4.0]; yp = [-6.0, -12.0, -18.0, -24.0, -30.0]
    return np.where(rho <= 1.0, -6.0 * rho ** 2, np.interp(rho, xp, yp))


BANDS = (500.0, 1000.0, 2000.0, 4000.0)      # equal weight; -6 dB half-angle = max(nominal, diffraction limit asin(0.603 lambda / aperture))
MW, MH = 0.575, 0.505
CONV = 'balloon'                             # 'balloon': theta from the axis, H/V half-angles interpolated on an ellipse in the roll angle
                                             # 'planes' : aH = atan2(y',x'), aV = atan2(z',x') (harsher at combined off-axis angles)
FREQDEP = True


def half_angles(hh, hv, f):
    if not FREQDEP: return hh, hv
    lam = 343.0 / f
    dh = np.degrees(np.arcsin(min(1.0, 0.603 * lam / MW))); dv = np.degrees(np.arcsin(min(1.0, 0.603 * lam / MH)))
    return max(hh, dh), max(hv, dv)


def direct(pos, yaw_deg, side, P, hh, hv, kind, floor_R=0.0):
    """energy at points P [N,3] from one top at pos (x,y,z), axis yawed (toward room centre) and tilted down."""
    t = np.radians(yaw_deg); sx = 1.0 if side == 'L' else -1.0
    ax = np.array([sx * np.sin(t) * np.cos(np.radians(TILT)), np.cos(t) * np.cos(np.radians(TILT)), -np.sin(np.radians(TILT))])
    lat = np.array([sx * np.cos(t), -np.sin(t), 0.0])        # horizontal, along the mouth
    up = np.cross(lat, ax); up = up / np.linalg.norm(up)
    if up[2] < 0: up = -up
    E = 0.0
    for img, R in ((1.0, 1.0), (-1.0, floor_R)):
        if R == 0.0: continue
        Q = P.copy(); Q[:, 2] = img * Q[:, 2]
        d = Q - pos; r = np.maximum(np.linalg.norm(d, axis=1), 0.3)
        x1 = d @ ax; y1 = d @ lat; z1 = d @ up
        g = 0.0
        for f in (BANDS if FREQDEP else (0.0,)):
            h1, v1 = half_angles(hh, hv, f)
            if CONV == 'planes':
                aH = np.degrees(np.arctan2(np.abs(y1), x1)); aV = np.degrees(np.arctan2(np.abs(z1), x1))
                rho = np.where(x1 <= 0, 9.0, np.hypot(aH / h1, aV / v1))
            else:
                th = np.degrees(np.arccos(np.clip(x1 / np.maximum(np.linalg.norm(d, axis=1), 1e-9), -1, 1)))
                lat2 = y1 ** 2 + z1 ** 2 + 1e-18
                rho = th * np.sqrt((y1 ** 2 / lat2) / h1 ** 2 + (z1 ** 2 / lat2) / v1 ** 2)
            g = g + 10 ** (lobe_db(rho, kind) / 10)
        E = E + R * g / (len(BANDS) if FREQDEP else 1) / r ** 2
    return E


def grid():
    xs = np.arange(STEP / 2, G.ROOM_W, STEP); ys = np.arange(STEP / 2, G.ROOM_D, STEP)
    X, Y = np.meshgrid(xs, ys, indexing='ij')
    return X, Y


X, Y = grid()
XY = np.column_stack([X.ravel(), Y.ravel()])
INWALL = ((XY[:, 0] >= 0.3) & (XY[:, 0] <= G.ROOM_W - 0.3) & (XY[:, 1] >= 0.3) & (XY[:, 1] <= G.ROOM_D - 0.3))


def taken_mask(s, margin=0.3):
    """cells in the box, in its corner-ward shadow, or within `margin` of the box (left stack)"""
    d = XY - s['centre']; a = np.abs(d @ s['u']) - G.BW / 2; b = np.abs(d @ s['f']) - G.BD / 2
    dist = np.hypot(np.maximum(a, 0), np.maximum(b, 0))
    near = dist <= margin
    c = s['corners']
    # corner-ward shadow: (x,y) dominated by a point of the box
    sh = np.zeros(len(XY), bool)
    for i in range(4):
        p, q = c[i], c[(i + 1) % 4]
        for w in np.linspace(0, 1, 60):
            b_ = p + w * (q - p); sh |= (XY[:, 0] <= b_[0]) & (XY[:, 1] <= b_[1])
    return near | sh


def floor_mask(yaw, keepout, pos_xy=None):
    s = G.stack(yaw); tk = taken_mask(s)
    XYm = XY.copy(); XYm[:, 0] = G.ROOM_W - XYm[:, 0]
    sm = dict(s); tkR = taken_mask_m(s)
    m = INWALL & ~tk & ~tkR
    mo = s['mouth'] if pos_xy is None else np.asarray(pos_xy)
    dL = np.hypot(XY[:, 0] - mo[0], XY[:, 1] - mo[1]); dR = np.hypot(XY[:, 0] - (G.ROOM_W - mo[0]), XY[:, 1] - mo[1])
    return m & (dL >= keepout) & (dR >= keepout)


def taken_mask_m(s):
    global XY
    keep = XY
    XY = keep.copy(); XY[:, 0] = G.ROOM_W - XY[:, 0]
    try:
        return taken_mask(s)
    finally:
        XY = keep


def evaluate(yaw, hh=36.5, hv=27.5, kind='skirt', keepout=1.0, floor_R=0.0, pos_xy=None, mask=None, ears=EARS):
    s = G.stack(yaw); mo = s['mouth'] if pos_xy is None else np.asarray(pos_xy)
    pL = np.array([mo[0], mo[1], HS]); pR = np.array([G.ROOM_W - mo[0], mo[1], HS])
    m = floor_mask(yaw, keepout, pos_xy) if mask is None else mask
    Lall, sh_area, sd_post = [], [], []
    for z in ears:
        P = np.column_stack([XY[m], np.full(m.sum(), z)])
        eL = direct(pL, yaw, 'L', P, hh, hv, kind, floor_R); eR = direct(pR, yaw, 'R', P, hh, hv, kind, floor_R)
        L = 10 * np.log10(eL + eR); Lall.append(L); sd_post.append(float(L.std()))
        sh_area.append(float((np.abs(10 * np.log10(eL / eR)) <= 3.0).sum() * STEP * STEP))
    v = np.concatenate(Lall); mean = 10 * np.log10(np.mean(10 ** (v / 10)))
    return dict(sd=float(v.std()), p10_abs=float(np.percentile(v, 10)), p10_rel=float(np.percentile(v, 10) - mean), mean=float(mean),
                shared=float(np.mean(sh_area)), area=float(m.sum() * STEP * STEP), sd_post=sd_post, mouth=[float(mo[0]), float(mo[1])])


def best_and_ties(vals, tol, lower_is_better=True):
    a = np.array(ANG); v = np.array(vals) if lower_is_better else -np.array(vals)
    b = int(np.argmin(v)); tie = a[v <= v[b] + tol]
    return int(a[b]), (int(tie.min()), int(tie.max()))


def sweep(label, **kw):
    rows = [evaluate(a, **kw) for a in ANG]
    sd = [r['sd'] for r in rows]; p10r = [r['p10_rel'] for r in rows]; p10a = [r['p10_abs'] for r in rows]; sh = [r['shared'] for r in rows]
    bs, t3 = best_and_ties(sd, 0.3); _, t5 = best_and_ties(sd, 0.5)
    bpr, tpr = best_and_ties(p10r, 2.0, False); bpa, tpa = best_and_ties(p10a, 2.0, False); bsh, tsh = best_and_ties(sh, 2.0, False)
    print(f"{label:58s} | sd best {bs:2d} ({min(sd):.2f}); tie 0.3: {t3[0]}-{t3[1]}; tie 0.5: {t5[0]}-{t5[1]} | q10 re mean best {bpr:2d} tie2dB {tpr[0]}-{tpr[1]} | q10 abs best {bpa:2d} tie2dB {tpa[0]}-{tpa[1]} | shared best {bsh:2d} ({max(sh):.1f} m2) within 2 m2: {tsh[0]}-{tsh[1]}")
    return dict(label=label, rows=rows, sd_best=bs, sd_tie03=t3, sd_tie05=t5, p10rel_best=bpr, p10abs_best=bpa, p10abs_tie=tpa, shared_best=bsh, shared_tie=tsh)


if __name__ == '__main__':
    OUT = {}
    print('REVIEWER SWEEP - whole stack rotated and pushed into the corner; direct field only unless stated; 0.1 m grid; ears 0.3/0.9/1.6 pooled; four octave bands 500 Hz-4 kHz equal weight')
    base = sweep('BASE 73x55 skirt lobe, keep-out 1.0 m from mouth'); OUT['base'] = base
    print('\nyaw | mouth x,y | floor m2 | sd | q10 re mean | q10 abs | mean | shared m2 | sd lying/seated/standing')
    for a, r in zip(ANG, base['rows']):
        print(f"{a:3d} | {r['mouth'][0]:.2f},{r['mouth'][1]:.2f} | {r['area']:.1f} | {r['sd']:.2f} | {r['p10_rel']:+.1f} | {r['p10_abs']:+.1f} | {r['mean']:+.1f} | {r['shared']:.1f} | " + '/'.join(f"{x:.2f}" for x in r['sd_post']))
    print('\nONE CHANGE AT A TIME against BASE')
    globals()['FREQDEP'] = False; OUT['single broadband lobe'] = sweep('single frequency-independent lobe (no low-band widening)'); globals()['FREQDEP'] = True
    globals()['CONV'] = 'planes'; OUT['planes convention'] = sweep('H/V combined by plane angles (harsher diagonals)'); globals()['CONV'] = 'balloon' 
    for lab, kw in (('lobe gauss (steep skirts)', dict(kind='gauss')),
                    ('lobe linear (pointed, slow)', dict(kind='linear')),
                    ('horn 66x55', dict(hh=33.0)),
                    ('horn 80x60', dict(hh=40.0, hv=30.0)),
                    ('keep-out 0.3 m (only the stack + 0.3 m strip)', dict(keepout=0.3)),
                    ('keep-out 1.5 m', dict(keepout=1.5)),
                    ('+ floor bounce, energy, R 0.8', dict(floor_R=0.8)),
                    ('lying only', dict(ears=(0.3,))),
                    ('seated only', dict(ears=(0.9,))),
                    ('standing only', dict(ears=(1.6,)))):
        OUT[lab] = sweep(lab, **kw)
    # common floor: cells valid at every yaw
    cm = np.ones(len(XY), bool)
    for a in ANG: cm &= floor_mask(a, 1.0)
    OUT['common floor'] = sweep(f'common floor ({cm.sum()*STEP*STEP:.1f} m2)', mask=cm)
    # central zone as report 35: >=1.5 m from front wall, 0.8 from rear, 0.5 from sides
    cz = (XY[:, 1] >= 1.5) & (XY[:, 1] <= G.ROOM_D - 0.8) & (XY[:, 0] >= 0.5) & (XY[:, 0] <= G.ROOM_W - 0.5)
    OUT['central zone'] = sweep('central zone only', mask=cz)
    print('\nPOSITION vs AIM (one variable at a time, common floor so the cells are identical)')
    OUT['aim only 0.76'] = sweep('aim only, mouth fixed 0.76 m from each wall', mask=cm, pos_xy=(0.76, 0.76))
    OUT['aim only 1.03'] = sweep('aim only, mouth fixed 1.03 m from each wall', mask=cm, pos_xy=(1.025, 1.025))
    OUT['aim only 0.73'] = sweep('aim only, mouth fixed 0.73 m (five-sided box at 45)', mask=cm, pos_xy=(0.73, 0.73))
    print('\n45 deg aim, mouth moved along the diagonal, common floor (position ladder)')
    for d in (0.40, 0.55, 0.73, 0.76, 1.025, 1.20):
        r = evaluate(45, pos_xy=(d, d), mask=cm)
        print(f"   mouth {d:.3f} m from each wall: sd {r['sd']:.2f}  q10 re mean {r['p10_rel']:+.1f}  q10 abs {r['p10_abs']:+.1f}  shared {r['shared']:.1f} m2")
        OUT[f'pos45_{d}'] = r
    print('\nSPREAD OF THE sd CURVE: how much does sd move across yaw 20-65 compared with across the three lobe shapes at one yaw?')
    for a in (30, 45, 60):
        v = [evaluate(a, kind=k)['sd'] for k in ('skirt', 'gauss', 'linear')]
        print(f"   yaw {a}: sd skirt/gauss/linear = " + ' / '.join(f"{x:.2f}" for x in v) + f"  (lobe spread {max(v)-min(v):.2f} dB)")
    b = base['rows']; i = {a: k for k, a in enumerate(ANG)}
    print(f"   BASE sd across yaw: 20 {b[i[20]]['sd']:.2f}, 35 {b[i[35]]['sd']:.2f}, 45 {b[i[45]]['sd']:.2f}, 50 {b[i[50]]['sd']:.2f}, 60 {b[i[60]]['sd']:.2f}, 65 {b[i[65]]['sd']:.2f}")
    json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rcov_out.json'), 'w'), indent=1)
