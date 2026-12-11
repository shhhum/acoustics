"""Port designs for one half of the five-sided corner sub base.  2026-12-11, 'design' engineer.
MODELLED, nothing measured.  Run after 01_control.py and 02_interior.py.

Model: vented-box circuit of ../envelope/model.py (copied unmodified as model_copy_of_envelope.py; control in
01_control.py), ports as lossless ducts ('distributed'), box-loss Q 8.35, true 90 Vrms, 27 Hz BW4 high-pass.
Inside end of each port: plan-view potential-flow solve (02_interior.py) for the full-height ports, textbook
1.0 r for the others.  Outside end: radiation-mass integral with floor / wall / partner images (lib.py).
Net air volume = 376.5 L (gross 402.6 - driver 16 - bracing 10.1; geometry of report 50, re-run here)
minus port air and port panels inside the box.

Outside-end scenarios
  'central' : both halves assembled in the room corner and driven together, floor rigid, room wall rigid,
              end face treated as halfway between a big flat baffle and one that stops after 0.25 m
  'max'     : as central but the end face treated as a big flat baffle (largest end correction, lowest tuning)
  'min'     : one half alone, room wall beside the mouth NOT acting as a mirror (soft rockwool), short baffle
              (smallest end correction, highest tuning)
"""
import json, math, sys, numpy as np
import model_copy_of_envelope as m
import geom_copy_of_layouts as G
import lib
QL = 8.35; V90 = 90.0; HPF = 27.0
VOL = G.volumes(); AVAIL = VOL['avail']; HIN = G.H_IN; TP = G.T_PLY; TB = G.T_BAFFLE
FEET = 0.025                               # assumed height of the feet (README: 25 mm) -> floor is 25 mm below the box
INT = json.load(open('results/02_interior.json'))
log = []
def P(s=''):
    print(s); log.append(s); sys.stdout.flush()

def leff_in(fam, w, x):
    """interpolate the 2-D result: linear in x (L or s) and in w."""
    rows = INT[fam]; key = 's' if fam == 'F11' else 'L'
    ws = sorted({r['w'] for r in rows})
    def at(w_):
        rr = sorted([r for r in rows if r['w'] == w_], key=lambda r: r[key])
        xs = [r[key] for r in rr]
        cf = np.polyfit(xs, [r['Leff_in'] for r in rr], 2); cd = np.polyfit(xs, [r['L_duct'] for r in rr], 1)
        return np.polyval(cf, x), np.polyval(cd, x)
    a = [at(w_) for w_ in ws]
    Le = np.interp(w, ws, [v[0] for v in a]) if ws[0] <= w <= ws[-1] else np.polyval(np.polyfit(ws, [v[0] for v in a], 1), w)
    Ld = np.interp(w, ws, [v[1] for v in a]) if ws[0] <= w <= ws[-1] else np.polyval(np.polyfit(ws, [v[1] for v in a], 1), w)
    return float(Le), float(Ld)

# ------------------------------------------------------------------ outside end corrections
def far_points(S, Rs):
    return [(S, R) for R in Rs]
def dout_P(w, shelf, scen):
    """end-face mouth(s): u = distance from the room-wall surface, z = height above the floor."""
    z0, z1 = FEET + G.Z0, FEET + G.Z1
    if shelf:
        zm = (z0 + z1) / 2
        mouths = [(TP, TP + w, z0, zm - TP / 2), (TP, TP + w, zm + TP / 2, z1)]
    else:
        mouths = [(TP, TP + w, z0, z1)]
    fl = lib.mirror(mouths, 'z')
    wallim = lib.mirror(mouths + fl, 'u')
    S = sum((a[1] - a[0]) * (a[3] - a[2]) for a in mouths)
    # distant in-phase sources, pair assembled in the room corner: own images in the far wall (4 x S at 2.46 m),
    # the other half's mouth cluster (4 x S at 1.62 m) and its images in my wall (4 x S at 1.70 m)
    pair = far_points(S, [2.46] * 4 + [1.62] * 4 + [1.70] * 4)
    if scen == 'max':
        return lib.outer_endcorr(mouths, fl + wallim, pair, far=1.0)
    if scen == 'central':
        a = lib.outer_endcorr(mouths, fl + wallim, pair, far=1.0); b = lib.outer_endcorr(mouths, fl + wallim, pair, far=0.67)
        return [(x + y) / 2 for x, y in zip(a, b)]
    if scen == 'alone':      # one half alone in the corner, walls rigid
        a = lib.outer_endcorr(mouths, fl + wallim, far_points(S, [2.46] * 4), far=1.0); b = lib.outer_endcorr(mouths, fl + wallim, far_points(S, [2.46] * 4), far=0.67)
        return [(x + y) / 2 for x, y in zip(a, b)]
    if scen == 'min':
        return lib.outer_endcorr(mouths, fl, [], far=0.67)
