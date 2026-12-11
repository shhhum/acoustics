"""Per-top level needed (dB at 3 m, sine-equivalent peak) for 2-point vs 4-point layouts,
low-mid band (treat tops as omnidirectional point sources, incoherent power sum, 1/r^2;
room reflections ignored except via the separate boundary allowance G).  Computed.

Room: x 0..6.2 (front wall long side), y 0..5.8.  Tops: acoustic centres 0.4 m out of each corner
along both walls.  Listening area: y 1.5..5.0, x 0.8..5.4 (0.1 m grid).
Requirement: system level >= T at every grid point (T = 118 and T = 115 cases).
"""
import math, json, sys

tops4 = [(0.4, 0.4), (5.8, 0.4), (0.4, 5.4), (5.8, 5.4)]
tops2 = tops4[:2]
pts = [(0.8 + 0.1*i, 1.5 + 0.1*j) for i in range(47) for j in range(36)]

def need(tops, T, coherent=False):
    worst = None
    for (x, y) in pts:
        # level re a single top at 3 m: 20log(3/r) per top
        if coherent:
            amp = sum(3/math.hypot(x-tx, y-ty) for tx, ty in tops)
            rel = 20*math.log10(amp)
        else:
            rel = 10*math.log10(sum((3/math.hypot(x-tx, y-ty))**2 for tx, ty in tops))
        req = T - rel
        if worst is None or req > worst[0]:
            worst = (req, x, y, rel)
    return worst

out = {}
for T in (118, 115):
    for name, tops in (("4-point", tops4), ("2-point", tops2)):
        w = need(tops, T)
        out[f"{name} T{T}"] = dict(per_top_at_3m=round(w[0], 1), worst_seat=(round(w[1], 1), round(w[2], 1)),
                                    gain_vs_single_top_at_3m=round(w[3], 1))
# also: level spread across the area for each layout (incoherent)
for name, tops in (("4-point", tops4), ("2-point", tops2)):
    lv = [10*math.log10(sum((3/math.hypot(x-tx, y-ty))**2 for tx, ty in tops)) for x, y in pts]
    out[f"{name} spread_dB"] = round(max(lv)-min(lv), 1)
print(json.dumps(out, indent=1))
json.dump(out, open(sys.argv[1], 'w'), indent=1) if len(sys.argv) > 1 else None
