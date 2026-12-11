"""followup7/footprint: 28-100 Hz room response of the four 21-inch drivers versus stack yaw.

Model = the study's modal room model, UNCHANGED (fs.py + control/ copied from followup4/frontsubs; control re-run
in step0_control.py is byte-identical to the recorded output). Sources are omnidirectional points, so yaw acts on
the bass ONLY through where the drivers end up (geo.drivers). One variable at a time:
  L0  control: study layout A1 (two boxes per front corner, x 0.50 / 1.21, y 0.78) - must reproduce step1_layouts.txt
  L1  A1 -> rigid stack at yaw 0 pushed into the corner (x 0.37 / 1.08, y 0.78): position change only
  L2  yaw sweep 0-90, stack pushed into the corner (positions move)
  L3  isolation: spin the driver pair about a FIXED baffle centre (the yaw-45 one) - separates "pair orientation"
      from "stack position"
  L4  sensitivities at each yaw: driver height 0.49 m, acoustic centre at the box centre, walls x2 admittance, 16x16 grid
  L5  what the corner-filling (5-sided) box does at 45 deg: baffle 0.42 m nearer the corner
"""
import numpy as np, json, os, sys
from fs import *
import geo

Rm = room('new', 'P')
FB = np.arange(28., 100.01, 1.0)                 # band for the task: 28-100 Hz
LOW = FB <= 50; HIGH = FB > 50

def srcs_from(th, z_sub=geo.Z_SUB, out=geo.SRC_OUT):
    d = geo.drivers(th, z_sub=z_sub, out=out); L = [d['sub21_a'], d['sub21_b']]
    return [(tuple(p), 1) for p in L] + [(tuple(geo.mirror(p)), 1) for p in L]

def band(Rmod, srcs, n=8):
    S = S_pool(n); h = Rmod.H(FB, norm(srcs), S); Ld = 20 * np.log10(np.abs(h) / p_half(FB)[:, None])
    G = pm(Ld); sd = Ld.std(1); dec = G - np.percentile(Ld, 10, axis=1)
    rel = Ld - G[:, None]                                    # each position re the position average, per frequency
    seat_band = rel.mean(0)                                  # band-mean level of each position re the average (dB)
    seat_low = rel[LOW].mean(0)
    i = int(np.argmin(seat_band)); j = int(np.argmin(seat_low)); k = np.unravel_index(np.argmin(rel), rel.shape)
    return dict(G_band=float(G.mean()), G_low=float(G[LOW].mean()), G_high=float(G[HIGH].mean()),
                sd_band=float(sd.mean()), sd_low=float(sd[LOW].mean()), sd_high=float(sd[HIGH].mean()),
                dec_band=float(dec.mean()), dec_low=float(dec[LOW].mean()), dec_high=float(dec[HIGH].mean()),
                seat_sd_bandmean=float(seat_band.std()),    # spread of the band-averaged level between positions
                worst_seat=dict(xyz=[round(float(v), 2) for v in S[i]], level_re_avg=float(seat_band[i])),
                worst_seat_28_50=dict(xyz=[round(float(v), 2) for v in S[j]], level_re_avg=float(seat_low[j])),
                deepest_null=dict(f=float(FB[k[0]]), xyz=[round(float(v), 2) for v in S[k[1]]], level_re_avg=float(rel[k])),
                G_curve=[round(float(v), 2) for v in G], sd_curve=[round(float(v), 2) for v in sd], dec_curve=[round(float(v), 2) for v in dec])

def full(Rmod, srcs, hr=True):
    e8 = evenness(Rmod, srcs, 8); b = band(Rmod, srcs)
    r = dict(dec8=e8['dec'].tolist(), sd8=e8['sd'].tolist(), G8=e8['G'].tolist(), **b)
    if hr:
        h = headroom(Rmod, srcs); r.update(flatmax=h['flatmax'], headroom=h['headroom'], limited_at=h['limited_at'])
    return r

