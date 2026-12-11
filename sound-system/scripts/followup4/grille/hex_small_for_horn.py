"""Follow-on: a scaled-down hex pattern for the horn section (same look, smaller cells). [S]
Run: uv run --with numpy --with scipy python3 hex_small_for_horn.py > hex_small_for_horn_output.txt"""
import io, contextlib, math, json
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import grille_models as g
out = []
for nm, flat, web, t in (("hex 19 mm cells / 5 mm webs / 2 mm steel", 0.019, 0.005, 0.002), ("hex 12 mm cells / 3 mm webs / 1.5 mm steel", 0.012, 0.003, 0.0015),
                         ("hex 38 mm cells / 12 mm webs / 3 mm (NNNN-size, for comparison)", 0.038, 0.012, 0.003)):
    p = flat + web; fr = dict(kind="hole", w=g.hex_d(flat), pitch=p, t=t, sigma=(flat / p) ** 2)
    il = {f: round(float(g.insertion_loss(fr, np.array([float(f)]))[0]), 2) for f in (1000, 4000, 8000, 12000, 16000)}
    r = {f: round(float(g.refl_coeff(fr, np.array([float(f)]))[0]), 3) for f in (4000, 8000)}
    row = dict(name=nm, open_pct=round(fr["sigma"] * 100), valid_to_hz=round(g.C / p), valid_to_hz_45deg=round(g.C / (p * 1.707)), il_db_model=il, refl=r,
               ripple_pkpk_db_if_throat_0p5={f: round(20 * math.log10((1 + .5 * v) / (1 - .5 * v)), 2) for f, v in r.items()})
    out.append(row); print(row)
json.dump(out, open("hex_small_for_horn.json", "w"), indent=1)
