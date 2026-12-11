"""Reviewer's recomputation of report 51's PRIMARY (P-128S) and FALLBACK (F8-106S + corner panel).
MODELLED, nothing measured.  Inputs: own box model (rv_model.py), own 3-D flow solves (results/flow3d_*.json),
own geometry (02_geometry.py numbers).  True 90 Vrms, 27 Hz 4th-order high-pass, box-loss Q 8.35 (the value that
reproduces the recorded control), 0.1 ohm cable.  Ports as ducts WITH their half-space radiation resistance, because
report 51's duct form has it (its lumped control does not); the figure without it is printed in the sensitivity block.

Two versions of the outside air mass are carried:
  'static'  : the 3-D potential-flow result as it stands (walls, floor and the other half act as perfect mirrors at any distance)
  'wave'    : the same minus an ESTIMATE of what the distant mirrors lose at 34 Hz.  The reactive coupling to an in-phase
              source at distance R goes as cos(kR)/R, not 1/R (k = 2 pi f / c = 0.62 /m; kR = 1.0 at 1.6 m, 1.5 at 2.46 m).
              Estimated with point sources at the image positions of the mouth centres in a rigid floor + two walls.
"""
import json, math, numpy as np, rv_model as m
out = []; RES = {}
def P(s=''):
    print(s); out.append(s)
J = lambda c: json.load(open(f'results/flow3d_{c}.json'))
QL = 8.35; f = np.linspace(20, 130, 5501); K = 2 * math.pi * 34 / m.C

def wave_loss(A_each, me, others):
    """mm of end correction lost: sum over image sources of A/(4 pi) (1 - cos kR)/R.  me: (x,y,z) of my mouth centre;
    others: list of real source centres driven in phase (incl. me).  Images in x=0, y=0, z=0."""
    tot = 0.0
    for s in others:
        for sx in (1, -1):
            for sy in (1, -1):
                for sz in (1, -1):
                    q = (sx * s[0], sy * s[1], sz * s[2])
                    R = math.dist(me, q)
                    if R < 0.3: continue            # itself and the image in the adjacent wall: local, no loss
                    tot += A_each / (4 * math.pi) * (1 - math.cos(K * R)) / R
    return tot

def evaluate(label, A, V, L, Leff, d_in, n=1, ref=None):
    # n = 1: the stacked openings are adjacent and move together, so they radiate (and are damped) as ONE mouth;
    # modelling them as two independent radiators would halve the radiation loss and read about 3 % fast.
    d_out = Leff - L - d_in
    ports = [m.Port(A / n, L, d_in, d_out, rad=True) for _ in range(n)]
    o = m.run(f, V, ports, QL=QL)
    zb = o['Zbox']; fbox = float(f[np.argmax(zb)])
    fdip = m.tuning(V, ports, QL=QL)
    lump = m.fb_formula(V, ports)
    d = dict(label=label, A=A, V=V, L=L, Leff=Leff, fb_box=fbox, fb_dip=fdip, fb_lumped=float(lump), v_in=float(o['v_in'][0].max()), v_mouth=float(o['v_mouth'][0].max()),
             f_v=float(f[np.argmax(o['v_in'][0])]), x=float(o['x'][f >= 25].max() * 1e3), spl={q: float(np.interp(q, f, o['spl'])) for q in (28, 30, 34, 40, 60, 100)})
    P(f"  {label}: L {L*1e3:.0f} mm, L_eff {Leff*1e3:.0f} mm, net {V*1e3:.0f} L -> box tuning {fbox:.2f} Hz (impedance dip reads {fdip:.2f}; slug formula {lump:.2f}); peak speed {d['v_in']:.1f} m/s inner / {d['v_mouth']:.1f} mouth at {d['f_v']:.1f} Hz; cone {d['x']:.1f} mm"
      + (f"; level re reference 30/34/40 Hz {d['spl'][30]-ref['spl'][30]:+.2f}/{d['spl'][34]-ref['spl'][34]:+.2f}/{d['spl'][40]-ref['spl'][40]:+.2f} dB" if ref else ""))
    return d

def solve_L(A, Vfun, Lefffun, d_in, target=34.0):
    lo, hi = 0.25, 0.95
    for _ in range(40):
        mid = (lo + hi) / 2
        o = m.run(f, Vfun(mid), [m.Port(A, mid, d_in, Lefffun(mid) - mid - d_in)], QL=QL)
        if f[np.argmax(o['Zbox'])] > target: lo = mid
        else: hi = mid
    return (lo + hi) / 2