def line(nm, r):
    s = (f"{nm:34s} | avg level 28-100 {r['G_band']:+5.1f} (28-50 {r['G_low']:+5.1f}, 50-100 {r['G_high']:+5.1f}) | sd {r['sd_band']:.1f} ({r['sd_low']:.1f}, {r['sd_high']:.1f})"
         f" | worst-tenth deficit {r['dec_band']:.1f} ({r['dec_low']:.1f}, {r['dec_high']:.1f})"
         f" | worst position {r['worst_seat']['xyz']} {r['worst_seat']['level_re_avg']:+.1f} dB; 28-50: {r['worst_seat_28_50']['xyz']} {r['worst_seat_28_50']['level_re_avg']:+.1f}")
    if 'flatmax' in r: s += f" | flat max {r['flatmax']:.1f} dB (limited @ {r['limited_at']:.0f} Hz)"
    return s

RES = {}
print(f"exact geometry Lx {Lx} Ly {Ly}; band {FB[0]:.0f}-{FB[-1]:.0f} Hz in 1 Hz steps; 8x8 positions x 3 ear heights (0.3/0.9/1.6 m) = 192 points")
print("levels are dB re the same total volume velocity radiating into half space at 3 m (the study's 'room gain' G)\n")

# ---------- L0 control ----------
xs = [0.5, 0.5 + BOXW + 0.005]; A1 = sym(xs)
r = full(Rm, A1); RES['L0 control A1'] = r
print("L0 CONTROL A1 (recorded: deficit 8x8 9.9/12.4/10.7/13.2/11.4/10.5/12.1; sd 5.1/5.5/6.0/7.0/6.0/4.9/6.7; G +11.9/+3.7/-0.6/-1.9/-0.5/+6.4/+1.1; flat max 128.8 dB)")
print("   reproduced: deficit " + '/'.join(f"{x:.1f}" for x in r['dec8']) + "; sd " + '/'.join(f"{x:.1f}" for x in r['sd8']) +
      "; G " + '/'.join(f"{x:+.1f}" for x in r['G8']) + f"; flat max {r['flatmax']:.1f} dB")
print(line('L0 A1 (x .50/1.21, y .78)', r))

# ---------- L1 + L2 sweep ----------
print("\nL1/L2 yaw sweep, stack pushed into the corner (driver z 0.25 m, acoustic centre 0.04 m in front of the baffle)")
ANG = list(range(0, 91, 5)); SW = {}
for a in ANG:
    s = srcs_from(a); r = full(Rm, s); r['positions'] = [[round(v, 3) for v in p] for p, _ in s]; SW[a] = r
    print(line(f"yaw {a:2d}", r))
RES['L2 sweep'] = {str(a): SW[a] for a in ANG}
print("\n  per-frequency (28/35/40/45/50/60/80 Hz), 8x8 x 3 heights")
for a in ANG:
    r = SW[a]; print(f"  yaw {a:2d} | G " + '/'.join(f"{x:+5.1f}" for x in r['G8']) + " | sd " + '/'.join(f"{x:4.1f}" for x in r['sd8']) + " | deficit " + '/'.join(f"{x:4.1f}" for x in r['dec8']))
key = ('G_band', 'G_low', 'G_high', 'sd_band', 'sd_low', 'sd_high', 'dec_band', 'dec_low', 'dec_high', 'flatmax')
print("\n  range over yaw 0-90 (max - min):  " + '  '.join(f"{k} {max(SW[a][k] for a in ANG) - min(SW[a][k] for a in ANG):.2f}" for k in key))
A2 = [a for a in ANG if 30 <= a <= 60]
print("  range over yaw 30-60:             " + '  '.join(f"{k} {max(SW[a][k] for a in A2) - min(SW[a][k] for a in A2):.2f}" for k in key))

