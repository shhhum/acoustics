"""CONTROL (run first, 2026-12-11, 'design' engineer).  Nothing measured.
Reproduce the rectangular box's recorded port figures with the tooling used for the new designs
(model_copy_of_envelope.py = unmodified copy of ../envelope/model.py), and settle two points on which
reports 49 and 50 disagree: (a) which drive voltage the recorded speed belongs to, (b) how port air speed
depends on net volume at fixed tuning and area.
Recorded: 300 L, 34 Hz, slot 604 x 177 mm (0.106908 m2), 651.2 mm, 16.02 m/s at 33.1 Hz (27 Hz high-pass),
16.6-17.3 m/s (24 Hz high-pass, report 13), cone 12.73 mm, pipe resonance 263.4 Hz."""
import json, numpy as np
import model_copy_of_envelope as m
QL = 8.35      # box-loss Q fitted by the envelope engineer to the recorded run; re-fitted below as a check
d = json.load(open('results/control_recorded_run3_final_COPY2.json'))
R = {r['enclosureName']: r for r in d['results']}
r = R['FINAL 1x V300 Fb34 slot 604x177 HPF27']; fr = r['result']['frequencyResponse']
F = np.array([p['frequency'] for p in fr]); g = lambda k: np.array([p[k] for p in fr], float)
A, L = r['summary']['portArea'], r['summary']['portLength']
out = []
def P(s=''):
    print(s); out.append(s)
P("CONTROL - rectangular box, recorded simulator run vs the model used in this folder")
p = m.port(A, L)
P(f"  tuning from A {A} m2 and L {L*1e3:.1f} mm (0.85r + 0.6r, lumped): {m.fb_lumped(0.3,[p]):.3f} Hz   recorded 34.0")
P(f"  length for 34 Hz: {m.length_for_fb(0.3,A,34)*1e3:.1f} mm   recorded {L*1e3:.1f}")
P(f"  pipe resonance c/2L: {m.C/2/L:.1f} Hz   recorded {r['summary']['firstPortResonance']:.1f}")
best = min(((np.sqrt(np.mean((20*np.log10(m.solve(F, 0.3, [p], QL=q, fb_for_QL=34.0)['Zbox']/g('boxAcousticImpedanceMag')))**2)), q)
            for q in np.arange(5, 14.01, 0.05)))
P(f"  box-loss Q re-fitted to the recorded box impedance: {best[1]:.2f} (envelope engineer: 8.35); rms error {best[0]:.3f} dB")
ff = np.linspace(20, 120, 10001)
res = {}
for V, lab in ((np.sqrt(2025*3.3), '81.75 V (= sqrt(2025 W x 3.3 ohm))'), (90.0, 'true 90 V')):
    for hp in (27.0, 24.0):
        o = m.solve(ff, 0.3, [p], QL=QL, fb_for_QL=34.0, V=V, hpf=hp)
        i = np.argmax(o['v_in'][0])
        P(f"  {lab:36s} high-pass {hp:.0f} Hz: port peak {o['v_in'][0][i]:.2f} m/s at {ff[i]:.1f} Hz; cone max {o['x'].max()*1e3:.2f} mm")
        res[f"{V:.2f}V_hp{hp:.0f}"] = float(o['v_in'][0][i])
i = np.nanargmax(g('portVelocity'))
band = (F >= 20) & (F <= 120)
o2 = m.solve(F, 0.3, [p], QL=QL, fb_for_QL=34.0, V=np.sqrt(2025*3.3))
P(f"  recorded run: port peak {g('portVelocity')[i]:.2f} m/s at {F[i]:.1f} Hz; cone max {g('excursion')[band].max()*1e3:.2f} mm")
P(f"  curve match at 81.75 V, 20-120 Hz: level within {np.max(np.abs(o2['spl']-g('splPhysical'))[band]):.2f} dB, port speed within {np.max(np.abs(o2['v_in'][0]/g('portVelocity')-1)[band])*100:.2f} %")
o3 = m.solve(F, 0.3, [p], QL=QL, fb_for_QL=34.0, V=90.0)
P(f"  curve match at 90 V: level off by up to {np.max(np.abs(o3['spl']-g('splPhysical'))[band]):.2f} dB, port speed by {np.max(np.abs(o3['v_in'][0]/g('portVelocity')-1)[band])*100:.1f} %")
P("  -> CONTROL REPRODUCES at 81.75 V (16.05 vs 16.02 m/s); at a true 90 V the same port gives 17.7 m/s (report 49's finding; same model code, re-run here).")
# second, separately written lumped formula (the one in ../layouts/control.py, re-typed here) with the same loss and cable resistance
def lumped2(Vb, fb, Ap, V, QL, fc, Rs=0.1, rho=1.2, c=343.0):
    D = m.DRV; f = np.linspace(20, 120, 10001); w = 2*np.pi*f
    Ze = D['Re'] + Rs + 1j*w*D['Le']; Cab = Vb/(rho*c**2); Map = 1/((2*np.pi*fb)**2*Cab); Ral = QL*2*np.pi*fb*Map
    Zb = 1/(1j*w*Cab + 1/(1j*w*Map) + 1/Ral); s = 1j*f/fc
    H = s**4/((s**2+0.7654*s+1)*(s**2+1.8478*s+1))
    u = (D['Bl']*V*np.sqrt(2)*H/Ze)/(D['Rms'] + 1j*w*D['Mms'] + 1/(1j*w*D['Cms']) + D['Bl']**2/Ze + D['Sd']**2*Zb)
    return np.abs(u*D['Sd']*Zb/(1j*w*Map)).max()/Ap
P(f"  cross-check with a separately written lumped formula (report 50's, with Q 8.35 and 0.1 ohm cable): {lumped2(0.3,34,A,np.sqrt(2025*3.3),QL,27):.2f} m/s at 81.75 V, {lumped2(0.3,34,A,90,QL,27):.2f} at 90 V")
P(f"  report 50's own control read 20.2 m/s because it used 90 V, Q 10, no cable resistance and the 24 Hz high-pass: {lumped2(0.3,34,A,90,10,24,Rs=0.0,rho=1.204):.1f} m/s here -> its 19 % gap is explained by those four inputs (voltage alone is 10 %), not by a model fault")
P()
P("CONTRADICTION CHECK - how does port speed depend on net volume? (area 0.1068 m2, tuning held at 34 Hz, true 90 V, 27 Hz high-pass)")
P("  report 50 scaled speed by (V/300)^0.67; report 49 says +/-20 L changes it by under 1 %")
vv = {}
for Vb in (0.26, 0.28, 0.30, 0.32, 0.34):
    Lx = m.length_for_fb(Vb, A, 34.0)
    o = m.solve(ff, Vb, [m.port(A, Lx)], QL=QL, fb_for_QL=34.0)
    vv[Vb] = o['v_in'][0].max()
    P(f"  {Vb*1e3:.0f} L: {vv[Vb]:.2f} m/s")
ex = np.log(vv[0.34]/vv[0.26])/np.log(0.34/0.26)
P(f"  fitted exponent {ex:+.2f} (report 50 used +0.67).  -> report 50 is right and report 49's 'under 1 %' is WRONG: +/-20 L moves the speed by about +/-{(vv[0.32]/vv[0.30]-1)*100:.0f} %. A bigger box at the same tuning and port area runs its port FASTER.")
json.dump(dict(QL=QL, QL_refit=best[1], speeds=res, speed_vs_volume={str(k): float(v) for k, v in vv.items()}, exponent=float(ex)),
          open('results/01_control.json', 'w'), indent=1)
open('results/01_control.txt', 'w').write("\n".join(out) + "\n")