# ------------------------------------------------------------------ reference: rectangular box in the same duct form
A0 = 0.106908; r0 = math.sqrt(A0 / math.pi)
Lr = solve_L(A0, lambda L: 0.300, lambda L: L + 1.45 * r0, 0.85 * r0)
P("REFERENCE - rectangular box, 300 L, 604 x 177 slot, port as a duct with the study's end corrections, trimmed to 34.0 Hz")
REF = evaluate("rectangular", A0, 0.300, Lr, Lr + 1.45 * r0, 0.85 * r0, n=1)
RES['reference'] = REF
P(f"  (report 51: 600 mm, 17.0 m/s inner, 18.7 mouth, cone 14.1 mm)")
P(f"  the slot's own outside end correction, mouth on the floor: uniform-piston closed form {m.rect_piston(0.604,0.177)*1e3:.0f} mm in a plain wall, {m.rect_piston(0.604,0.354)*1e3:.0f} mm with the floor as a mirror; the study assumed 0.6 r = {0.6*r0*1e3:.0f} mm")

# ------------------------------------------------------------------ PRIMARY
P("\nPRIMARY P-128S (2 x 128 x 451.5 mm, end face).  3-D flow results, L_eff = cavity + channel + outside + tail (mm):")
for c in ('P_pair', 'P_pair_L592', 'P_pair_R192', 'P_pair_top', 'P_alone', 'P_pair_setback', 'P_alone_free'):
    j = J(c); P(f"  {c:16s} port {j['L_port']*1e3:.0f}: {j['cav']*1e3:.0f} + {j['chan']*1e3:.0f} + {j['out']*1e3:.0f} + {j['tail']*1e3:.0f} = {j['Leff']*1e3:.0f}   (outside total {1e3*(j['out']+j['tail']):.0f})")
jp, jl = J('P_pair'), J('P_pair_L592')
slopeP = (jl['Leff'] - jp['Leff']) / (jl['L_port'] - jp['L_port'])
P(f"  report 51 for comparison (490 mm): inside 610 (= 490 + 120), outside 269-291, total about 890.  Mine at 490: inside {1e3*(jp['cav']+jp['chan']-0.006):.0f}, outside {1e3*(jp['out']+jp['tail']):.0f}.")
P(f"  growth of L_eff per mm of port: {slopeP:.3f}")
AP = 2 * 0.128 * 0.4515
meA = (1.228, 0.082, 0.5); meB = (0.082, 1.228, 0.5)
wl_pair = wave_loss(AP, meA, [meA, meB]); wl_alone = wave_loss(AP, meA, [meA])
P(f"  distant-mirror loss at 34 Hz (estimate): pair {wl_pair*1e3:.0f} mm, one half driven {wl_alone*1e3:.0f} mm")
VP = lambda L: (376.5 - 0.146 * 0.921 * (L - 0.018) * 1e3) / 1e3
d_inP = jp['cav'] + jp['chan'] - jp['L_port']
cases = {
    'pair, hard corner, static': lambda L: jp['Leff'] + slopeP * (L - jp['L_port']),
    'pair, hard corner, wave': lambda L: jp['Leff'] + slopeP * (L - jp['L_port']) - wl_pair,
    'one half driven (other closed), static': lambda L: J('P_alone')['Leff'] + slopeP * (L - jp['L_port']),
    'one half driven (other closed), wave': lambda L: J('P_alone')['Leff'] + slopeP * (L - jp['L_port']) - wl_alone,
    'pair, walls 160 mm behind (rockwool = air), static': lambda L: J('P_pair_setback')['Leff'] + slopeP * (L - jp['L_port']),
    'pair, walls 160 mm behind (rockwool = air), wave': lambda L: J('P_pair_setback')['Leff'] + slopeP * (L - jp['L_port']) - wl_pair,
    'one half on a floor in the open (no walls, no partner)': lambda L: J('P_alone_free')['Leff'] + slopeP * (L - jp['L_port']),
}
P("  AS DIMENSIONED IN REPORT 51 (490 mm, 313 L).  Report: 34.0 Hz pair / 35.0 alone / 37.4 extreme; 16.2-16.6 m/s inner, 17.9-18.4 mouth; cone 14.3 mm")
RES['primary_490'] = {k: evaluate(k, AP, VP(0.49), 0.49, fn(0.49), d_inP, ref=REF) for k, fn in cases.items()}
P("  LENGTH THAT GIVES 34.0 Hz (box tuning):")
RES['primary_34'] = {}
for k in list(cases)[:6]:
    L = solve_L(AP, VP, cases[k], d_inP)
    RES['primary_34'][k] = evaluate(k, AP, VP(L), L, cases[k](L), d_inP, ref=REF)
