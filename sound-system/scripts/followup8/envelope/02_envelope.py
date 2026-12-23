"""ENVELOPE: total port area 0.03-0.13 m2 on the 300 L / 34 Hz box, independent of where the port goes.
One variable at a time: only the total port area changes (length follows to hold 34 Hz).
Run 01_control.py first (it writes the fitted box-loss QL)."""
import json, numpy as np, model as m
QL = json.load(open('results/01_control_fit.json'))['QL']; m.QL_FIT = QL
VB, FB = 0.300, 34.0
V_TRUE = 90.0                         # Vrms actually at the terminals for "2025 W into 4 ohm nominal"
V_SIM = np.sqrt(2025 * 3.3)           # 81.75 Vrms: what the recorded simulator run really computed with (see report)
ff = np.linspace(25, 60, 3501)
def L_distributed(A, k_in, k_out, n=1):
    """physical length so that the box, with the port air treated as a transmission line, tunes to FB."""
    r = m.req(A); lo, hi = 0.01, 3.0
    for _ in range(40):
        mid = (lo + hi) / 2
        fb = m.fb_actual(VB, [m.port(A, mid, k_in * r, k_out * r, kind='distributed', n=n)], QL=QL, fb_for_QL=FB)
        if fb > FB: lo = mid
        else: hi = mid
    return mid
rows = []
areas = [0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10, 0.106908, 0.11, 0.12, 0.13]
for A in areas:
    r = m.req(A)
    Leff = A * m.C**2 / ((2 * np.pi * FB)**2 * VB)
    L145 = Leff - 1.45 * r           # study / simulator convention (0.85 r inside + 0.6 r outside)
    L170 = Leff - 1.70 * r           # both ends flanged (mouth flush in a big face; inner end flush in a panel)
    L207 = Leff - 2.07 * r           # both ends flanged AND sharing one extra surface (floor / wall) = area-doubling mirror
    p = m.port(A, L145)
    fb_built = m.fb_actual(VB, [m.port(A, L145, kind='distributed')], QL=QL, fb_for_QL=FB)   # what L145 really tunes to
    Ld145 = L_distributed(A, 0.85, 0.6)
    Ld200 = L_distributed(A, 0.85, 1.15)      # realistic A: mouth flush in a big face AND on the floor (computed k_out 1.15), inner end as the study
    Ld255 = L_distributed(A, 1.00, 1.55)      # realistic B: as A plus the other half's mouth alongside, or mouth on the end face beside the wall (k_out ~1.5-1.6); inner end along a panel
    od_ = m.solve(np.array([33.4]), VB, [m.port(A, Ld200, 0.85 * r, 1.15 * r, kind='distributed')], V=V_TRUE, fb_for_QL=FB); vratio = float(od_['v_mouth'][0][0] / od_['v_in'][0][0])
    o = m.solve(ff, VB, [p], V=V_TRUE, fb_for_QL=FB)
    i = np.argmax(o['v_in'][0]); v90 = o['v_in'][0][i]
    # level-dependent exit loss, K = 1 (sharp edges both ends, estimate) and K = 0.5 (well rounded)
    comp = {}
    for K in (0.5, 1.0, 1.5):
        on = m.solve(ff, VB, [dict(p, K=K)], V=V_TRUE, fb_for_QL=FB)
        dB = o['spl'] - on['spl']; band = (ff >= 30) & (ff <= 40)
        comp[K] = (float(dB[band].max()), float(on['v_in'][0].max()), float(np.interp(34, ff, dB)))
    # viscous wall loss Q of the duct at 34 Hz for a 3.4:1 slot (like 604x177) : Q = 2A/(P*delta_v) * Leff/L
    w_ = np.sqrt(A * 3.412); h_ = A / w_; P = 2 * (w_ + h_); dv = np.sqrt(2 * m.MU / (m.RHO * 2 * np.pi * FB))
    Qv = 2 * A / (P * dv) * Leff / max(L145, 1e-3)
    rows.append(dict(area_m2=A, r_eq_m=float(r), Leff_m=float(Leff),
                     L_study_k145_m=float(L145), L_flanged_both_k170_m=float(L170), L_floor_shared_k207_m=float(L207),
                     L_distributed_k145_m=float(Ld145), L_realistic_A_k200_distributed_m=float(Ld200), L_realistic_B_k255_distributed_m=float(Ld255), mouth_to_inner_speed_ratio=vratio,
                     fb_if_built_to_L_study_Hz=float(fb_built),
                     v_peak_90V_mps=float(v90), f_at_v_peak_Hz=float(ff[i]), v_peak_recorded_basis_mps=float(v90 * V_SIM / V_TRUE),
                     air_displacement_peak_mm=float(v90 / (2 * np.pi * ff[i]) * 1e3),
                     pipe_res_c_over_2L_Hz=float(m.C / (2 * L145)), pipe_res_with_ends_Hz=float(m.C / (2 * Leff)),
                     port_air_volume_L=float(A * L145 * 1e3),
                     compression_dB_30_40Hz_K0p5=comp[0.5][0], compression_dB_30_40Hz_K1=comp[1.0][0], compression_dB_30_40Hz_K1p5=comp[1.5][0],
                     v_peak_with_loss_K1_mps=comp[1.0][1], viscous_Q_slot_3p4to1=float(Qv)))
