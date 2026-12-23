"""Control: the recorded rectangular box (300 L, 34 Hz, slot 604 x 177 mm, 651.2 mm, 27 Hz high-pass) with the
reviewer's own model.  Recorded values typed from README (Addendum item 5) and report 51 section 7:
34.0 Hz / 651.2 mm / 263.4 Hz / 16.02 m/s / 12.73 mm.  The recorded simulator curve is read ONLY for comparison
(data file, not code).  MODELLED, nothing measured."""
import json, numpy as np, rv_model as m
out = []
def P(s=''):
    print(s); out.append(s)
A = 0.106908; V = 0.300
r = np.sqrt(A / np.pi)
Leff = A * m.C**2 / ((2 * np.pi * 34.0)**2 * V)
L = Leff - 1.45 * r
P("CONTROL - rectangular box, reviewer's own model")
P(f"  length for 34 Hz with 0.85 r + 0.6 r end corrections: {L*1e3:.1f} mm (recorded 651.2);  c/2L {m.C/2/L:.1f} Hz (recorded 263.4)")
P(f"  datasheet consistency: Fs from Mms and the Vas compliance {1/(2*np.pi*np.sqrt(0.46*m.driver()['Cms'])):.2f} Hz (datasheet 32); Qes from Mms, Bl, Re at 32 Hz {2*np.pi*32*0.46*3.3/32.5**2:.3f} (datasheet 0.31)")
f = np.linspace(20, 130, 5501)
rec = json.load(open('../design/results/control_recorded_run3_final_COPY2.json'))['results'][0]
fr = rec['result']['frequencyResponse']
keys = list(fr[0].keys()); P("  recorded curve fields: " + ", ".join(keys))
res = {}
for kind in ('MBL', 'FQ'):
    for QL in (7.0, 8.35, 15.0):
        for Vr, lab in ((np.sqrt(2025 * 3.3), '81.75 V = sqrt(2025 W x 3.3 ohm)'), (90.0, 'true 90 V')):
            for hp in (27.0, 24.0):
                p = m.Port(A, L, 0.85 * r, 0.6 * r, line=False)
                o = m.run(f, V, [p], Vrms=Vr, hpf=hp, QL=QL, drv=m.driver(kind))
                v = o['v_in'][0]
                P(f"  driver set {kind}, box-loss Q {QL:5.2f}, {lab:34s}, high-pass {hp:.0f} Hz: port peak {v.max():.2f} m/s at {f[np.argmax(v)]:.1f} Hz; cone max {o['x'][f>=25].max()*1e3:.2f} mm; tuning (impedance dip) {m.tuning(V,[p],QL=QL,drv=m.driver(kind)):.2f} Hz")
                res[f"{kind}_{QL}_{Vr:.2f}_{hp}"] = float(v.max())
P("  recorded: 16.02 m/s (27 Hz high-pass), 16.6-17.3 m/s (24 Hz), cone 12.73 mm")
# what terminal voltage does the recorded excursion / level imply?  compare level at 60 Hz (little port influence)
try:
    ff = np.array([q['frequency'] for q in fr]); ms = np.array([q['maxSpl'] for q in fr])
    g = lambda k: np.array([q[k] for q in fr])
    b = (ff > 20) & (ff < 120)
    P("  CURVE MATCH against the recorded run, 20-120 Hz (lumped port, no port radiation resistance):")
    for Vr in (np.sqrt(2025 * 3.3), 90.0):
        for QL in (7.0, 8.35):
            o = m.run(ff, V, [m.Port(A, L, 0.85 * r, 0.6 * r, line=False)], Vrms=Vr, hpf=27.0, QL=QL)
            P(f"    {Vr:.2f} V, loss Q {QL}: port speed within {100*np.max(np.abs(o['v_in'][0][b]/g('portVelocity')[b]-1)):.1f} %, cone travel within {100*np.max(np.abs(o['x'][b]/g('excursion')[b]-1)):.1f} %, impedance within {100*np.max(np.abs(o['Zel'][b]/g('electricalImpedanceMag')[b]-1)):.1f} %; peak {o['v_in'][0].max():.2f} m/s (recorded {g('portVelocity').max():.2f})")
    Vimp = g('apparentPower') / g('currentDraw')
    P("  DRIVE VOLTAGE in the recorded run: apparentPower / currentDraw = " + ", ".join(f"{np.interp(q, ff, Vimp):.2f} V at {q} Hz" for q in (33.1, 60, 100, 200)))
    P(f"    = 90 V x the 27 Hz high-pass ({90/np.sqrt(1+(27/33.1)**8):.2f} V at 33.1 Hz).  So the simulator's ELECTRICAL outputs are at 90 V, while its cone travel,")
    P("    port speed and level match only at 81.75 V = sqrt(2025 x 3.3): the run is internally inconsistent by sqrt(3.3/4).")
    res['V_electrical_100Hz'] = float(np.interp(100, ff, Vimp))