def dout_front(mouths_t_z, scen, wall_R=(1.46, 1.46, 2.06), near_wall_pts=()):
    """front-face mouths: u = t (distance from the dividing plane), z above the outer bottom -> shifted by the feet."""
    mouths = [(a, b, c + FEET, d + FEET) for a, b, c, d in mouths_t_z]
    fl = lib.mirror(mouths, 'z')
    S = sum((a[1] - a[0]) * (a[3] - a[2]) for a in mouths)
    if scen == 'min':        # one half alone, away from the corner walls
        return lib.outer_endcorr(mouths, fl, [])
    partner = lib.mirror(mouths + fl, 'u')
    # images of the pair (2 mouths + floor images = 4 x S) in the two room walls and in both
    pts = far_points(S, [R for R in wall_R for _ in range(4)]) + list(near_wall_pts)
    if scen == 'alone':
        return lib.outer_endcorr(mouths, fl, far_points(S, [R for R in wall_R for _ in range(2)]) + list(near_wall_pts))
    return lib.outer_endcorr(mouths, fl + partner, pts)

# ------------------------------------------------------------------ box solve helpers
FF = np.linspace(20, 130, 5501)
# Reference = the rectangular box "as intended": 300 L, slot 0.106908 m2, study end corrections, tuned to 34.0 Hz.
# For a like-for-like comparison its port is put in the SAME duct form as the new designs, with the length
# trimmed so that it still tunes to 34.0 Hz (the lumped as-designed curve is printed too, for the record).
def _ref_len():
    lo, hi = 0.4, 0.7
    for _ in range(30):
        mid = (lo + hi) / 2
        if m.fb_actual(0.300, [m.port(0.106908, mid, kind='distributed')], QL=QL, fb_for_QL=34.0) > 34.0: lo = mid
        else: hi = mid
    return (lo + hi) / 2
L_REF_DUCT = _ref_len()
REF_PORTS = [m.port(0.106908, L_REF_DUCT, kind='distributed')]
REF = m.solve(FF, 0.300, REF_PORTS, V=V90, hpf=HPF, QL=QL, fb_for_QL=34.0)
def make_ports(areas, Ld, din, douts):
    return [m.port(a, Ld, d_in=din, d_out=do, kind='distributed') for a, do in zip(areas, douts)]
def tuning(V, ports):
    return float(m.fb_actual(V, ports, QL=QL, fb_for_QL=34.0))
def evaluate(V, ports):
    o = m.solve(FF, V, ports, V=V90, hpf=HPF, QL=QL, fb_for_QL=34.0)
    band = (FF >= 25) & (FF <= 120)
    diff = o['spl'] - REF['spl']
    f_at = lambda q: float(np.interp(q, FF, diff))
    zel = o['Zel']; f = FF
    imin = np.argmin(np.where((f > 25) & (f < 45), zel, 1e9)); ilo = np.argmax(np.where(f < f[imin], zel, 0)); ihi = np.argmax(np.where((f > f[imin]) & (f < 110), zel, 0))
    return dict(v_in=[float(v.max()) for v in o['v_in']], v_mouth=[float(v.max()) for v in o['v_mouth']],
                z_marks=dict(f_low_peak=float(f[ilo]), z_low_peak=float(zel[ilo]), f_min=float(f[imin]), z_min=float(zel[imin]), f_high_peak=float(f[ihi]), z_high_peak=float(zel[ihi])),
                f_v=float(FF[np.argmax(o['v_in'][0])]), x_max_mm=float(o['x'][FF >= 25].max() * 1e3),
                spl={q: float(np.interp(q, FF, o['spl'])) for q in (28, 30, 34, 40, 50, 60, 80, 100, 120)},
                d_spl={q: f_at(q) for q in (25, 28, 30, 34, 40, 50, 60, 80, 100, 120)},
                d_min=float(diff[band].min()), d_max=float(diff[band].max()),
                f_dmin=float(FF[band][np.argmin(diff[band])]), f_dmax=float(FF[band][np.argmax(diff[band])]))

