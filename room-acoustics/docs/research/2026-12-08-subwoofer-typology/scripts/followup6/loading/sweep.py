"""Front horn ('waveguide') on each 12NW100: one-variable-at-a-time sweeps around a base case that fits the box.
Base: straight-sided (conical) horn 0.15 m deep, throat = cone area (531 cm2, compression 1:1), mouth 0.33 x 0.40 m per
driver (the whole box front shared by two), 1.2 L of air between cone and throat (the cone's own cavity),
55 L of vented box per driver tuned to 52 Hz, two drivers side by side.  Real 2.83 V drive.
Two gains are given: ON AXIS (mouth treated as a flat in-phase piston: upper bound, includes beaming of a bigger
aperture) and POWER (total radiated sound power: what loading alone adds; lower bound for on-axis)."""
import json, os, math, numpy as np
import model as M, headroom as H
HERE = os.path.dirname(os.path.abspath(__file__)); Sd = M.DRV['Sd']
F = np.geomspace(60, 1000, 600); FT = [80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800]
BASE = dict(kind='conical', L=0.15, St=Sd, Sm=0.33 * 0.40, Vfc=0.0012)
direct = M.solve(F, N=2, QL=7.0)
hd = {c: H.headroom(lambda f, V: M.solve(f, N=2, V=V, QL=7.0), 'study', c) for c in ('spl', 'spl_pow')}
WALL = 0.012                                      # horn wall thickness assumed, m

def steal_L(horn):
    """Box volume taken by ONE horn: its air + its walls (litres)."""
    x, S = M.profile(horn['kind'], horn['St'], horn['Sm'], horn['L']); per = 4 * np.sqrt(S) * 1.03
    return (M.horn_volume(x, S) + WALL * float(np.sum(0.5 * (per[1:] + per[:-1]) * np.diff(x)))) * 1e3

def metrics(horn, N=2, Vb=0.055, Fb=52.0):
    r = M.solve(F, N=N, QL=7.0, horn=horn, Vb=Vb, Fb=Fb); d = direct if N == 2 else M.solve(F, N=N, QL=7.0)
    g_ax = r['spl'] - d['spl']; g_pw = r['spl_pow'] - d['spl_pow']
    m = dict(gain_axis={ft: round(float(np.interp(ft, F, g_ax)), 2) for ft in FT}, gain_power={ft: round(float(np.interp(ft, F, g_pw)), 2) for ft in FT})
    for nm, g in (('axis', g_ax), ('power', g_pw)):
        above = np.where((g >= 1.0) & (F >= 70))[0]; m[f'f_1dB_{nm}'] = round(float(F[above[0]]), 0) if len(above) else None
    b = (F >= 100) & (F <= 500)
    m['ripple_axis'] = round(float(r['spl'][b].max() - r['spl'][b].min()), 1); m['ripple_power'] = round(float(r['spl_pow'][b].max() - r['spl_pow'][b].min()), 1)
    m['gain_ripple_axis'] = round(float(g_ax[b].max() - g_ax[b].min()), 1); m['gain_ripple_power'] = round(float(g_pw[b].max() - g_pw[b].min()), 1)
    # first resonance of front cavity + horn air: first local maximum of the power gain above 80 Hz
    pk = [i for i in range(1, len(F) - 1) if F[i] > 80 and g_pw[i] > g_pw[i - 1] and g_pw[i] >= g_pw[i + 1] and g_pw[i] > 0.5]
    m['res1_f'] = round(float(F[pk[0]]), 0) if pk else None; m['res1_gain_power'] = round(float(g_pw[pk[0]]), 1) if pk else None
    m['res1_gain_axis'] = round(float(g_ax[pk[0]]), 1) if pk else None
    dp = [i for i in range((pk[0] if pk else 0) + 1, len(F) - 1) if g_pw[i] < g_pw[i - 1] and g_pw[i] <= g_pw[i + 1]]
    m['dip1_f'] = round(float(F[dp[0]]), 0) if dp else None; m['dip1_gain_power'] = round(float(g_pw[dp[0]]), 1) if dp else None
    # cone travel for the same on-axis SPL, horn relative to direct (dB; negative = less travel)
    dx_ax = 20 * np.log10(r['x_pk'] / d['x_pk']) - g_ax; dx_pw = 20 * np.log10(r['x_pk'] / d['x_pk']) - g_pw
    m['travel_same_spl_axis'] = {ft: round(float(np.interp(ft, F, dx_ax)), 2) for ft in (100, 200, 315, 400)}
    m['travel_same_spl_power'] = {ft: round(float(np.interp(ft, F, dx_pw)), 2) for ft in (100, 200, 315, 400)}
    m['travel_same_volts'] = {ft: round(float(np.interp(ft, F, 20 * np.log10(r['x_pk'] / d['x_pk']))), 2) for ft in (100, 200, 315, 400)}
    if N == 2:
        for c, tag in (('spl', 'axis'), ('spl_pow', 'power')):
            h = H.headroom(lambda f, V: M.solve(f, N=2, V=V, QL=7.0, horn=horn, Vb=Vb, Fb=Fb), 'study', c)
            m[f'thermal_{tag}'] = round(h['thermal_fine'], 2); m[f'd_thermal_{tag}'] = round(h['thermal_fine'] - hd[c]['thermal_fine'], 2)
            m[f'd_thermal3pt_{tag}'] = round(h['thermal_3pt'] - hd[c]['thermal_3pt'], 2)
            m[f'x_margin_{tag}'] = round(h['x_margin'], 2); m[f'd_x_margin_{tag}'] = round(h['x_margin'] - hd[c]['x_margin'], 2)
            m[f'x_max_mm_{tag}'] = round(h['x_max_mm'], 2); m[f'x_max_f_{tag}'] = round(h['x_max_f'], 0)
            m[f'x_club_mm_{tag}'] = {ft: round(h[f'x_mm_{ft}'], 2) for ft in (100, 125, 200, 315, 400)}
            m[f'V_by_octave_{tag}'] = {k: round(v, 0) for k, v in h['V_fine_by_octave'].items()}
    m['steal_pair_L'] = round(2 * steal_L(horn), 1)
    return m

