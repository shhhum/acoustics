"""Report 40, question 5: does a small waveguide on the low-mid section change the in-room evenness or the share of
sound that hits the walls first, 100-400 Hz?   python3 room.py > room_out.txt  (writes room_results.json)

Method [C]: the image-source machinery of hmodel.py (copied unchanged from followup5/coverage; baseline reproduced in
control.py): direct + floor + ceiling + one wall bounce, 25 paths per top, energy sums, front pair toed in 45 deg,
exact room 6.24 x 5.81 x 2.84 m, mouth centre 0.76 m from each wall. ONE variable changes between rows: the
directivity object (lmsrc.Src instead of hmodel.Horn). Low-mid centre height 1.30 m, axis horizontal (no tilt).
Bands: three 1/3-octave frequencies each. Wall energy reflectance per band from tops/coverage/model.py R_WALL
(0.21 at 125 Hz, 0.11 at 250 and 500 Hz) [project wall model]; 0.50 as the 'livelier walls' what-if.
Each source is equalised flat on its own axis, so levels are dB re the on-axis 1 m level of one top.
LIMIT: energy sums ignore interference and room modes. Below roughly 200 Hz the room response is dominated by
individual modes and this model only says how the *directivity* changes the average, not what the response is.
"""
import os, json, numpy as np
from dataclasses import replace
import hmodel as Hm, lmsrc as S
HERE = os.path.dirname(os.path.abspath(__file__))
BANDS = {'100-160': [100, 125, 160], '200-315': [200, 250, 315], '400-630': [400, 500, 630]}
BF = np.array(list(BANDS.values()), float); NB = len(BANDS)
RW = {'project walls': np.array([0.21, 0.11, 0.11]), 'livelier walls 0.50': np.full(NB, 0.50)}
AIR = np.zeros(NB); EARS = (0.3, 0.9, 1.6); ROOM = replace(Hm.ROOM, hs=1.30); TOE = 45.0; TILT = 0.0


def field(src):
    gx, gy, XX, YY = Hm.grid(ROOM, 0.2)
    rec = np.concatenate([np.column_stack([XX.ravel(), YY.ravel(), np.full(XX.size, z)]) for z in EARS])
    pos = Hm.src_pos(ROOM, 'FL')
    E = Hm.components(ROOM, src, pos, Hm.axis_az('FL', TOE), TILT, rec, band_f=BF, air=AIR).reshape(4, NB, len(EARS), *XX.shape)
    S2 = E + E[..., ::-1]                                    # front-left + front-right (mirror)
    dF = np.minimum(np.hypot(XX - pos[0], YY - pos[1]), np.hypot(XX - (ROOM.W - pos[0]), YY - pos[1]))
    m2 = (XX >= 0.3) & (XX <= ROOM.W - 0.3) & (YY >= 0.3) & (YY <= ROOM.D - 0.3) & (dF >= 1.0)
    return S2, m2


def metrics(S2, m2, rw):
    m = np.broadcast_to(m2, S2.shape[2:]); out = {}
    T = S2[0] + S2[1] + S2[2] + rw[:, None, None, None] * S2[3]
    for b, name in enumerate(BANDS):
        L = 10 * np.log10(T[b]); v = L[m]
        out[name] = dict(sd=float(v.std()), mean=float(10 * np.log10(np.mean(10 ** (v / 10)))), p10=float(np.percentile(v, 10)),
                         p10_90=float(np.percentile(v, 90) - np.percentile(v, 10)),
                         posture_mean=[float(10 * np.log10(np.mean(T[b][i][m2]))) for i in range(len(EARS))],
                         D_over_wall=float(10 * np.log10(np.mean(S2[0][b][m]) / np.mean((rw[b] * S2[3][b])[m]))),
                         D_over_all_refl=float(10 * np.log10(np.mean(S2[0][b][m]) / np.mean((S2[1][b] + S2[2][b] + rw[b] * S2[3][b])[m]))),
                         wall_share_of_total=float(np.mean((rw[b] * S2[3][b])[m]) / np.mean(T[b][m])))
    return out