class Design:
    def __init__(s, name, fam, w, shelf, n_h=None):
        s.name, s.fam, s.w, s.shelf = name, fam, w, shelf
        s.fill = 0.0                               # box volume deliberately blocked off (m3)
        s.hs = [(HIN - TP) / 2] * 2 if shelf else [HIN]
        s.areas = [w * h for h in s.hs]; s.A = sum(s.areas)
    def geom(s, x):
        """x = physical length L (P, F8) or angled-partition length s (F11).  Returns Leff_in, L_duct, net volume."""
        Le, Ld = leff_in(s.fam, s.w, x)
        if s.fam == 'P':
            Li = x - TP; used = (s.w + TP) * HIN * Li
        elif s.fam == 'F8':
            Li = x - TB; used = (s.w + TP) * HIN * Li
        else:
            row = min(INT['F11'], key=lambda r: abs(r['w'] - s.w))
            used = (Ld - TB) * s.w * HIN + (row['knee_d'] - TB + x) * TP * HIN
        return Le, Ld, AVAIL - used - s.fill
    def douts(s, scen):
        if s.fam == 'P': return dout_P(s.w, s.shelf, scen)
        if s.fam == 'F8':
            z0, z1 = G.Z0, G.Z1; zm = (z0 + z1) / 2
            ms = [(TP, TP + s.w, z0, zm - TP / 2), (TP, TP + s.w, zm + TP / 2, z1)] if s.shelf else [(TP, TP + s.w, z0, z1)]
            return dout_front(ms, scen)
        if s.fam == 'F11':
            # mouth at the outer end of the baffle; u measured from the dividing plane: t = 0.600 .. 0.600 + w
            z0, z1 = G.Z0, G.Z1; zm = (z0 + z1) / 2
            ms = [(0.600, 0.600 + s.w, z0, zm - TP / 2), (0.600, 0.600 + s.w, zm + TP / 2, z1)] if s.shelf else [(0.600, 0.600 + s.w, z0, z1)]
            S = s.A
            near = [(S, 0.53), (S, 1.13)]        # image of the mouth (and of its floor image) in the room wall 0.26 m away
            return dout_front(ms, scen, wall_R=(2.4,), near_wall_pts=near if scen != 'min' else ())
    def ports(s, x, scen):
        Le, Ld, V = s.geom(x)
        return V, make_ports(s.areas, Ld, Le - Ld, s.douts(scen))
    def fb(s, x, scen='central'):
        V, pp = s.ports(x, scen); return tuning(V, pp)
    def solve_x(s, fb_target=34.0, scen='central', lo=None, hi=None):
        lo = lo if lo is not None else (0.05 if s.fam != 'F11' else 0.0)
        hi = hi if hi is not None else (0.95 if s.fam != 'F11' else 0.6)
        do = s.douts(scen)
        def f(x):
            Le, Ld, V = s.geom(x)
            return tuning(V, make_ports(s.areas, Ld, Le - Ld, do)) - fb_target
        if f(lo) < 0: return None
        if f(hi) > 0: return None
        for _ in range(22):
            mid = (lo + hi) / 2
            if f(mid) > 0: lo = mid
            else: hi = mid
        return (lo + hi) / 2

RES = {}
# ------------------------------------------------------------------ 0. reference line
rl = evaluate(0.300, [m.port(0.106908, 0.6512)])
P("REFERENCE rectangular box AS DESIGNED (300 L, 34.0 Hz, 0.1069 m2, 651 mm, lumped, study end corrections), true 90 V, 27 Hz high-pass:")
P(f"  port peak {rl['v_in'][0]:.2f} m/s at {rl['f_v']:.1f} Hz; cone max {rl['x_max_mm']:.1f} mm; level " + " ".join(f"{q}:{v:.1f}" for q, v in rl['spl'].items()))
r0 = evaluate(0.300, REF_PORTS)
P(f"SAME BOX with the port as a duct, trimmed to 34.0 Hz ({L_REF_DUCT*1e3:.0f} mm) = the like-for-like reference for everything below:")
P(f"  port peak {r0['v_in'][0]:.2f} m/s at the inner end, {r0['v_mouth'][0]:.2f} m/s at the mouth, at {r0['f_v']:.1f} Hz; cone max {r0['x_max_mm']:.1f} mm; level " + " ".join(f"{q}:{v:.1f}" for q, v in r0['spl'].items()))
RES['reference_lumped'] = rl; RES['reference'] = r0

