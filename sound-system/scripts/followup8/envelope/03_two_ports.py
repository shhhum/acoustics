"""TWO PORTS.  (a) n identical ports vs one of the same TOTAL area.  (b) two ports of different length / area.
Baseline for every comparison: ONE port, 0.106908 m2, 0.6512 m, lumped (the reproduced control), true 90 Vrms.
One variable at a time: total area is held at 0.106908 m2 unless the row says otherwise."""
import json, numpy as np, model as m
QL = json.load(open('results/01_control_fit.json'))['QL']; m.QL_FIT = QL
VB, FB, AT = 0.300, 34.0, 0.106908
ff = np.linspace(20, 300, 5601)
base = m.solve(ff, VB, [m.port(AT, m.length_for_fb(VB, AT, FB), kind='distributed', perim=4*np.sqrt(AT))], fb_for_QL=FB)   # single port, also distributed, so only the port split differs
bb = (ff >= 28) & (ff <= 120); lo = (ff >= 25) & (ff <= 60)
print("(a) n identical ports, total area held at 0.106908 m2, study end corrections (0.85 r + 0.6 r of ONE port), lumped length")
print(" n | area each | L each mm | change vs one port | total port air L | wall perimeter m (square ports) | v peak m/s | pipe c/2L Hz | L each, distributed mm | viscous Q (square)")
out_a = []
for n in (1, 2, 3, 4):
    A = AT / n; r = m.req(A); Leff = AT * m.C**2 / ((2 * np.pi * FB)**2 * VB); L = Leff - 1.45 * r
    p = m.port(A, L, n=n); o = m.solve(ff, VB, [p], fb_for_QL=FB)
    lo_, hi_ = 0.05, 2.0
    for _ in range(40):
        mid = (lo_ + hi_) / 2
        if m.fb_actual(VB, [m.port(A, mid, kind='distributed', n=n)], QL=QL, fb_for_QL=FB) > FB: lo_ = mid
        else: hi_ = mid
    P = 4 * np.sqrt(A); dv = np.sqrt(2 * m.MU / (m.RHO * 2 * np.pi * FB)); Qv = 2 * A / (P * dv) * Leff / L
    print(f" {n} | {A:.4f} | {L*1e3:5.0f} | {(L-(Leff-1.45*m.req(AT)))*1e3:+5.0f} mm | {n*A*L*1e3:5.1f} | {n*P:.2f} | {o['v_in'][0][lo].max():.1f} | {m.C/2/L:.0f} | {mid*1e3:.0f} | {Qv:.0f}")
    out_a.append(dict(n=n, area_each=A, L_each_lumped=L, L_each_distributed=mid, v_peak_90V=float(o['v_in'][0][lo].max()), pipe_c_2L=m.C / 2 / L))
print("\n(b) two DIFFERENT ports on the same box.  Rule: 1/M_total = sum(A_i / (rho * Leff_i));  same pressure across both, so")
print("    air speed in each port is proportional to 1/Leff_i (NOT to its area):  v_i = v_single * Leff_single / Leff_i.")
S0 = AT / (AT * m.C**2 / ((2 * np.pi * FB)**2 * VB))
def second_len(A1, L1, A2):
    Le1 = L1 + 1.45 * m.req(A1); rem = S0 - A1 / Le1
    if rem <= 0: return None
    return A2 / rem - 1.45 * m.req(A2)
cases = [('equal areas, equal length', AT/2, None, AT/2), ('equal areas, short 650', AT/2, 0.650, AT/2), ('equal areas, short 550', AT/2, 0.550, AT/2),
         ('equal areas, short 450', AT/2, 0.450, AT/2), ('equal areas, short 400', AT/2, 0.400, AT/2),
         ('areas 2:1, SAME effective length', AT*2/3, 'same', AT/3), ('areas 2:1, big one short 500', AT*2/3, 0.500, AT/3), ('areas 2:1, small one short 400', AT/3, 0.400, AT*2/3)]
print(" case | A1 | L1 mm | A2 | L2 mm | Fb lumped | Fb distributed | v1 / v2 peak m/s (90 V) | v1 with exit loss K=1 | compression dB 30-40 Hz K=1 | worst SPL change 28-120 Hz vs ONE port, both distributed | pipe res. Hz (1 / 2)")
out_b = []
for lab, A1, L1, A2 in cases:
    Leff0 = AT / S0
    if L1 is None: L1 = Leff0 - 1.45 * m.req(A1); L2 = Leff0 - 1.45 * m.req(A2)
    elif L1 == 'same': L1 = Leff0 - 1.45 * m.req(A1); L2 = Leff0 - 1.45 * m.req(A2)
    else: L2 = second_len(A1, L1, A2)
    if L2 is None or L2 <= 0: print(f" {lab}: impossible (short port alone already tunes above 34 Hz)"); continue
    ps = [m.port(A1, L1, name='1'), m.port(A2, L2, name='2')]
    o = m.solve(ff, VB, ps, fb_for_QL=FB)
    on = m.solve(ff, VB, [dict(p, K=1.0) for p in ps], fb_for_QL=FB)
    pd = [dict(p, kind='distributed', perim=4 * np.sqrt(p['A'])) for p in ps]
    od = m.solve(ff, VB, pd, fb_for_QL=FB)
    d = od['spl'] - base['spl']; j = np.argmax(np.abs(d[bb]))
    comp = (o['spl'] - on['spl'])[(ff >= 30) & (ff <= 40)].max()
    fbd = m.fb_actual(VB, [dict(p, kind='distributed') for p in ps], QL=QL, fb_for_QL=FB)
    print(f" {lab} | {A1:.4f} | {L1*1e3:.0f} | {A2:.4f} | {L2*1e3:.0f} | {m.fb_lumped(VB, ps):.2f} | {fbd:.1f} | {o['v_in'][0][lo].max():.1f} / {o['v_in'][1][lo].max():.1f} | {on['v_in'][0][lo].max():.1f} | {comp:.1f} | {d[bb][j]:+.1f} dB at {ff[bb][j]:.0f} Hz | {m.C/2/L1:.0f} / {m.C/2/L2:.0f}")
    out_b.append(dict(case=lab, A1=A1, L1=L1, A2=A2, L2=L2, v1=float(o['v_in'][0][lo].max()), v2=float(o['v_in'][1][lo].max()), fb_distributed=float(fbd),
                      worst_dB_28_120=float(d[bb][j]), at_Hz=float(ff[bb][j])))
# single port, distributed, vs lumped baseline: what the port's own pipe behaviour does in the working band
for A in (0.07, AT, 0.13):
    L = m.length_for_fb(VB, A, FB); od = m.solve(ff, VB, [m.port(A, L, kind='distributed', perim=4*np.sqrt(A))], fb_for_QL=FB)
    ol = m.solve(ff, VB, [m.port(A, L)], fb_for_QL=FB); d = od['spl'] - ol['spl']; j = np.argmax(np.abs(d[bb])); k = np.argmax(np.abs(d))
    print(f"single port A {A:.4f} L {L*1e3:.0f}: distributed - lumped, worst 28-120 Hz {d[bb][j]:+.2f} dB at {ff[bb][j]:.0f} Hz; worst 20-300 Hz {d[k]:+.1f} dB at {ff[k]:.0f} Hz")
json.dump(dict(a=out_a, b=out_b), open('results/03_two_ports.json', 'w'), indent=1)
