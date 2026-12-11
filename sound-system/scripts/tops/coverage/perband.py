"""Per-octave required on-axis SPL @1 m per top (pink programme at listener, 118 dBA peak total => 111.0 dB/octave Z)."""
import json, numpy as np, model as m
Lp = 118 - 10*np.log10(np.sum(10**(m.AW/10)))
out = {'per_octave_target_at_listener_dB': float(Lp)}
for nm, args in (('2pt', ('2pt', 0, 0)), ('4pt_equal', ('4pt', 0, 0)), ('4pt_fill_g-6_d5', ('4pt', -6, 5)), ('4pt_fill_g-10_d10', ('4pt', -10, 10))):
    src = m.layout(args[0], 1.6, '90x60', -10.0, args[1], args[2])
    mins = np.min([m.db(m.band_energy(src, m.grid(z)))[:, m.LA].min(axis=1) for z in (0.9, 1.6)], axis=0)
    req = Lp - mins
    DI = np.array([m.directivity_index('90x60', f) for f in m.BANDS])
    out[nm] = dict(req_onaxis_spl1m=[round(float(x), 1) for x in req], Lw_per_top=[round(float(x), 1) for x in req - DI + 11])
    print(nm, out[nm])
json.dump(out, open('perband.json', 'w'), indent=1)
