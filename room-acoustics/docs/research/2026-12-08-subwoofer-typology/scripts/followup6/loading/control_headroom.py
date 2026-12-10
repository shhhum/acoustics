"""CONTROL 2: reproduce the recorded headroom numbers for the direct-radiating pair with my own model + the study's rules.
Recorded: free-field sensitivity 95.4 dB, max peak 127.3 dB, 153 V needed vs 179 V limit = +1.4 dB (report 23);
'the 125 Hz octave accounts for 121 V of the 153 V' (report 24); excursion margin +5.7 dB at the report-23 demand
(= report 19's +6.8 dB shifted by the 1.1 dB requirement offset, report 24 item 6: 80 Hz case +4.1 -> +3.0)."""
import json, os, model as M, headroom as H
fn = lambda f, V: M.solve(f, N=2, V=V, QL=7.0)
out = {}
for conv in ('study', 'true'):
    h = H.headroom(fn, conv)
    print(f'convention = {conv}')
    print(f'   free-field sensitivity (mean of the three band points): {h["sens_ff_mean"]:.1f} dB   [recorded 95.4]')
    print(f'   max peak SPL at 1 m free field: {h["maxspl_ff"]:.1f} dB   [recorded 127.3]')
    print(f'   voltage needed (3-point rule): {h["V_need_3pt"]:.1f} V of {H.VPK:.1f} V -> thermal margin {h["thermal_3pt"]:+.2f} dB   [recorded 153 V, +1.4 dB]')
    print(f'   octave shares 125 / 250 / 500 Hz: ' + ' / '.join(f'{p:.0f} V' for p in h['V_parts']) + '   [recorded: 125 Hz octave = 121 V]')
    print(f'   voltage needed (1/12-octave version): {h["V_need_fine"]:.1f} V -> {h["thermal_fine"]:+.2f} dB; by octave ' + ' / '.join(f'{v:.0f} V' for v in h['V_fine_by_octave'].values()))
    print(f'   excursion: max {h["x_max_mm"]:.2f} mm at {h["x_max_f"]:.0f} Hz -> margin {h["x_margin"]:+.2f} dB   [recorded +5.7]')
    out[conv] = {k: (round(v, 2) if isinstance(v, float) else v) for k, v in h.items() if k not in ('x_f', 'x_curve', 'V_parts', 'V_fine_by_octave')}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'control_headroom_results.json'), 'w'), indent=1)