# ------------------------------------------------------------------ 1. outside end corrections
P("\nOUTSIDE END CORRECTIONS (mm per port; k = d / r, r = radius of a circle with the area of one port)")
for nm, d in (('P w116 no shelf', Design('', 'P', 0.116, False)), ('P w116 shelf', Design('', 'P', 0.116, True)), ('P w124 shelf', Design('', 'P', 0.124, True)),
              ('F8 w106 shelf', Design('', 'F8', 0.106, True)), ('F11 w116 shelf', Design('', 'F11', 0.116, True))):
    for scen in ('min', 'alone', 'central', 'max'):
        if scen == 'max' and d.fam != 'P': continue
        do = d.douts(scen)
        P(f"  {nm:16s} {scen:8s}: " + ", ".join(f"{x*1e3:.0f} (k {x/math.sqrt(a/math.pi):.2f})" for x, a in zip(do, d.areas)))

# ------------------------------------------------------------------ 2. primary family scan
P("\nFAMILY P - end-face mouth, channel along the wall-side panel, WITH mid-height shelf (two stacked ports per half)")
P("  width  area m2   length for 34 Hz: study-convention | central | min d_out | max d_out    net air L (central)   peak speed m/s (central)   motor clearance mm (250 / 300 mm magnet guess)")
scan = []
for w in (0.110, 0.116, 0.120, 0.124, 0.128, 0.132, 0.136):
    d = Design('', 'P', w, True)
    # study convention: lumped, 1.45 r of ONE port of the total area (adjacent mouths act as one), volume consistent
    Ls = None
    for i in range(100, 1400):
        L = i / 1000; V = AVAIL - (w + TP) * HIN * (L - TP)
        if V > 0.05 and m.fb_lumped(V, [m.port(d.A, L)]) <= 34.0: Ls = L; break
    Lc, Lmin, Lmax = d.solve_x(scen='central'), d.solve_x(scen='min'), d.solve_x(scen='max')
    V, pp = d.ports(Lc, 'central'); e = evaluate(V, pp)
    clr = 0.201 - w - TP
    P(f"  {w*1e3:5.0f}  {d.A:.4f}   {('%.0f' % (Ls*1e3)) if Ls else 'none':>5} | {Lc*1e3:.0f} | {Lmin*1e3:.0f} | {Lmax*1e3:.0f}        {V*1e3:.0f}        {max(e['v_in']):.1f} (upper/lower {e['v_in'][1]:.1f}/{e['v_in'][0]:.1f})      {clr*1e3:.0f} / {clr*1e3-25:.0f}")
    scan.append(dict(w=w, A=d.A, L_study=Ls, L_central=Lc, L_min_dout=Lmin, L_max_dout=Lmax, V=V, v=max(e['v_in'])))
RES['P_scan'] = scan