# ---------- L3 isolation: spin the pair about a fixed centre ----------
print("\nL3 isolation: driver pair spun about the FIXED yaw-45 baffle centre (stack does not translate)")
b45 = geo.rect(45)['baffle_centre'] + geo.SRC_OUT * geo.rect(45)['f']; L3 = {}
for a in (0, 15, 30, 45, 60, 75, 90):
    t = np.radians(a); u = np.array([np.cos(t), -np.sin(t)])
    L = [(b45[0] + o * u[0], b45[1] + o * u[1], geo.Z_SUB) for o in (-geo.BW / 4, geo.BW / 4)]
    s = [(p, 1) for p in L] + [((W - p[0], p[1], p[2]), 1) for p in L]
    r = full(Rm, s, hr=False); L3[a] = r; print(line(f"spin {a:2d} about ({b45[0]:.2f},{b45[1]:.2f})", r))
RES['L3 spin about fixed centre'] = {str(a): L3[a] for a in L3}
print("  range (max - min): " + '  '.join(f"{k} {max(L3[a][k] for a in L3) - min(L3[a][k] for a in L3):.2f}" for k in key[:-1]))

# ---------- L4 sensitivities ----------
print("\nL4 sensitivities (each changes ONE thing against the L2 sweep)")
SENS = {}
Rm2 = room('new', 'P', beta_scale=2.0); Rm05 = room('new', 'P', beta_scale=0.5)
for tag, fn in (('driver z 0.49 m', lambda a: full(Rm, srcs_from(a, z_sub=0.49), hr=False)),
                ('acoustic centre at box centre', lambda a: full(Rm, srcs_from(a, out=-geo.BD / 2), hr=False)),
                ('walls x2 admittance', lambda a: full(Rm2, srcs_from(a), hr=False)),
                ('walls x0.5 admittance', lambda a: full(Rm05, srcs_from(a), hr=False))):
    SENS[tag] = {}
    for a in (0, 15, 30, 45, 60, 75, 90):
        r = fn(a); SENS[tag][str(a)] = r; print(line(f"{tag[:26]} yaw {a:2d}", r))
    v = SENS[tag]; print("  range (max - min): " + '  '.join(f"{k} {max(v[a][k] for a in v) - min(v[a][k] for a in v):.2f}" for k in key[:-1]))
print("  16x16 grid (768 points):")
SENS['16x16 grid'] = {}
for a in (0, 15, 30, 45, 60, 75, 90):
    b = band(Rm, srcs_from(a), 16); SENS['16x16 grid'][str(a)] = b
    print(f"  yaw {a:2d} | avg {b['G_band']:+5.1f} ({b['G_low']:+5.1f}, {b['G_high']:+5.1f}) | sd {b['sd_band']:.1f} ({b['sd_low']:.1f}, {b['sd_high']:.1f}) | deficit {b['dec_band']:.1f} ({b['dec_low']:.1f}, {b['dec_high']:.1f}) | worst {b['worst_seat']['xyz']} {b['worst_seat']['level_re_avg']:+.1f}")
RES['L4 sensitivities'] = SENS

# ---------- L5 corner-filling box at 45 ----------
print("\nL5 corner-filling 5-sided box at 45 deg (same area, 1.41 m baffle; baffle plane 1.03 m from the corner instead of 1.45 m)")
p = geo.pent(45); f = geo.rect(45)['f']; u = geo.rect(45)['u']; b = (p['d'] + geo.SRC_OUT) * f + p['s'] * u
L = [(b[0] + o * u[0], b[1] + o * u[1], geo.Z_SUB) for o in (-geo.BW / 4, geo.BW / 4)]
s = [(q, 1) for q in L] + [((W - q[0], q[1], q[2]), 1) for q in L]
r = full(Rm, s); r['positions'] = [[round(float(v), 3) for v in q] for q, _ in s]; RES['L5 pentagon 45'] = r
print(line('5-sided box, yaw 45', r)); print(line('rectangle,   yaw 45', SW[45])); print('  positions', r['positions'][:2])
print("  per-frequency G " + '/'.join(f"{x:+5.1f}" for x in r['G8']) + " | sd " + '/'.join(f"{x:4.1f}" for x in r['sd8']) + " | deficit " + '/'.join(f"{x:4.1f}" for x in r['dec8']))

json.dump(RES, open(os.path.join(HERE, 'out', 'bass_by_angle.json'), 'w'), indent=1)
