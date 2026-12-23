#!/usr/bin/env python3
"""Cross-check: this folder's Miki/JCA characteristic impedance and wavenumber against the
project's independent implementation (room-acoustics/sim/soundroom/porous.py). Read-only import."""
import sys, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "../../../../room-acoustics/sim")))
sys.dont_write_bytecode = True
with contextlib.redirect_stdout(io.StringIO()):
    import fabric_calc as fc
from soundroom import porous, materials
f = np.array([50., 125., 500., 2000., 8000.])
lines = []
for s in (10000, 20000, 40000):
    Zc, k = fc.miki(f, s); Zp, kp = porous.miki(f, s)
    lines.append(f"Miki sigma={s}: max rel diff Zc {np.max(np.abs(Zc-Zp)/np.abs(Zp)):.2e}, k {np.max(np.abs(k-kp)/np.abs(kp)):.2e}")
for rho in (30, 60, 160):
    s = materials.sigma_bies_hansen(rho)
    Zc, k = fc.jca(f, s, rho); Zp, kp = porous.jca(f, materials.jca_from_density(rho))
    lines.append(f"JCA rho={rho} sigma={s:.0f}: max rel diff Zc {np.max(np.abs(Zc-Zp)/np.abs(Zp)):.2e}, k {np.max(np.abs(k-kp)/np.abs(kp)):.2e}")
open(os.path.join(HERE, "crosscheck_out.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