except Exception as e:
    P(f"  (recorded curve comparison skipped: {e})")
P("\nSPEED vs NET VOLUME (area 0.1069 m2, tuning held at 34 Hz by the length, true 90 V, 27 Hz high-pass, loss Q 8.35)")
vv = []
for Vb in (0.26, 0.28, 0.30, 0.32, 0.34):
    Le = A * m.C**2 / ((2 * np.pi * 34.0)**2 * Vb)
    o = m.run(f, Vb, [m.Port(A, Le - 1.45 * r, 0.85 * r, 0.6 * r, line=False)], QL=8.35)
    vv.append(o['v_in'][0].max()); P(f"  {Vb*1e3:.0f} L: {vv[-1]:.2f} m/s")
ex = np.polyfit(np.log([0.26, 0.28, 0.30, 0.32, 0.34]), np.log(vv), 1)[0]
P(f"  exponent {ex:+.2f};  +/-20 L -> {100*(vv[3]/vv[2]-1):+.1f} / {100*(vv[1]/vv[2]-1):+.1f} %")
res['vol_exponent'] = float(ex)
P("\nTWO-PORT RULE (own derivation: both ports see the same box pressure p; each is a mass M_i = rho L_i / A_i;")
P("  U_i = p / (jw M_i)  ->  air speed v_i = U_i / A_i = p / (jw rho L_i): independent of area, inversely as effective length;")
P("  total 1/M = sum A_i / (rho L_i)  ->  Fb = c/2pi sqrt( sum(A_i/L_i) / V ).)  Numerical check with the full model:")
for (A1, L1, A2, L2) in ((A / 2, 0.9, A / 2, 0.9), (A / 2, 0.75, A / 2, 1.125), (2 * A / 3, 0.9, A / 3, 0.9), (A / 3, 0.6, 2 * A / 3, 1.2)):
    pp = [m.Port(A1, L1, 0, 0, line=False), m.Port(A2, L2, 0, 0, line=False)]
    o = m.run(f, V, pp, QL=8.35)
    P(f"  areas {A1:.4f}/{A2:.4f}, effective lengths {L1:.3f}/{L2:.3f}: formula {m.fb_formula(V,pp):.2f} Hz, impedance dip {m.tuning(V,pp,QL=8.35):.2f} Hz; peak speeds {o['v_in'][0].max():.2f}/{o['v_in'][1].max():.2f} m/s, ratio {o['v_in'][0].max()/o['v_in'][1].max():.3f} (L2/L1 = {L2/L1:.3f})")
P("\nSMALL'S VENT RULE (JAES 21(6) 1973, Part II, as quoted by a secondary source): S_v >= 0.8 fB VD (SI)")
VD = 0.168 * 0.015
P(f"  VD = Sd Xmax = {VD*1e3:.2f} L, fB 34 Hz -> S_v >= {0.8*34*VD:.4f} m2;  primary 0.1156 m2 = {0.1156/(0.8*34*VD):.2f} x, fallback 0.0957 m2 = {0.0957/(0.8*34*VD):.2f} x, rectangular 0.1069 m2 = {0.1069/(0.8*34*VD):.2f} x")
open('results/01_control.txt', 'w').write("\n".join(out) + "\n"); json.dump(res, open('results/01_control.json', 'w'), indent=1)