# ------------------------------------------------------------------ 3. the candidates, full treatment
def report(d, x, label):
    V, pp = d.ports(x, 'central'); e = evaluate(V, pp)
    Le, Ld, _ = d.geom(x)
    fbs = {sc: d.fb(x, sc) for sc in (('min', 'alone', 'central', 'max') if d.fam == 'P' else ('min', 'alone', 'central'))}
    P(f"\n{label}")
    P(f"  ports {len(d.areas)} x {d.w*1e3:.0f} x {d.hs[0]*1e3:.1f} mm, total area {d.A:.4f} m2; x = {x*1e3:.0f} mm; duct length {Ld*1e3:.0f} mm; inside effective length {Le*1e3:.0f} mm (inner end correction {1e3*(Le-Ld):.0f})")
    P(f"  outside end correction (central): " + ", ".join(f"{p['d_out']*1e3:.0f}" for p in pp) + f" mm;  net air {V*1e3:.1f} L;  pipe resonance c/2L(duct) {m.C/2/Ld:.0f} Hz")
    P("  tuning: " + ", ".join(f"{k} {v:.1f} Hz" for k, v in fbs.items()))
    P(f"  peak air speed, true 90 V: " + " / ".join(f"{v:.1f}" for v in e['v_in']) + f" m/s at {e['f_v']:.1f} Hz (inner end; mouth " + " / ".join(f"{v:.1f}" for v in e['v_mouth']) + f"); on the recorded 81.75 V basis: {max(e['v_in'])*81.75/90:.1f}")
    P(f"  cone max above 25 Hz {e['x_max_mm']:.1f} mm (rectangular: {r0['x_max_mm']:.1f})")
    z = e['z_marks']
    P(f"  impedance landmarks (small signal): lower hump {z['z_low_peak']:.0f} ohm at {z['f_low_peak']:.1f} Hz, dip {z['z_min']:.1f} ohm at {z['f_min']:.1f} Hz, upper hump {z['z_high_peak']:.0f} ohm at {z['f_high_peak']:.1f} Hz")
    if len(pp) == 2:
        P(f"  test with ONE of the two ports blocked: tuning {tuning(V, pp[:1]):.1f} Hz (lower open) / {tuning(V, pp[1:]):.1f} Hz (upper open) - should be equal within ~0.5 Hz")
    P("  level re rectangular design, dB: " + " ".join(f"{q}:{v:+.2f}" for q, v in e['d_spl'].items()) + f"   (25-120 Hz: min {e['d_min']:+.2f} at {e['f_dmin']:.0f} Hz, max {e['d_max']:+.2f} at {e['f_dmax']:.0f} Hz)")
    # trim sensitivity
    sens = (d.fb(x + 0.05, 'central') - d.fb(x - 0.05, 'central')) / 100
    P(f"  trim sensitivity: {sens*10:+.2f} Hz per 10 mm of length")
    # loss estimate with K = 1 (plain edges)
    ppk = [dict(p, K=1.0) for p in pp]
    ok = m.solve(FF, V, ppk, V=V90, hpf=HPF, QL=QL, fb_for_QL=34.0); ol = m.solve(FF, V, pp, V=V90, hpf=HPF, QL=QL, fb_for_QL=34.0)
    b = (FF >= 30) & (FF <= 40)
    P(f"  estimated output lost to port turbulence at full drive, 30-40 Hz (K = 1, order of magnitude): {np.max(ol['spl'][b]-ok['spl'][b]):.1f} dB")
    return dict(label=label, family=d.fam, w=d.w, shelf=d.shelf, n_ports=len(d.areas), port_h=d.hs[0], area=d.A, x=x, L_duct=Ld, Leff_in=Le,
                d_out=[p['d_out'] for p in pp], V_net=V, tuning=fbs, eval=e, sens_Hz_per_mm=sens)

W_P = 0.128
dP = Design('PRIMARY', 'P', W_P, True); xP = dP.solve_x()
RES['primary'] = report(dP, round(xP, 2), f"PRIMARY  P-{W_P*1e3:.0f}S: two stacked ports on the end face, {W_P*1e3:.0f} wide, shelf at mid height (exact length for 34.0 Hz central: {xP*1e3:.0f} mm; rounded)")
for dx in (-0.10, -0.05, 0.05, 0.10, 0.15, 0.20):
    x = round(xP, 2) + dx; V, pp = dP.ports(x, 'central')
    P(f"    length {x*1e3:.0f}: central tuning {tuning(V, pp):.1f} Hz, net air {V*1e3:.0f} L; if the outside end correction is at its 'min' {dP.fb(x,'min'):.1f} Hz, at its 'max' {dP.fb(x,'max'):.1f} Hz")
