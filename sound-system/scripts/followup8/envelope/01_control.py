"""CONTROL CHECK (run first).  Reproduce the study's recorded rectangular-box result with own model:
1x 21SW152-4, 300 L, Fb 34 Hz, slot 604x177 mm (A 0.106908 m2), L 0.6512 m, 90 Vrms, 27 Hz BW4 high-pass.
Recorded (00 Simulator run cmxefokvk0021jp06fqpl4mt5, rev 20): Fb 34.0, port peak 16.0 m/s at 33.1 Hz,
pipe resonance 263.4 Hz, SPL 122.7/128.3/128.1/126.6/126.2 dB at 30/35/40/50/60 Hz, x max 12.7 mm at 26.7 Hz.
(README quotes 16.6-17.3 m/s: that was with the earlier 24 Hz high-pass; checked here too.)"""
import json, numpy as np, model as m
d = json.load(open('results/control_recorded_run3_final_COPY.json'))
R = {r['enclosureName']: r for r in d['results']}
r = R['FINAL 1x V300 Fb34 slot 604x177 HPF27']; fr = r['result']['frequencyResponse']
F = np.array([p['frequency'] for p in fr]); g = lambda k: np.array([p[k] for p in fr], float)
A, L = r['summary']['portArea'], r['summary']['portLength']
print(f"recorded: A {A} m2, L {L:.4f} m, Fb {r['summary']['Fb']}, pipe res {r['summary']['firstPortResonance']:.1f} Hz")
p = m.port(A, L)
print(f"own model lumped Fb from A,L with 0.85r+0.6r end corrections: {m.fb_lumped(0.3,[p]):.3f} Hz (recorded 34)")
print(f"own length_for_fb(34): {m.length_for_fb(0.3,A,34):.4f} m (recorded {L:.4f}); c/2L = {m.C/2/L:.1f} Hz (recorded {r['summary']['firstPortResonance']:.1f})")
# fit the one free parameter (box loss QL) to the recorded box impedance magnitude
best = None
for QL in np.arange(4, 20.01, 0.05):
    o = m.solve(F, 0.3, [p], QL=QL, fb_for_QL=34.0)
    e = np.sqrt(np.mean((20*np.log10(o['Zbox']/g('boxAcousticImpedanceMag')))**2))
    if best is None or e < best[1]: best = (QL, e)
QL = best[0]; print(f"fitted box loss QL = {QL:.2f} (rms error of box impedance {best[1]:.3f} dB over 15-300 Hz)")
o = m.solve(F, 0.3, [p], QL=QL, fb_for_QL=34.0)
band = (F >= 20) & (F <= 120)
def cmp(name, mine, rec, unit, rel=True):
    dd = (mine/rec - 1)*100 if rel else mine - rec
    print(f"  {name:28s} max |diff| 20-120 Hz: {np.max(np.abs(dd[band])):.3f} {'%' if rel else unit}")
cmp('SPL (splPhysical)', o['spl'], g('splPhysical'), 'dB', rel=False)
cmp('cone excursion', o['x'], g('excursion'), 'mm')
cmp('port air speed', o['v_in'][0], g('portVelocity'), 'm/s')
cmp('box pressure', o['pb'], g('boxPressureMag'), 'Pa')
cmp('electrical impedance', o['Zel'], g('impedance'), 'ohm')
ff = np.linspace(20, 80, 6001)
res = {}
for hp in (27.0, 24.0):
    oo = m.solve(ff, 0.3, [p], QL=QL, fb_for_QL=34.0, hpf=hp)
    i = np.argmax(oo['v_in'][0]); j = np.argmax(oo['x'])
    print(f"own model, {hp:.0f} Hz high-pass: port peak {oo['v_in'][0][i]:.2f} m/s at {ff[i]:.1f} Hz; x max {oo['x'][j]*1e3:.2f} mm at {ff[j]:.1f} Hz; "
          f"SPL 30/35/40/50/60 = " + "/".join(f"{np.interp(q,ff,oo['spl']):.1f}" for q in (30,35,40,50,60)))
    res[f'hpf{hp:.0f}'] = dict(v_peak=float(oo['v_in'][0][i]), f_v=float(ff[i]), x_max_mm=float(oo['x'][j]*1e3))
i = np.nanargmax(g('portVelocity'))
print(f"recorded, 27 Hz high-pass: port peak {g('portVelocity')[i]:.2f} m/s at {F[i]:.1f} Hz; x max {g('excursion')[band].max()*1e3:.2f} mm; "
      "SPL 30/35/40/50/60 = " + "/".join(f"{np.interp(q,F,g('splPhysical')):.1f}" for q in (30,35,40,50,60)))
print("recorded (report 13, 24 Hz high-pass, first table): 16.6-17.3 m/s across the nine boxes")
json.dump(dict(QL=QL, fit_rms_dB=best[1], control=res), open('results/01_control_fit.json', 'w'), indent=1)
# --- which voltage did the recorded run really use?  The simulator docs say load voltage = sqrt(P x Re).
print("\nvoltage test: own model at sqrt(2025 W x 3.3 ohm) = 81.75 Vrms instead of 90 Vrms")
o2 = m.solve(F, 0.3, [p], QL=QL, fb_for_QL=34.0, V=np.sqrt(2025 * 3.3))
for name, mine, rec in (('SPL (dB diff)', o2['spl'] - g('splPhysical'), None), ('cone excursion %', (o2['x'] / g('excursion') - 1) * 100, None), ('port air speed %', (o2['v_in'][0] / g('portVelocity') - 1) * 100, None)):
    print(f"  {name:20s} max |diff| 20-120 Hz: {np.max(np.abs(mine[band])):.3f}")
oo = m.solve(ff, 0.3, [p], QL=QL, fb_for_QL=34.0, V=np.sqrt(2025 * 3.3)); i = np.argmax(oo['v_in'][0])
print(f"  own model at 81.75 V, 27 Hz high-pass: port peak {oo['v_in'][0][i]:.2f} m/s at {ff[i]:.1f} Hz (recorded 16.02 at 33.1; live re-run 16.04 at 33.5); x max {oo['x'].max()*1e3:.2f} mm (recorded 12.73)")
oo = m.solve(ff, 0.3, [p], QL=QL, fb_for_QL=34.0, V=np.sqrt(2025 * 3.3), hpf=24.0)
print(f"  own model at 81.75 V, 24 Hz high-pass: port peak {oo['v_in'][0].max():.2f} m/s (report 13: 16.6-17.3 m/s)")
# force balance from the simulator's OWN live numbers at 33.2 Hz (run cmxim9dem0001jv06kaof5vhf): does 15.26 A move the cone that much?
I, u, pb, ph = 15.261, 1.2842, 3690.1, np.radians(-174.74)
Zm = 13.5616 + 1j * (95.957 - 93.916)
print(f"  simulator's own values at 33.2 Hz: force available Bl*I*sqrt2 = {32.5*I*np.sqrt(2):.0f} N peak; force its motion needs |Zm*u| + Sd*p_box <= {abs(Zm)*u + 0.168*pb:.0f} N"
      f" -> its current figure (which gives 90 V) and its motion figures do not belong to the same voltage; ratio {(abs(Zm)*u + 0.168*pb)/(32.5*I*np.sqrt(2)):.3f} (81.75/90 = 0.908)")
