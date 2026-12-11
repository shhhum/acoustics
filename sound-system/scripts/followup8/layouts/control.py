"""Control check BEFORE any new result (2026-12-11): reproduce the rectangular box's recorded port.
Recorded (reports/13, 14; README Addendum item 5): 300 L net, Fb 34 Hz, slot area 0.1068 m2
(604 x 177 mm), centre-line length 0.650/0.651 m, implied end correction 1.45 x equivalent radius,
peak port air speed 16.6-17.3 m/s at 90 Vrms with a 24 Hz BW4 high-pass (simulator figure)."""
import math, numpy as np
C, RHO, FB = 343.0, 1.204, 34.0
K_END = 1.45                                  # total end correction / equivalent radius (report 14 item 9)
A_REF, L_REF, V_REF = 0.1068, 0.650, 0.300
V_REC = (16.6, 17.3); V_MID = 17.0
U_PK = V_MID * A_REF                          # peak port volume velocity at 90 V, m3/s (recorded speed x area)
def end_corr(a): return K_END * math.sqrt(a / math.pi)
def helmholtz_fb(areas, lengths, V):
    s = sum(a / (L + end_corr(a)) for a, L in zip(areas, lengths))
    return C / (2 * math.pi) * math.sqrt(s / V)
def length_for(areas, V, fb=FB):
    """Common physical length of parallel ports (each with its own end correction) tuning V to fb."""
    target = (2 * math.pi * fb / C) ** 2 * V
    lo, hi = -0.5, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        s = sum(a / (mid + end_corr(a)) for a in areas)
        if s > target: lo = mid
        else: hi = mid
    return (lo + hi) / 2
# lumped vented-box model: same equations as scripts/followup/corner-plinth-vented/portsize.py (copied, not imported)
D = dict(Re=3.3, Le=0.0015, Bl=32.5, Mms=0.46, Cms=5.10436e-5, Rms=13.5616, Sd=0.168)
def hpf(f, fc=24.0):
    s = 1j * f / fc
    return s ** 4 / ((s ** 2 + 0.7654 * s + 1) * (s ** 2 + 1.8478 * s + 1))
def lumped_port_speed(Vb, fb, Ap, V=90.0, QL=10, fc=24.0):
    f = np.logspace(np.log10(15), np.log10(200), 1600); w = 2 * np.pi * f
    Ze = D['Re'] + 1j * w * D['Le']
    Cab = Vb / (RHO * C ** 2); Map = 1 / ((2 * np.pi * fb) ** 2 * Cab); Ral = QL * 2 * np.pi * fb * Map
    Zb = 1 / (1j * w * Cab + 1 / (1j * w * Map) + 1 / Ral)
    Vin = V * np.sqrt(2) * hpf(f, fc)
    u = (D['Bl'] * Vin / Ze) / (D['Rms'] + 1j * w * D['Mms'] + 1 / (1j * w * D['Cms']) + D['Bl'] ** 2 / Ze + D['Sd'] ** 2 * Zb)
    Up = u * D['Sd'] * Zb / (1j * w * Map)
    i = np.abs(Up).argmax()
    return np.abs(Up)[i] / Ap, f[i], np.abs(Up)[i]
if __name__ == '__main__':
    print("CONTROL 1 - Helmholtz length of the rectangular box's slot")
    L = length_for([A_REF], V_REF)
    print("  my estimate: %.3f m   recorded: 0.650-0.651 m   (fb back-check with L=0.650: %.2f Hz, recorded 34)" % (L, helmholtz_fb([A_REF], [L_REF], V_REF)))
    print("CONTROL 2 - peak port air speed at 90 Vrms, 24 Hz BW4 high-pass, 300 L / 34 Hz / 0.1068 m2")
    v, f, U = lumped_port_speed(V_REF, FB, A_REF)
    print("  my lumped model: %.1f m/s peak at %.1f Hz (volume velocity %.2f m3/s)" % (v, f, U))
    print("  recorded: simulator 16.6-17.3 m/s; report 13 notes the lumped pre-sizing needed ~18 %% more area than the simulator")
    print("  -> lumped/simulator ratio here: %.2f.  Simulator figure is used for all scaling below (U_pk = %.3f m3/s)." % (v / V_MID, U_PK))
    v27, f27, _ = lumped_port_speed(V_REF, FB, A_REF, fc=27.0)
    print("  (same model with the 27 Hz BW4 high-pass the README now specifies: %.1f m/s at %.1f Hz)" % (v27, f27))
    for Vb in (0.280, 0.300, 0.320):
        v, f, U = lumped_port_speed(Vb, FB, A_REF)
        print("  sensitivity: net volume %.0f L -> lumped %.1f m/s" % (Vb * 1e3, v))