d5a = Design('5a', 'P', 0.116, False); x = d5a.solve_x()
RES['5a_realistic'] = report(d5a, x, "5a of report 50 (one 116 x 921 opening, no shelf) at the length that really gives 34 Hz")
RES['5a_as_report50'] = report(d5a, 0.669, "5a exactly as report 50 dimensioned it (669 mm long)")
d5b = Design('5b', 'P', 0.118, True)
RES['5b_as_report50'] = report(d5b, 0.672, "5b exactly as report 50 dimensioned it (2 x 118 x 451, 672 mm long)")
dF8 = Design('F8', 'F8', 0.106, True); xF8 = dF8.solve_x()
RES['fallback_F8'] = report(dF8, round(xF8, 2), f"F8-106S: two stacked slots on the front face against the dividing wall (exact {xF8*1e3:.0f} mm; rounded)")
dF8b = Design('F8', 'F8', 0.106, True); dF8b.fill = 0.045; xb = dF8b.solve_x()
RES['F8_filled'] = report(dF8b, round(xb, 2), f"F8-106S with 45 L of the box blocked off (e.g. the sharp corner closed by a panel) to bring the air back to about 300 L (exact {xb*1e3:.0f} mm; rounded)")
RES['8a_as_report50'] = report(Design('8a', 'F8', 0.106, False), 0.544, "8a exactly as report 50 dimensioned it (106 x 921, 544 mm long)")
dF11 = Design('F11', 'F11', 0.116, True); xF11 = dF11.solve_x()
if xF11 is None:
    P("\nF11 (front mouth at the outer end, 45-degree turn): NO angled-partition length gives 34 Hz in the central case -")
    for s_ in (0.0, 0.05, 0.10, 0.20):
        P(f"    s = {s_*1e3:.0f} mm -> central tuning {dF11.fb(s_):.1f} Hz, net air {dF11.geom(s_)[2]*1e3:.0f} L")
else:
    RES['F11'] = report(dF11, round(xF11, 2), f"F11-116S: front-face mouth at the outer end, 45-degree turn (angled partition exact {xF11*1e3:.0f} mm; rounded)")
RES['11a_as_report50'] = report(Design('11a', 'F11', 0.116, False), 0.30, "11a roughly as report 50 dimensioned it (angled partition ~300 mm, total centre line 0.71 m)")

# ------------------------------------------------------------------ 4. the other fitting layouts of report 50 (not full-height: textbook inner end 1.0 r)
P("\nOTHER FITTING LAYOUTS OF REPORT 50 (front face; inner end correction 1.0 r assumed, outer computed with floor + partner + wall images)")
def other(label, w, h, zs, n, driver_note):
    a = w * h; r = math.sqrt(a / math.pi)
    ms = [(TP, TP + w, z, z + h) for z in zs]
    do = dout_front(ms, 'central')
    def build(L):
        V = AVAIL - n * (L - TB) * (w + TP) * (h + TP)
        return V, [m.port(a, L, d_in=1.0 * r, d_out=d_, kind='distributed') for d_ in do]
    lo, hi = 0.04, 0.9
    for _ in range(22):
        mid = (lo + hi) / 2; V, pp = build(mid)
        if tuning(V, pp) > 34.0: lo = mid
        else: hi = mid
    L = (lo + hi) / 2; V, pp = build(L); e = evaluate(V, pp)
    P(f"  {label}: {n} x {w*1e3:.0f} x {h*1e3:.0f}, area {n*a:.4f} m2, real length {L*1e3:.0f} mm (report 50: study convention), net air {V*1e3:.0f} L, peak speed " + " / ".join(f"{v:.1f}" for v in e['v_in']) + f" m/s, level re rect 30/34/40 Hz {e['d_spl'][30]:+.2f}/{e['d_spl'][34]:+.2f}/{e['d_spl'][40]:+.2f} dB; {driver_note}")
    return dict(label=label, n=n, w=w, h=h, area=n * a, L=L, V_net=V, eval=e)
RES['layout2'] = other("layout 2 (below + above the driver, at the dividing wall)", 0.170, 0.265, [G.Z0, G.Z1 - 0.265], 2, "driver at the outer end")
RES['layout1'] = other("layout 1 (one narrow tall floor port at the dividing wall)", 0.225, 0.390, [G.Z0], 1, "driver raised and moved out")
RES['layout2c'] = other("layout 2, driver centred", 0.245, 0.170, [G.Z0, G.Z1 - 0.170], 2, "driver centred")

json.dump(RES, open('results/03_designs.json', 'w'), indent=1, default=float)
open('results/03_designs.txt', 'w').write("\n".join(log) + "\n")