def show(title, rows):
    print('\n' + title)
    print('  case                               | on-axis gain dB at ' + ' '.join(f'{f:>5d}' for f in FT) + ' | <1dB below | ripple 100-500 | 1st res. | thermal d | exc. d | steals')
    for nm, m in rows:
        print(f'  {nm:34s} | AX ' + ' '.join(f'{m["gain_axis"][f]:+5.1f}' for f in FT) + f'               | {str(m["f_1dB_axis"]):>6s} Hz | {m["ripple_axis"]:4.1f} dB       | {m["res1_f"]} Hz {m["res1_gain_axis"]} dB | {m.get("d_thermal_axis", float("nan")):+5.2f} | {m.get("d_x_margin_axis", float("nan")):+5.2f} | {m["steal_pair_L"]:.0f} L')
        print(f'  {"":34s} | PW ' + ' '.join(f'{m["gain_power"][f]:+5.1f}' for f in FT) + f'               | {str(m["f_1dB_power"]):>6s} Hz | {m["ripple_power"]:4.1f} dB       | {m["res1_f"]} Hz {m["res1_gain_power"]} dB | {m.get("d_thermal_power", float("nan")):+5.2f} | {m.get("d_x_margin_power", float("nan")):+5.2f} |')

out = dict(base=BASE, direct=dict(ripple_100_500=round(float(direct['spl'][(F >= 100) & (F <= 500)].max() - direct['spl'][(F >= 100) & (F <= 500)].min()), 1),
           spl_true_2p83V={ft: round(float(np.interp(ft, F, direct['spl'])), 2) for ft in FT}, DI={ft: round(float(np.interp(ft, F, direct['DI'])), 2) for ft in FT},
           thermal_study=round(hd['spl']['thermal_fine'], 2), x_margin=round(hd['spl']['x_margin'], 2), x_max_mm=round(hd['spl']['x_max_mm'], 2),
           x_club_mm={ft: round(hd['spl'][f'x_mm_{ft}'], 2) for ft in (100, 125, 200, 315, 400)}, V_by_octave={k: round(v, 0) for k, v in hd['spl']['V_fine_by_octave'].items()}), sweeps={})
