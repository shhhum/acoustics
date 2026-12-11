"""GIVING UP THE PORT (question f): sealed box, or passive radiator(s).  What is lost at 28-40 Hz.
Control first: the study's recorded sealed run (370 L, 24 Hz high-pass, simulator '2025 W' = 81.75 Vrms):
112.4 / 116.1 / 118.1 / 119.5 dB at 25/30/35/40 Hz, x max 15.8 mm at 28.7 Hz."""
import json, numpy as np, model as m
QL = json.load(open('results/01_control_fit.json'))['QL']; m.QL_FIT = QL
ff = np.linspace(20, 120, 4001); F4 = (25, 28, 30, 34, 35, 40, 50)
at = lambda o, k, f: float(np.interp(f, ff, o[k]))
VS = np.sqrt(2025 * 3.3)
for QLs in (QL, 1e9):
    o = m.solve(ff, 0.370, [], V=VS, hpf=24.0, QL=QLs)
    print(f"control sealed 370 L, 81.75 V, 24 Hz HP, QL {QLs:.3g}: SPL 25/30/35/40 = " + "/".join(f"{at(o,'spl',f):.1f}" for f in (25, 30, 35, 40)) + f"; x max {o['x'].max()*1e3:.1f} mm at {ff[np.argmax(o['x'])]:.1f} Hz   (recorded 112.4/116.1/118.1/119.5; 15.8 mm at 28.7)")
print("\nall rows below: TRUE 90 Vrms, 27 Hz BW4 high-pass, half-space 1 m (model reads 0.84 dB above the recorded simulator tables because of the voltage)")
vent = m.solve(ff, 0.300, [m.port(0.106908, 0.6512)], fb_for_QL=34.0)
seal = m.solve(ff, 0.370, [], QL=1e9)
def row(lab, o, extra=''):
    print(f"  {lab:44s} SPL " + " ".join(f"{at(o,'spl',f):6.1f}" for f in F4) + "  | x mm " + " ".join(f"{at(o,'x',f)*1e3:5.1f}" for f in F4) + extra)
print("  " + " " * 44 + "     " + " ".join(f"{f:6d}" for f in F4) + "  |      " + " ".join(f"{f:5d}" for f in F4))
row('vented 300 L / 34 Hz (control)', vent); row('sealed 370 L (port plugged or left out)', seal)
print("  sealed minus vented, same voltage:            " + " ".join(f"{at(seal,'spl',f)-at(vent,'spl',f):+6.1f}" for f in F4))
# maximum clean level per frequency: smaller of rated voltage and the voltage that reaches Xmax 15 mm (no high-pass)
def maxspl(Vb, ports, pr=None, QLx=None):
    o1 = m.solve(ff, Vb, ports, V=1.0, hpf=None, pr=pr, QL=QLx, fb_for_QL=34.0)
    Vx = 0.015 / o1['x']; V = np.minimum(90.0, Vx)
    if pr: V = np.minimum(V, pr['Xmax'] / o1['x_pr'])
    return o1['spl'] + 20 * np.log10(V), V
mv, Vv = maxspl(0.300, [m.port(0.106908, 0.6512)]); ms, Vs = maxspl(0.370, [], QLx=1e9)
print("  max level (rated 90 V or Xmax 15 mm, whichever first), sine, per frequency:")
print("    vented: " + " ".join(f"{np.interp(f,ff,mv):6.1f}" for f in F4) + "   V: " + " ".join(f"{np.interp(f,ff,Vv):4.0f}" for f in F4))
print("    sealed: " + " ".join(f"{np.interp(f,ff,ms):6.1f}" for f in F4) + "   V: " + " ".join(f"{np.interp(f,ff,Vs):4.0f}" for f in F4))
print("    sealed - vented: " + " ".join(f"{np.interp(f,ff,ms)-np.interp(f,ff,mv):+6.1f}" for f in F4))
# passive radiators: generic 21-inch drone cones, same cone area and suspension as the driver (ASSUMED), mass added to tune 34 Hz
Sd, Cmp = 0.168, m.DRV['Cms']; Cab = 0.300 / (m.RHO * m.C**2); wb = 2 * np.pi * 34.0
Uport = float(np.max(vent['v_in'][0])) * 0.106908
print(f"\nport air volume swept at the worst frequency (vented, 90 V): {Uport/(2*np.pi*33.4)*1e3:.1f} L peak; the driver itself sweeps {Sd*0.015*1e3:.2f} L at Xmax")
for n in (1, 2, 3, 4):
    Mmp = n * Sd**2 / wb**2 * (1 / Cab + 1 / (n * Cmp * Sd**2)); fp = 1 / (2 * np.pi * np.sqrt(Mmp * Cmp)); Rmp = 2 * np.pi * fp * Mmp / 7.0
    pr = dict(Sd=Sd, Mmp=Mmp, Cmp=Cmp, Rmp=Rmp, n=n, Xmax=0.015)
    o = m.solve(ff, 0.300, [], pr=pr, QL=QL, fb_for_QL=34.0)
    row(f'{n} x 21-inch passive radiator, {Mmp:.2f} kg moving mass each', o, f"  | PR travel max {o['x_pr'].max()*1e3:.0f} mm at {ff[np.argmax(o['x_pr'])]:.0f} Hz; PR own notch {fp:.0f} Hz")
    print("    minus vented: " + " " * 30 + " ".join(f"{at(o,'spl',f)-at(vent,'spl',f):+6.1f}" for f in F4))
# softer, lower-loss drones (3x the compliance, Qm 15): best case for a passive radiator
for n in (1, 2):
    Cs = 3 * Cmp; Mmp = n * Sd**2 / wb**2 * (1 / Cab + 1 / (n * Cs * Sd**2)); fp = 1 / (2 * np.pi * np.sqrt(Mmp * Cs)); pr = dict(Sd=Sd, Mmp=Mmp, Cmp=Cs, Rmp=2 * np.pi * fp * Mmp / 15.0, n=n, Xmax=0.015)
    o = m.solve(ff, 0.300, [], pr=pr, QL=QL, fb_for_QL=34.0)
    row(f'{n} x soft low-loss 21-inch PR, {Mmp:.2f} kg each', o, f"  | PR travel max {o['x_pr'].max()*1e3:.0f} mm at {ff[np.argmax(o['x_pr'])]:.0f} Hz; PR own notch {fp:.0f} Hz")
    print("    minus vented: " + " " * 30 + " ".join(f"{at(o,'spl',f)-at(vent,'spl',f):+6.1f}" for f in F4))