P("  TRIM TABLE (pair in the hard corner): length -> tuning static / wave  (report 51's central estimate in brackets)")
rep = {400: 35.4, 440: 34.8, 490: 34.0, 540: 33.3, 590: 32.6, 640: 32.0, 690: 31.4}
tt = {}
for Lmm, r51 in rep.items():
    L = Lmm / 1e3; row = []
    for k in list(cases)[:2]:
        o = m.run(f, VP(L), [m.Port(AP, L, d_inP, cases[k](L) - L - d_inP)], QL=QL); row.append(float(f[np.argmax(o['Zbox'])]))
    tt[Lmm] = row; P(f"    {Lmm}: {row[0]:.1f} / {row[1]:.1f}   [{r51}]   net {VP(L)*1e3:.0f} L")
RES['primary_trim'] = tt
Lq = 0.49; dq_out = cases['pair, hard corner, wave'](Lq) - Lq - d_inP
P(f"  first pipe resonance of the port (490 mm): bare c/2L {m.C/2/Lq:.0f} Hz; with the low-frequency end masses as extra length c/2L_eff {m.C/2/cases['pair, hard corner, wave'](Lq):.0f} Hz; duct with mass-loaded ends (inside {d_inP*1e3:.0f}, outside {dq_out*1e3:.0f} mm) {m.pipe_resonance(Lq, d_inP, dq_out):.0f} Hz; with only the local end air (inside {d_inP*1e3:.0f}, outside 116 mm = free-standing value) {m.pipe_resonance(Lq, d_inP, 0.116):.0f} Hz")
RES['primary_pipe'] = dict(bare=m.C / 2 / Lq, loaded=float(m.pipe_resonance(Lq, d_inP, dq_out)), local=float(m.pipe_resonance(Lq, d_inP, 0.116)))
P(f"  what each neighbour is worth at 490 mm (box tuning, static unless stated):")
fbv = {k: v['fb_box'] for k, v in RES['primary_490'].items()}
P(f"    room walls + corner (one half, open floor -> one half in the hard corner): {fbv['one half on a floor in the open (no walls, no partner)']:.1f} -> {fbv['one half driven (other closed), static']:.1f} Hz")
P(f"    the other half driven too: {fbv['one half driven (other closed), static']:.1f} -> {fbv['pair, hard corner, static']:.1f} Hz static; {fbv['one half driven (other closed), wave']:.1f} -> {fbv['pair, hard corner, wave']:.1f} Hz with the wave estimate")
P(f"    hard wall 160 mm further back (transparent rockwool): {fbv['pair, hard corner, static']:.1f} -> {fbv['pair, walls 160 mm behind (rockwool = air), static']:.1f} Hz")
a, b = 0.128, 0.921
# floor: slot a x b whose lower edge is g = 43 mm above the floor.  Mutual term with the floor image by superposition of closed forms.
def I_rect(a, b):  return m.rect_piston(a, b) * 2 * math.pi * a * b          # double integral of 1/R over an a x b rectangle with itself
g = 0.043
I_mut = (I_rect(a, 2 * b + 2 * g) - 2 * I_rect(a, b + 2 * g) + I_rect(a, 2 * g)) / 2    # rectangle with its mirror image across a 2g gap
d_floor = I_mut / (2 * math.pi * a * b)
P(f"    floor (closed form, 128 x 921 slot in a plain wall, lower edge 43 mm above a rigid floor): {m.rect_piston(a,b)*1e3:.0f} -> {(m.rect_piston(a,b)+d_floor)*1e3:.0f} mm, +{d_floor*1e3:.0f} mm = {-0.5*d_floor/0.83*34:+.2f} Hz")
RES['floor_mm'] = d_floor

# ------------------------------------------------------------------ FALLBACK
P("\nFALLBACK F8-106S + corner panel (2 x 106 x 451.5 mm, front face at the dividing wall).  3-D flow results:")
for c in ('F_pair', 'F_pair_L530', 'F_alone_nowall'):
    j = J(c); P(f"  {c:16s} port {j['L_port']*1e3:.0f}: {j['cav']*1e3:.0f} + {j['chan']*1e3:.0f} + {j['out']*1e3:.0f} + {j['tail']*1e3:.0f} = {j['Leff']*1e3:.0f}   (outside total {1e3*(j['out']+j['tail']):.0f})")
