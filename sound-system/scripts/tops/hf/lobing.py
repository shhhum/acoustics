"""First vertical null between two vertically separated sources summing in phase on axis (LR crossover):
theta_null = asin(lambda / (2 d)).  COMPUTED.  Listener elevation spread seen from a horn at 1.75 m: 7-44 deg below."""
import math, json
c = 343.0
cases = [("2-way: 12in + 1.4in horn, xo 900 Hz, ctc 0.40 m", 900, 0.40),
         ("2-way: 15in + 1.4in horn, xo 900 Hz, ctc 0.48 m", 900, 0.48),
         ("3-way: mid 8in + 1in horn, xo 2.2 kHz, ctc 0.22 m", 2200, 0.22),
         ("3-way: low-mid 12in to mid 8in, xo 400 Hz, ctc 0.35 m", 400, 0.35),
         ("MEH-lite: DCX464 MF/HF xo 4 kHz, ctc 0 (coaxial)", 4000, 0.0),
         ("MEH-lite: 12in to DCX464 MF, xo 400 Hz, ctc 0.45 m", 400, 0.45)]
out = []
for n, f, d in cases:
    lam = c / f
    s = lam / (2 * d) if d > 0 else 9
    out.append(dict(case=n, null_deg=round(math.degrees(math.asin(s)), 1) if s <= 1 else None))
for o in out: print(o)
json.dump(out, open("lobing_results.json", "w"), indent=1)