def budget(src):
    """first-surface power split of the front-left top (ray cast, hmodel.power_budget) for my bands"""
    keep = (Hm.BAND_F, Hm.WBB)
    try:
        Hm.BAND_F = BF; Hm.WBB = np.full(NB, 1.0 / NB)
        pb = Hm.power_budget(src, TOE, TILT, ROOM)
    finally:
        Hm.BAND_F, Hm.WBB = keep
    f1 = pb['first_surface_empty_room']; tz = pb['through_listening_zone_first']
    walls = np.sum([f1[k]['bands'] for k in ('side_near', 'side_far', 'front', 'rear', 'openings')], axis=0)
    near = np.sum([f1[k]['bands'] for k in ('side_near', 'front')], axis=0)
    return dict(walls_first=walls.tolist(), corner_walls_first=near.tolist(), floor_first=(np.array(f1['floor']['bands']) + np.array(f1['floor_near']['bands'])).tolist(),
                ceiling_first=f1['soffit_ceiling']['bands'], audience_first=tz['audience']['bands'])


res = {}
for rear in ('sym', 'obl'):
    opts = S.options(0.35, rear)
    opts = {'(scale) one point source, no directivity at all': S.Src('omni', 'points', 1, rear=rear), **opts}
    print(f'\n=== rear-hemisphere assumption: {rear} ' + ('(no shadow behind the box: front/back mirror)' if rear == 'sym' else '(cardioid-like shadow behind the box)') + ' ===')
    res[rear] = {}
    base = None
    for n, o in opts.items():
        if 'depth 0.10' in n or 'depth 0.30' in n: continue          # depth changes the pattern by < 0.1 dB (analysis.py); keep 0.20 and the flat bound
        S2, m2 = field(o); r = dict(budget=budget(o))
        for wk, rw in RW.items(): r[wk] = metrics(S2, m2, rw)
        res[rear][n] = r
        if n.startswith('as built'): base = r
    for wk in RW:
        print(f'\n  [{wk}]  evenness sd over the floor (3 ear heights, 1 m keep-out), dB | mean level | quietest tenth | direct/wall-bounce dB | wall-bounce share of total energy')
        print('  %-66s' % 'option' + ''.join(f'{b:>40s}' for b in BANDS))
        for n, r in res[rear].items():
            print('  %-66s' % n + ''.join(f'  sd {r[wk][b]["sd"]:.2f} mean {r[wk][b]["mean"]:+6.2f} p10 {r[wk][b]["p10"]:+6.2f} D/W {r[wk][b]["D_over_wall"]:+5.1f} ws {100*r[wk][b]["wall_share_of_total"]:4.1f}%' for b in BANDS))
        print('  change vs as built:  sd | mean | quietest tenth | D/W | posture means lying/seated/standing')
        for n, r in res[rear].items():
            if r is base: continue
            print('  %-66s' % n + ''.join(f'  {r[wk][b]["sd"]-base[wk][b]["sd"]:+.2f} {r[wk][b]["mean"]-base[wk][b]["mean"]:+.2f} {r[wk][b]["p10"]-base[wk][b]["p10"]:+.2f} {r[wk][b]["D_over_wall"]-base[wk][b]["D_over_wall"]:+.2f} '
                                                 + '/'.join(f'{x-y:+.2f}' for x, y in zip(r[wk][b]['posture_mean'], base[wk][b]['posture_mean'])) for b in BANDS))
    print('\n  WALL-SPLASH: share of one top\'s radiated power whose first surface is a wall (all four walls + openings) | the two corner walls only | floor | ceiling+soffit   (per band ' + ', '.join(BANDS) + ')')
    for n, r in res[rear].items():
        b = r['budget']; print('  %-66s' % n + ' walls ' + '/'.join(f'{100*x:4.1f}' for x in b['walls_first']) + ' %  corner walls ' + '/'.join(f'{100*x:4.1f}' for x in b['corner_walls_first'])
                               + ' %  floor ' + '/'.join(f'{100*x:4.1f}' for x in b['floor_first']) + ' %  ceiling ' + '/'.join(f'{100*x:4.1f}' for x in b['ceiling_first']) + ' %')
json.dump(res, open(os.path.join(HERE, 'room_results.json'), 'w'), indent=1)