jf, jf2 = J('F_pair'), J('F_pair_L530')
slopeF = (jf2['Leff'] - jf['Leff']) / (jf2['L_port'] - jf['L_port'])
P(f"  report 51 for comparison (420 mm): inside about 551, outside 252-273.  Mine at 420: inside {1e3*(jf['cav']+jf['chan']-0.004):.0f}, outside {1e3*(jf['out']+jf['tail']):.0f}.  Growth per mm {slopeF:.3f}")
AF = 2 * 0.106 * 0.4515
c1 = (0.7295 - 0.05, 0.7295 + 0.05, 0.5); c2 = (0.7295 + 0.05, 0.7295 - 0.05, 0.5)     # the two halves' mouth clusters, either side of the diagonal
wl_F = wave_loss(AF, c1, [c1, c2])
P(f"  distant-mirror loss at 34 Hz (estimate): {wl_F*1e3:.0f} mm")
VF = lambda L: (376.5 - 0.124 * 0.921 * (L - 0.036) * 1e3 - 43.7) / 1e3
d_inF = jf['cav'] + jf['chan'] - jf['L_port']
casesF = {
    'pair, hard corner, static': lambda L: jf['Leff'] + slopeF * (L - jf['L_port']),
    'pair, hard corner, wave': lambda L: jf['Leff'] + slopeF * (L - jf['L_port']) - wl_F,
    'one half on a floor in the open (no walls, no partner)': lambda L: J('F_alone_nowall')['Leff'] + slopeF * (L - jf['L_port']),
}
P("  AS DIMENSIONED IN REPORT 51 (420 mm, 288 L).  Report: 34.1 Hz pair / 36.7 alone / 37.5 open floor; 18.7-19.2 m/s inner, 20.2-20.7 mouth")
RES['fallback_420'] = {k: evaluate(k, AF, VF(0.42), 0.42, fn(0.42), d_inF, ref=REF) for k, fn in casesF.items()}
P("  LENGTH THAT GIVES 34.0 Hz:")
RES['fallback_34'] = {}
for k in list(casesF)[:2]:
    L = solve_L(AF, VF, casesF[k], d_inF)
    RES['fallback_34'][k] = evaluate(k, AF, VF(L), L, casesF[k](L), d_inF, ref=REF)
    P(f"      inner end of the partition then {(1006.2-142-L*1e3)/math.sqrt(2):.0f} mm from the wall-side panel, {698-L*1e3:.0f} mm from the corner panel (rule in report 51: at least 106)")
Lq = 0.42; dq = casesF['pair, hard corner, wave'](Lq) - Lq - d_inF
P(f"  first pipe resonance (420 mm): bare c/2L {m.C/2/Lq:.0f} Hz; c/2L_eff {m.C/2/casesF['pair, hard corner, wave'](Lq):.0f} Hz; mass-loaded ends {m.pipe_resonance(Lq, d_inF, dq):.0f} Hz")
RES['fallback_pipe'] = dict(bare=m.C / 2 / Lq, loaded=float(m.pipe_resonance(Lq, d_inF, dq)))

# ------------------------------------------------------------------ report 50's 5a as dimensioned
P("\nREPORT 50's 5a AS DIMENSIONED (1 x 116 x 921, 669 mm, 296 L) with my primary-channel air masses (width effect ignored):")
A5 = 0.116 * 0.921
RES['5a_669'] = {k: evaluate(k, A5, 0.2962, 0.669, cases[k](0.669), d_inP, n=1, ref=REF) for k in list(cases)[:2]}
P("  (report 51: 30.5 Hz)")

# ------------------------------------------------------------------ sensitivity of the speed figures
P("\nSENSITIVITY of the primary's peak speed (490 mm, pair/wave):")
Leff = cases['pair, hard corner, wave'](0.49)
for lab, kw in (("as above", {}), ("box-loss Q 7", dict(QL=7.0)), ("box-loss Q 15", dict(QL=15.0)), ("no cable resistance", dict(Rs=0.0)), ("driver set from Fs/Qes/Qms/Vas", dict(drv=m.driver('FQ')))):
    kk = dict(QL=QL); kk.update(kw)
    o = m.run(f, VP(0.49), [m.Port(AP, 0.49, d_inP, Leff - 0.49 - d_inP, rad=True)], **kk)
    P(f"    {lab}: {o['v_in'][0].max():.1f} m/s inner")
o = m.run(f, VP(0.49), [m.Port(AP, 0.49, d_inP, Leff - 0.49 - d_inP, rad=False)], QL=QL)
P(f"    without the port's radiation resistance: {o['v_in'][0].max():.1f} m/s inner")
json.dump(RES, open('results/04_designs.json', 'w'), indent=1, default=float)
open('results/04_designs.txt', 'w').write("\n".join(out) + "\n")
