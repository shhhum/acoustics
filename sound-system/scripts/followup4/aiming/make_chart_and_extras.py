"""Chart JSON for the side-section visual + two side checks (crowd barrier estimate, cross-beam reach).
uv run --with numpy python3 make_chart_and_extras.py"""
import json, os, numpy as np, aim_model as A
HS = 1.71
xg = np.round(np.arange(0.5, 6.5001, 0.25), 2); zg = np.round(np.arange(0.0, 2.8001, 0.1), 1)
X, Z = np.meshgrid(xg, zg)                                           # rows = height ascending, cols = distance ascending

def direct_grid(tilt, freqs, air):
    r = np.maximum(np.hypot(X, Z - HS), 0.35); th = np.degrees(np.arctan2(Z - HS, X)) - tilt
    g = np.mean([10 ** (A.att(f, th) / 10) for f in freqs], axis=0)
    return np.round(np.maximum(10 * np.log10(g) - 20 * np.log10(r) - air * r, -40.0), 1).tolist()

out = {'meta': {'date': '2026-12-09', 'what': 'Side section through the horn axis of one top (B&C DCX464 on ME464), horn centre 1.71 m. '
                'All values SIMULATED: digitised B&C datasheet vertical directivity map + inverse-distance law. Not measured.',
                'units': 'dB re the on-axis level at 1 m', 'tilt_sign': 'negative = aimed down',
                'grids': 'grids[tilt][band][iz][ix], direct sound only; band "2k" = 1.6-2.5 kHz, "10k" = 8-12.5 kHz; floor value -40',
                'lines': 'lines_total[tilt][posture][i] = A-weighted pink 500 Hz-16 kHz, direct + floor + soffit + ceiling (energy sum); lines_direct = direct only',
                'zone': 'summary uses 1.5-6.0 m unless stated'},
       'tilts': A.TILTS, 'dist_grid_m': xg.tolist(), 'height_grid_m': zg.tolist(), 'line_dist_m': A.DIST.tolist(),
       'ear_heights_m': A.EARS, 'recommended_tilt': -10,
       'geometry': {'horn_centre_m': HS, 'horn_mouth_bottom_m': 1.42, 'horn_mouth_top_m': 2.00, 'stack_limit_m': 2.0,
                    'soffit': {'underside_m': 2.13, 'from_x_m': -0.78, 'to_x_m': round(A.X_SOFFIT, 2), 'note': 'soffit lip is 0.64 m in front of the horn along the 45 deg axis'},
                    'cross_beam': {'underside_m': 2.28, 'from_x_m': round((3.37 - 0.55) * 2 ** .5, 2), 'to_x_m': round((3.65 - 0.55) * 2 ** .5, 2)},
                    'grating_m': 2.40, 'led_bars_m': 2.61, 'slab_m': 2.84,
                    'far_corner_stack_from_x_m': 6.7, 'note': 'x measured along the room diagonal from the horn (stack toed in 45 deg)'},
       'grids': {}, 'lines_total': {}, 'lines_direct': {}, 'summary': []}
for t in A.TILTS:
    out['grids'][str(t)] = {'2k': direct_grid(t, [1600, 2000, 2500], 0.01), '10k': direct_grid(t, [8000, 10000, 12500], 0.13)}
    m = A.metrics(HS, t); up = A.up_fraction(t, 2000)
    out['lines_total'][str(t)] = {p: np.round(m['post'][p]['L'], 1).tolist() for p in A.EARS}
    out['lines_direct'][str(t)] = {p: np.round(m['post'][p]['Ld'], 1).tolist() for p in A.EARS}
    out['summary'].append({'tilt': t, 'aim_reaches_seated_ear_at_m': (round((HS - 0.9) / np.tan(np.radians(-t)), 1) if t else None),
        'spread_all_1.0-6.5m_dB': round(m['spread_all'], 1), 'spread_zone_dB': round(m['spread_zone'], 1), 'std_zone_dB': round(m['std_zone'], 2),
        'posture_diff_max_dB': round(m['posture_diff_max'], 1), 'posture_diff_mean_dB': round(m['posture_diff_mean'], 1), 'worst_posture': m['worst_posture'],
        'mean_level_dB': {p: round(m['post'][p]['mean'], 1) for p in A.EARS},
        'front_to_back_dB': {p: round(m['post'][p]['ftb'], 1) for p in A.EARS},
        'treble_8-16k_re_1-2k_mean_dB': {p: round(m['post'][p]['treb_mean'], 1) for p in A.EARS},
        'treble_worst_spot_dB': {p: round(m['post'][p]['treb_min'], 1) for p in A.EARS},
        'direct_over_ceiling_bounces_dB': {p: round(m['post'][p]['d_over_up'], 1) for p in A.EARS},
        'power_above_horizontal_2k_pct': round(100 * up[0], 0)})
s = json.dumps(out, separators=(',', ':')); open('chart_data.json', 'w').write(s); print('chart_data.json bytes', len(s))
for r in out['summary']: print(r)

print('\n--- crowd: single-barrier (Maekawa) estimate of the loss over ONE head 0.6 m in front of a 1.6 m ear. Upper bound per row; sound also passes between heads. [E]')
for hs, lab in ((1.71, 'horn centre 1.71 (normal)'), (2.00, 'top lip 2.00'), (1.29, 'horn centre 1.29 (swapped)')):
    for d in (2.0, 4.0, 6.0):
        a = np.hypot(d - 0.6, 1.75 - hs); b = np.hypot(0.6, 0.15); dd = np.hypot(d, hs - 1.6); delta = a + b - dd
        print(f'{lab:28s} listener {d:.0f} m: detour {delta*1000:5.1f} mm ->', '  '.join(f'{f} Hz: {10*np.log10(3+20*2*delta*f/343):4.1f} dB' for f in (1000, 2000, 4000, 8000)))
print('\n--- cross beam (underside 2.28 m, 3.99-4.38 m along the axis): where would a mirror bounce off its underside land?')
for h in (0.3, 0.9, 1.6):
    k = (2.28 - HS) / ((2.28 - HS) + (2.28 - h)); print(f'ear {h} m: listener would have to be {3.99/k:.1f}-{4.38/k:.1f} m from the stack (room diagonal ends ~6.7 m) -> no bounce reaches anyone')
print('line of sight under the beam: ray from horn centre to a 1.6 m ear at 6.5 m is at', round(HS + (1.6 - HS) * 4.0 / 6.5, 2), 'm under the beam (2.28) -> clear; top of mouth (2.00) to ear: clear')
print('beam face (2.28-2.84 m) seen from horn at elevation', round(float(np.degrees(np.arctan2(2.28 - HS, 3.99))), 1), 'to', round(float(np.degrees(np.arctan2(2.84 - HS, 3.99))), 1), 'deg')
