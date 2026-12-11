"""Smaller checks for the review (2026-12-11).  MODELLED / hand formulas, nothing measured."""
import math, numpy as np, rv_model as m
out = []
def P(s=''):
    print(s); out.append(s)
f = np.linspace(20, 130, 5501)
A = 0.106908; r = math.sqrt(A / math.pi); L = 0.6512
P("(a) Report 50's control gap (it read 20.2 m/s where the simulator recorded 16.6-17.3): same box with report 50's inputs")
o = m.run(f, 0.3, [m.Port(A, L, 0.85 * r, 0.6 * r, line=False)], Vrms=90, hpf=24.0, QL=10.0, Rs=0.0)
P(f"    90 V, loss Q 10, no cable resistance, 24 Hz high-pass: {o['v_in'][0].max():.2f} m/s (report 50: 20.2; report 51 says its inputs explain it)")
o = m.run(f, 0.3, [m.Port(A, L, 0.85 * r, 0.6 * r, line=False)], Vrms=90, hpf=27.0, QL=10.0, Rs=0.0)
P(f"    same with the 27 Hz high-pass: {o['v_in'][0].max():.2f} m/s (report 50: 19.2)")
P("\n(b) Report 49's rule 'peak speed = 1.89 / A at a true 90 V' (300 L, 34 Hz, lumped):")
for a in (0.07, 0.09, 0.1069, 0.12):
    Le = a * m.C**2 / ((2 * math.pi * 34)**2 * 0.3); rr = math.sqrt(a / math.pi)
    o = m.run(f, 0.3, [m.Port(a, Le - 1.45 * rr, 0.85 * rr, 0.6 * rr, line=False)], QL=8.35)
    P(f"    {a:.4f} m2: {o['v_in'][0].max():.2f} m/s; 1.89/A = {1.89/a:.2f}")
P("\n(c) Partition without a shelf (18 mm birch, E 9 GPa [G], 680 kg/m3 [G], Poisson 0.3 [G]):")
E, h, rho, nu = 9e9, 0.018, 680.0, 0.3
D = E * h**3 / (12 * (1 - nu**2)); a = 0.921
fb = math.pi / 2 * math.sqrt(D / (rho * h)) / a**2
P(f"    as report 51 did it - a strip spanning 921 mm between top and bottom, edges free to rotate: {fb:.0f} Hz (report: 35)")
for b in (0.472, 0.672):
    fac = math.sqrt(1 + 6 * (1 - nu) * a**2 / (math.pi**2 * b**2))
    P(f"    as it is built - held along top, bottom AND the end-face edge, inner end free, {b*1e3:.0f} mm deep (Rayleigh estimate, mode sin(pi y/a) x/b): {fb*fac:.0f} Hz; rigidly glued edges would be higher still")
P("    -> report 51's '35-80 Hz' is a conservative strip figure; about 50-60 Hz upward is the better hand estimate. Still inside the working band: the shelf is worth having.")
P("\n(d) Small's vent criterion, as given by a secondary source (trueaudio.com 'vent Q&A' page, fetched 2026-12-11; the 1973 paper itself is paywalled and was NOT read):")
P("    listening tests -> keep vent air speed near 5 % of the speed of sound (17.2 m/s at 343 m/s) for a smooth vent with well-rounded edges;")
P("    design formula S_v >= 0.8 fB VD (SI), said to hold the speed to about 4.5 % (15.4 m/s).")
VD = 0.168 * 0.015
P(f"    this box: 0.8 x 34 x {VD*1e3:.2f} L -> {0.8*34*VD:.4f} m2; primary 0.1156 ({0.1156/(0.8*34*VD):.2f} x), fallback 0.0957 ({0.0957/(0.8*34*VD):.2f} x), rectangular 0.1069 ({0.1069/(0.8*34*VD):.2f} x)")
open('results/05_misc.txt', 'w').write("\n".join(out) + "\n")