print('DIRECT RADIATOR PAIR (control case), real 2.83 V, half space 1 m:')
print('  SPL  ' + ' '.join(f'{f}:{out["direct"]["spl_true_2p83V"][f]:.1f}' for f in FT) + f'   ripple 100-500 Hz {out["direct"]["ripple_100_500"]} dB')
print('  DI   ' + ' '.join(f'{f}:{out["direct"]["DI"][f]:.1f}' for f in FT))
print(f'  club headroom (study convention, 1/12-oct rule): thermal {out["direct"]["thermal_study"]:+.2f} dB, excursion {out["direct"]["x_margin"]:+.2f} dB (max {out["direct"]["x_max_mm"]} mm at {hd["spl"]["x_max_f"]:.0f} Hz); cone travel at club level mm {out["direct"]["x_club_mm"]}; volts by octave {out["direct"]["V_by_octave"]}')

def run(key, title, cases):
    rows = [(nm, metrics(h, **kw)) for nm, h, kw in cases]; show(title, rows); out['sweeps'][key] = {nm: m for nm, m in rows}

run('depth', 'A. HORN DEPTH (conical, 1:1, mouth 0.33 x 0.40 m per driver)',
    [(f'depth {L:.2f} m', dict(BASE, L=L), {}) for L in (0.05, 0.10, 0.15, 0.20, 0.30)])
run('mouth', 'B. MOUTH AREA PER DRIVER (conical, 1:1, depth 0.15 m)',
    [(f'mouth {w:.2f} x {h:.2f} m = {w*h:.3f} m2', dict(BASE, Sm=w * h), {}) for w, h in ((0.33, 0.40), (0.45, 0.45), (0.70, 0.40), (0.70, 0.60))])
run('mouth_deep', 'B2. BIG MOUTH WITH THE DEPTH IT NEEDS (what the Altec had) - none of these fit a 0.70 x 0.42 m box front',
    [('0.70 x 0.60 m, depth 0.30 m, pair', dict(BASE, Sm=0.42, L=0.30), {}), ('0.70 x 0.60 m, depth 0.45 m, pair', dict(BASE, Sm=0.42, L=0.45), {}),
     ('0.70 x 0.60 m, depth 0.60 m, pair', dict(BASE, Sm=0.42, L=0.60), {}),
     ('0.70 x 0.60 m, 0.45 m, ONE driver', dict(BASE, Sm=0.42, L=0.45), dict(N=1)), ('0.33 x 0.40 m, 0.15 m, ONE driver', dict(BASE), dict(N=1))])
run('flare', 'C. FLARE TYPE (depth 0.15 m, 1:1, mouth 0.33 x 0.40 m)',
    [(k, dict(BASE, kind=k), {}) for k in ('conical', 'exponential', 'parabolic', 'tractrix-like')])
run('flare30', 'C2. FLARE TYPE at depth 0.30 m',
    [(k + ' 0.30 m', dict(BASE, kind=k, L=0.30), {}) for k in ('conical', 'exponential', 'parabolic', 'tractrix-like')])
run('compression', 'D. THROAT COMPRESSION RATIO (cone area : throat area; depth 0.15 m, conical, front air 1.2 L held)',
    [(f'compression {cr:.2f}:1', dict(BASE, St=Sd / cr), {}) for cr in (1.0, 1.25, 1.5, 2.0)])
run('compression30', 'D2. COMPRESSION RATIO at depth 0.30 m',
    [(f'compression {cr:.2f}:1, 0.30 m', dict(BASE, St=Sd / cr, L=0.30), {}) for cr in (1.0, 1.5, 2.0)])
run('front_air', 'E. AIR VOLUME BETWEEN CONE AND THROAT (depth 0.15 m, compression 2:1)',
    [(f'front air {v:.1f} L', dict(BASE, St=Sd / 2, Vfc=v / 1e3), {}) for v in (0.6, 1.2, 2.5, 5.0)])
run('recess', 'F. PLAIN RECESS (straight tunnel of cone area, no flare) for comparison with report 27',
    [(f'recess {L:.2f} m', dict(BASE, kind='pipe', L=L, Sm=Sd), {}) for L in (0.06, 0.15)])

