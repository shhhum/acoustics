# Compact old-vs-exact summary from out/part1_*.json and out/decay_*.json; also checks S0 against the geomfix results.
import json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); FT = [25, 28, 30, 35, 40, 45, 50, 55, 59, 63, 70, 80.]
fi = lambda f: FT.index(f)
ref = json.load(open(os.path.join(H, '../geomfix/physicist/part1_out.json')))
def mx(x, y):
    if isinstance(x, dict): return max([mx(x[k], y[k]) for k in x if k in y] + [0])
    if isinstance(x, list): return max([mx(i, j) for i, j in zip(x, y)] + [0])
    return abs(x - y)
s0 = json.load(open(os.path.join(H, 'out/part1_S0_study.json')))
for k in s0: print(f"harness control S0 vs geomfix part1_out.json [{k}]: max abs diff {mx(s0[k], ref[k]):.2e} (excluding renamed opening keys)")
B = 'b front corners 2/corner (4 drv, z.25+.90)'; C = 'c front corners + rear-corner canceller'
for tag in ['S0_study', 'S1_dims', 'S2_dims_open', 'S3_open_only', 'X1_bap05_open280', 'X2_bap05_open339']:
    r = json.load(open(os.path.join(H, f'out/part1_{tag}.json'))); d = json.load(open(os.path.join(H, f'out/decay_{tag}.json')))
    for cfg in r:
        c = r[cfg]['canc']
        print(f"\n{tag:18s} {cfg:6s} canc opt a {c['a']:.2f} ({20*np.log10(c['a']):+.1f} dB) tau {c['tau_ms']:.1f} ms J {c['J']:.2f} (front-only {c['J_front']:.2f}); rob tau-1/+1 {r[cfg]['rob']['tau-1']:.2f}/{r[cfg]['rob']['tau+1']:.2f}")
        for ln, nm in ((B, 'front x4 '), (C, 'canceller')):
            m = r[cfg]['lay'][ln]
            print(f"   {nm} G@28/30/40/45/50 " + '/'.join(f"{m['G_pool'][fi(f)]:+.2f}" for f in (28, 30, 40, 45, 50)) +
                  "  dec@28/40/45/50 " + '/'.join(f"{m['dec_pool'][fi(f)]:.2f}" for f in (28, 40, 45, 50)) +
                  "  sd " + '/'.join(f"{m['sd_pool'][fi(f)]:.2f}" for f in (28, 40, 45, 50)) +
                  f"  T60 Fb34 {d[cfg][ln][0]:.3f} s Fb29 {d[cfg][ln][2]:.3f} s" +
                  "  open-leak@28/40/50 " + ' | '.join('/'.join(f"{v['rel'][fi(f)]:+.1f}" for f in (28, 40, 50)) for v in m['leak'].values()))
