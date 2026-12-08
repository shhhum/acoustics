# Diagnostics: (1) why the canceller is less effective in the corrected room - seat window vs rear-sub proximity;
# (2) mode Q / zero-order leak for P vs R (uniform fold-in and position-resolved); (3) total opening leak index.
import numpy as np, sys, json
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist')
from geom import *
import room as RM
FO = np.arange(25, 60.01, 0.5); Z = [0.3, 0.9, 1.6]
def S_win(g, d0, d1, w0, w1):
    out = []
    for z in Z:
        for d in np.linspace(d0, d1, 8):
            for w in np.linspace(w0, w1, 8):
                out.append(P(g, d, w, z))
    return np.array(out)
def J(h):
    Ld = 20 * np.log10(np.abs(h)); G = 10 * np.log10(np.mean(10 ** (Ld / 10), 1)); return Ld.std(1).mean() + G.std()
def dec(h, f):
    i = np.argmin(abs(FO - f)); L = 20 * np.log10(np.abs(h[i])); return 10 * np.log10(np.mean(10 ** (L / 10))) - np.percentile(L, 10)
print("(1) canceller vs seat window (a 0.75, scan tau 12-22):")
for g, var, win, lab in [('old', 'R', (1.5, 5.0, 1.0, 4.8), 'old*  depth 1.5-5.0 (rear wall 1.2 m behind last row)'),
                         ('old', 'R', (1.5, 5.4, 1.0, 4.8), 'old*  depth 1.5-5.4 (0.8 m from rear wall)'),
                         ('new', 'P', (1.5, 5.0, 1.0, 5.2), 'P     depth 1.5-5.0 (0.8 m from rear wall) [spec]'),
                         ('new', 'P', (1.5, 4.6, 1.0, 5.2), 'P     depth 1.5-4.6 (1.2 m from rear wall)'),
                         ('new', 'P', (1.5, 4.2, 1.0, 5.2), 'P     depth 1.5-4.2')]:
    Rm = room(g, var); S = S_win(g, *win)
    Hf = Rm.H(FO, front_corners(g), S); Hr = Rm.H(FO, rear_corners(g), S)
    best = min(((J(Hf - a * np.exp(-2j * np.pi * FO * t)[:, None] * Hr), a, t) for a in np.arange(0.4, 1.01, 0.05) for t in np.arange(0.012, 0.0221, 0.0005)), key=lambda x: x[0])
    hc = Hf - best[1] * np.exp(-2j * np.pi * FO * best[2])[:, None] * Hr
    print(f"  {lab:52s} front-only J {J(Hf):.2f} dec40 {dec(Hf,40):.1f} | canceller a {best[1]:.2f} tau {best[2]*1e3:.1f}: J {best[0]:.2f} dec40 {dec(hc,40):.1f} dec45 {dec(hc,45):.1f} dec50 {dec(hc,50):.1f}")
print("\n(2) low modes: f, (nx,ny,nz) in room.py frame, Q;  zero-order Helmholtz f_H")
print("   wall beta(Re) at 28/40/60/120 Hz (pure wall, no aperture):", [round(RM.rebeta(min(RM.alpha_wall(f), .9)), 4) for f in (28, 40, 60, 120)], " beta_ap", RM.beta_ap)
for lab, g, var, pr in [('old (3 ap)', 'old', 'R', False), ('P uniform', 'new', 'P', False), ('R uniform', 'new', 'R', False), ('P pos-res', 'new', 'P', True), ('R pos-res', 'new', 'R', True)]:
    Rm = room(g, var, pos_resolved=pr); idx = np.argsort(Rm.ML[:, 0])[:6]
    C = Rm.V / (rho * c ** 2); Map = rho * Rm.leff / Rm.Sap / Rm.n_ap
    print(f"   {lab:11s}: " + ' '.join(f"{Rm.ML[i,0]:.1f}{tuple(Rm.ML[i,1:].astype(int))}Q{np.pi*Rm.ML[i,0]/Rm.d[i]:.1f}" for i in idx) + f" | f_H {1/(2*np.pi*np.sqrt(Map*C)):.1f} Hz")
print("   (room.py frame: nx = 6.2 m axis, ny = 5.8 m axis. New orientation: nx = width, ny = depth.)")
# (3) total opening leak index: sum over openings of mean-square p at the opening, re seat-average mean-square, 25-80 Hz
R1 = json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/part1_out.json'))
print("\n(3) total opening leak index, 25-80 Hz band, sum over openings (each 2.1 m2) re pooled seat average [dB]:")
for cfg in ('old*', 'P', 'R'):
    for ln in ('a front corners (2 drv)', 'b front corners 2/corner (4 drv, z.25+.90)', 'c front corners + rear-corner canceller', 'dH layout H (front+rear quarter pts, in phase)'):
        lk = R1[cfg]['lay'][ln]['leak']; tot = 10 * np.log10(sum(10 ** (v['band25_80'] / 10) for v in lk.values()))
        print(f"   {cfg:5s} {ln:48s} {tot:+.1f}  (" + ', '.join(f"{k} {v['band25_80']:+.1f}" for k, v in lk.items()) + ")")