hdr = "A m2 | L k1.45 | L k1.70 | L k2.07 | L dist(1.45) | L realistic A (k2.0 dist) | L realistic B (k2.55 dist) | Fb if built to L k1.45 | v pk 90V | v pk rec.basis | at Hz | air travel pk mm | pipe c/2L | pipe w/ends | port air L | compr dB K.5/1/1.5 | v pk w/loss K1 | Qvisc"
print(hdr)
for q in rows:
    print(f"{q['area_m2']:.4f} | {q['L_study_k145_m']*1e3:5.0f} | {q['L_flanged_both_k170_m']*1e3:5.0f} | {q['L_floor_shared_k207_m']*1e3:5.0f} | {q['L_distributed_k145_m']*1e3:5.0f} | {q['L_realistic_A_k200_distributed_m']*1e3:5.0f} | {q['L_realistic_B_k255_distributed_m']*1e3:5.0f} | "
          f"{q['fb_if_built_to_L_study_Hz']:.1f} | {q['v_peak_90V_mps']:.1f} | {q['v_peak_recorded_basis_mps']:.1f} | {q['f_at_v_peak_Hz']:.1f} | {q['air_displacement_peak_mm']:.0f} | "
          f"{q['pipe_res_c_over_2L_Hz']:.0f} | {q['pipe_res_with_ends_Hz']:.0f} | {q['port_air_volume_L']:.0f} | {q['compression_dB_30_40Hz_K0p5']:.1f}/{q['compression_dB_30_40Hz_K1']:.1f}/{q['compression_dB_30_40Hz_K1p5']:.1f} | "
          f"{q['v_peak_with_loss_K1_mps']:.1f} | {q['viscous_Q_slot_3p4to1']:.0f}")
# sensitivity of the air speed to things other than area (control area only)
p = m.port(0.106908, m.length_for_fb(VB, 0.106908, FB))
print("\nsensitivity at A = 0.1069 m2 (true 90 Vrms, 27 Hz high-pass unless stated):")
for lab, kw in [('QL 5', dict(QL=5)), ('QL 8.35 (fit to simulator)', dict(QL=QL)), ('QL 15', dict(QL=15)), ('24 Hz high-pass', dict(hpf=24.0)), ('no high-pass', dict(hpf=None)),
                ('net volume 280 L, same port', dict(Vb=0.28)), ('net volume 320 L, same port', dict(Vb=0.32))]:
    Vb = kw.pop('Vb', VB); o = m.solve(ff, Vb, [p], V=V_TRUE, fb_for_QL=m.fb_lumped(Vb, [p]), **kw)
    print(f"  {lab:30s}: Fb {m.fb_lumped(Vb,[p]):.1f} Hz, v peak {o['v_in'][0].max():.1f} m/s at {ff[np.argmax(o['v_in'][0])]:.1f} Hz, x max 25-60 Hz {o['x'].max()*1e3:.1f} mm")
pts = dict(meta=dict(date='2026-12-11', status='MODELLED, nothing measured', box='1x B&C 21SW152-4, 300 L net, Fb 34 Hz, 27 Hz BW4 high-pass',
                     drive='v_peak_90V = true 90 Vrms at the terminals; v_peak_recorded_basis = 81.75 Vrms = what the recorded 00 Simulator run used for 2025 W (control: 16.0 m/s)',
                     lengths='physical length of ONE port carrying the whole area; realistic A = mouth in a big face on the floor (k_in 0.85, k_out 1.15), realistic B = plus neighbour mouth / side wall and inner end along a panel (k_in 1.0, k_out 1.55), both with the port air as a duct; expect the built length between A and B, trim by impedance sweep; k = total end correction in units of r_eq = sqrt(A/pi); "distributed" treats port air as a duct (shorter, more realistic)',
                     rule='speed depends only on TOTAL area (v = 1.89/A m/s at 90 V; 1.71/A on the recorded basis); for n identical ports use this table with the TOTAL area for speed and see 03_two_ports for length',
                     QL=QL, rho=m.RHO, c=m.C), points=rows)
json.dump(pts, open('results/envelope_points.json', 'w'), indent=1)
print("\nwrote results/envelope_points.json;  v*A at 90 V =", [round(q['v_peak_90V_mps'] * q['area_m2'], 3) for q in rows])