# G. what the horn takes out of the box
print('\nG. BOX VOLUME AND TUNING (pair; horn walls 12 mm; two horns)')
GROSS = 0.664 * 0.384 * 0.681 * 1e3; USABLE = GROSS - 2 * 2.7 - 7.5 - 0.05 * GROSS
print(f'  box interior (18 mm walls) {GROSS:.0f} L gross; minus two drivers 5.4 L [DS], ports ~7.5 L [E], bracing 5 % [E] -> ~{USABLE:.0f} L usable; design needs 110 L -> spare ~{USABLE-110:.0f} L [E]')
vol = {}
for L in (0.05, 0.10, 0.15, 0.20, 0.30):
    st = 2 * steal_L(dict(BASE, L=L)); left = min(110.0, USABLE - st); row = dict(steal_L=round(st, 1), net_left_L=round(left, 1), net_left_if_no_spare_L=round(110 - st, 1))
    for tag, V in (('with spare', left), ('no spare', 110 - st)):
        fb_same_port = 52 * math.sqrt(110 / V)
        a = M.solve(np.array([100.0, 125.0]), N=2, QL=7.0, horn=dict(BASE, L=L), Vb=V / 2e3, Fb=52.0)
        b = M.solve(np.array([100.0, 125.0]), N=2, QL=7.0, horn=dict(BASE, L=L), Vb=V / 2e3, Fb=fb_same_port)
        c = M.solve(np.array([100.0, 125.0]), N=2, QL=7.0, horn=dict(BASE, L=L))
        row[tag] = dict(net_L=round(V, 1), Fb_if_port_unchanged=round(fb_same_port, 1), port_length_factor_to_keep_52=round(110 / V, 2),
                        dSPL_100_retuned=round(float(a['spl'][0] - c['spl'][0]), 2), dx_100_retuned_dB=round(float(20 * np.log10(a['x_pk'][0] / c['x_pk'][0])), 2),
                        dSPL_100_port_unchanged=round(float(b['spl'][0] - c['spl'][0]), 2), dx_100_port_unchanged_dB=round(float(20 * np.log10(b['x_pk'][0] / c['x_pk'][0])), 2))
    vol[f'{L:.2f}'] = row
    print(f'  depth {L:.2f} m: horns take {st:5.1f} L | with the spare: net {row["with spare"]["net_L"]:.0f} L, Fb {row["with spare"]["Fb_if_port_unchanged"]} Hz if port unchanged'
          f' | if there is NO spare: net {row["no spare"]["net_L"]:.0f} L, Fb -> {row["no spare"]["Fb_if_port_unchanged"]} Hz with the same port (port must be {row["no spare"]["port_length_factor_to_keep_52"]}x longer to stay at 52 Hz);'
          f' at 100 Hz retuned: SPL {row["no spare"]["dSPL_100_retuned"]:+.2f} dB, cone travel {row["no spare"]["dx_100_retuned_dB"]:+.2f} dB; port unchanged: SPL {row["no spare"]["dSPL_100_port_unchanged"]:+.2f} dB, travel {row["no spare"]["dx_100_port_unchanged_dB"]:+.2f} dB')
out['volume'] = dict(gross_L=round(GROSS, 1), usable_L=round(USABLE, 1), spare_L=round(USABLE - 110, 1), by_depth=vol)

# H. curves for charts
curves = dict(f=[round(float(x), 1) for x in F[::6]], direct=[round(float(x), 2) for x in direct['spl'][::6]])
for nm, h in (('base 0.15 m', BASE), ('0.05 m', dict(BASE, L=0.05)), ('0.30 m', dict(BASE, L=0.30)), ('big mouth 0.70x0.60, 0.45 m', dict(BASE, Sm=0.42, L=0.45))):
    r = M.solve(F, N=2, QL=7.0, horn=h); curves[nm + ' on-axis'] = [round(float(x), 2) for x in r['spl'][::6]]; curves[nm + ' power'] = [round(float(x), 2) for x in r['spl_pow'][::6]]
curves['direct power'] = [round(float(x), 2) for x in direct['spl_pow'][::6]]
out['curves_true_2p83V_halfspace_1m'] = curves
json.dump(out, open(os.path.join(HERE, 'sweep_results.json'), 'w'), indent=1)
