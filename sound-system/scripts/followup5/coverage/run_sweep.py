"""All sweeps for report 35. python3 run_sweep.py  -> sweep_results.json (every case, every tilt) + run_sweep_out.txt
Conventions: toe = angle between horn axis and the room depth direction (45 = diagonal); tilt < 0 = aimed down;
levels in dB re the on-axis 1 m free-field level of one top (on-axis response equalised flat in every band);
'best tilt' = the tilt with the lowest pooled sd of A-weighted level (three ear heights) for that case."""
import json, itertools, time, numpy as np, hmodel as Hm
from dataclasses import replace
HS = [50, 60, 70, 80, 90, 100, 120]; VS = [40, 50, 55, 60, 80]
TOES = [30, 35, 40, 45, 50, 55]; TILTS = [0, -5, -10, -15, -20, -25]
MOUTHS = {'0.27x0.27 (ME90 class)': (0.27, 0.27), '0.38x0.30 (XT1464 class)': (0.38, 0.30), '0.45x0.40': (0.45, 0.40),
          '0.575x0.505 (ME464)': (0.575, 0.505), '0.66x0.54 (largest inside the box)': (0.66, 0.54), '0.70x0.54 (full box width)': (0.70, 0.54),
          '0.40x0.54 (taller than wide)': (0.40, 0.54), '0.66x0.30 (wider than tall)': (0.66, 0.30)}
SHORT = [(60, 40), (70, 55), (80, 60), (90, 40), (90, 60), (100, 50), (120, 60), (50, 40), (90, 80)]
rows = []; t0 = time.time()


def run(tag, horn, toe, tilt, room=Hm.ROOM, rear=None, extra=None, mask_rear=None, light=False):
    F = Hm.Field(horn, toe, tilt, room)
    m = Hm.metrics(F, rear_gain_db=rear, mask_rear=mask_rear)
    mm = Hm.metrics(F, rw=Hm.RW_MOD, rear_gain_db=rear, mask_rear=mask_rear)
    for k in ('sd', 'p10_90', 'mean', 'posture_gap_near_mean', 'treble_sd', 'treble_p10_90'): m[k + '_modwalls'] = mm[k]
    if not light:
        m['opening_level'] = Hm.opening_level(horn, toe, tilt, room)
        m['opening_re_mean'] = m['opening_level'] - m['mean']
    r = dict(set=tag, ah=horn.ah, av=horn.av, mw=horn.mw, mh=horn.mh, p=horn.p, toe=toe, tilt=tilt, rear=rear, **(extra or {}), **m)
    rows.append(r); return r


# C. full factorial at two mouths
for mk in ('0.575x0.505 (ME464)', '0.27x0.27 (ME90 class)'):
    mw, mh = MOUTHS[mk]
    for ah, av, toe, tilt in itertools.product(HS, VS, TOES, TILTS):
        run('factorial', Hm.Horn(ah, av, mw, mh), toe, tilt, extra=dict(mouth=mk))
print('factorial done', round(time.time() - t0), 's', len(rows))
# D. mouth sweep (toe 45)
for mk, (mw, mh) in MOUTHS.items():
    for (ah, av), tilt in itertools.product(SHORT, TILTS):
        run('mouth', Hm.Horn(ah, av, mw, mh), 45, tilt, extra=dict(mouth=mk))
# E. sensitivities (toe 45, ME464 mouth), one variable at a time
SENS = {'baseline': {}, 'lobe p=2 (flat top, steep skirts)': dict(horn=dict(p=2.0)), 'lobe p=1.0 (pointed, wide skirts)': dict(horn=dict(p=1.0)),
        'no top-octave beaming': dict(horn=dict(fbeam=0)), 'mouth centre 0.55 m from walls': dict(room=dict(inset=0.55)),
        'horn centre 1.50 m': dict(room=dict(hs=1.50)), 'ceiling reflectance 0.8': dict(room=dict(R_ceil=0.8)),
        'floor reflectance 0.5 (people / mats)': dict(room=dict(R_floor=0.5)), 'Keele constant 20000': dict(horn=dict(K=20000.0)),
        'Keele constant 30000': dict(horn=dict(K=30000.0))}
ALLP = list(itertools.product(HS, VS))
for sk, sv in SENS.items():
    room = replace(Hm.ROOM, **sv.get('room', {}))
    for (ah, av), tilt in itertools.product(ALLP, TILTS):
        run('sens', replace(Hm.Horn(ah, av), **sv.get('horn', {})), 45, tilt, room=room, extra=dict(sens=sk, mouth='0.575x0.505 (ME464)'), light=True)
print('sens done', round(time.time() - t0), 's', len(rows))
# F. four tops (rear pair in the rear corners, same horn, same toe and tilt), rear at -6 dB and 0 dB; and the
#    front pair alone on the same floor mask (1 m keep-out at all four corners) for a fair comparison
for (ah, av), toe, tilt in itertools.product(ALLP, (35, 45, 55), TILTS):
    for rear in (-6.0, 0.0):
        run('4pt', Hm.Horn(ah, av), toe, tilt, rear=rear, extra=dict(mouth='0.575x0.505 (ME464)'), light=True)
    run('2pt_4mask', Hm.Horn(ah, av), toe, tilt, rear=None, mask_rear=True, extra=dict(mouth='0.575x0.505 (ME464)'), light=True)
for (ah, av), tilt in itertools.product(SHORT, TILTS):       # small rear horns
    run('4pt', Hm.Horn(ah, av, 0.27, 0.27), 45, tilt, rear=-6.0, extra=dict(mouth='0.27x0.27 (ME90 class)'), light=True)
print('4pt done', round(time.time() - t0), 's', len(rows))
# G. power budget and DI for every pattern at toe 45, tilt -10, both mouths; and toe sweep for 70x55
pb = []
for mk in ('0.575x0.505 (ME464)', '0.27x0.27 (ME90 class)'):
    for ah, av in ALLP:
        h = Hm.Horn(ah, av, *MOUTHS[mk])
        pb.append(dict(ah=ah, av=av, mouth=mk, toe=45, tilt=-10, DI=[round(float(v), 2) for v in Hm.band_DI(h)], budget=Hm.power_budget(h, 45, -10)))
for toe, tilt in itertools.product(TOES, (0, -10, -20)):
    for ah, av in ((70, 55), (90, 60), (60, 40)):
        h = Hm.Horn(ah, av); pb.append(dict(ah=ah, av=av, mouth='0.575x0.505 (ME464)', toe=toe, tilt=tilt, DI=None, budget=Hm.power_budget(h, toe, tilt)))
for mk, (mw, mh) in MOUTHS.items():
    for ah, av in SHORT:
        h = Hm.Horn(ah, av, mw, mh); pb.append(dict(ah=ah, av=av, mouth=mk, toe=45, tilt=-10, set='mouth', DI=[round(float(v), 2) for v in Hm.band_DI(h)], budget=Hm.power_budget(h, 45, -10), fk=[round(v) for v in h.fk()]))
json.dump(dict(rows=rows, power=pb, meta=dict(HS=HS, VS=VS, TOES=TOES, TILTS=TILTS, MOUTHS=MOUTHS, SHORT=SHORT, bands=Hm.BAND_NAMES,
               note='levels dB re on-axis 1 m free field of one top; see run_sweep.py docstring')), open('sweep_results.json', 'w'))
print('all done', round(time.time() - t0), 's', len(rows), 'cases')
