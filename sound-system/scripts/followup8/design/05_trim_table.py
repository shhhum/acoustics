"""Trim table for the primary design (P-128S) and the fallback (F8-106S + 45 L corner panel): tuning vs port
length.  MODELLED.  2026-12-11.  Imports the classes of 03_designs.py (re-runs it; a few seconds)."""
import importlib, io, contextlib, sys
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    d3 = importlib.import_module('03_designs')
out = []
dP = d3.Design('P', 'P', 0.128, True)
out.append("PRIMARY P-128S: length mm, tuning central / smallest outside end correction / largest (Hz), net air L")
for L in (0.40, 0.44, 0.49, 0.54, 0.59, 0.64, 0.69, 0.70):
    out.append(f"  {L*1e3:.0f}: {dP.fb(L,'central'):.1f} / {dP.fb(L,'min'):.1f} / {dP.fb(L,'max'):.1f}   {dP.geom(L)[2]*1e3:.0f} L")
dF = d3.Design('F8', 'F8', 0.106, True); dF.fill = 0.045
out.append("FALLBACK F8-106S + corner panel: length mm, tuning pair in corner / one half alone / one half in open floor (Hz), net air L")
for L in (0.30, 0.36, 0.42, 0.48, 0.54):
    out.append(f"  {L*1e3:.0f}: {dF.fb(L,'central'):.1f} / {dF.fb(L,'alone'):.1f} / {dF.fb(L,'min'):.1f}   {dF.geom(L)[2]*1e3:.0f} L")
print("\n".join(out)); open('results/05_trim_table.txt', 'w').write("\n".join(out) + "\n")
