"""Practical-review calculations for the fabric-skin spec (role: review-practical).
Desk calculations only; nothing measured. 2026-12-23. Author: Claude Fable 5.2.
Inputs taken from the 'literature' and 'calc' role reports (not re-derived here):
  b_med = 137 Pa.s^2/m^2  median quadratic coefficient, 24 spun-yarn wovens (Tang et al. via literature report)
  rho*c = 413 Pa.s/m
"""
import numpy as np
RC = 413.0
B = 137.0
out = []
P = out.append

def perm(a, dp, b=B):
    """face velocity (mm/s) solving dp = a*u + b*u^2"""
    return 1000 * (-a + np.sqrt(a * a + 4 * b * dp)) / (2 * b)

P("1. Does ISO 9237 air permeability discriminate low Rs? (two-term model dp = a*u + b*u^2, b=137)")
P("   a = low-speed Rs. Columns: reading in mm/s at each test pressure; 'lin' = linear 1000*dp/a")
P("   Rs    @10Pa  @20Pa  @50Pa  @100Pa @200Pa | lin@100Pa")
for a in (10, 25, 50, 100, 200, 300, 400):
    P("   %4d  %6.0f %6.0f %6.0f %6.0f %6.0f | %6.0f" % (a, *[perm(a, d) for d in (10, 20, 50, 100, 200)], 1000 * 100 / a))
for d in (10, 50, 100, 200):
    P("   ratio reading(Rs=25)/reading(Rs=50) at %3d Pa: %.2f ; (Rs=50)/(Rs=100): %.2f"
      % (d, perm(25, d) / perm(50, d), perm(50, d) / perm(100, d)))
P("   sensitivity to b (0.5x, 2x) at 100 Pa for Rs=50: %.0f / %.0f mm/s" % (perm(50, 100, B / 2), perm(50, 100, 2 * B)))

P("")
P("2. Layer-stacking trick for the microphone test: IL_N = 20log10(1 + N*Rs/(2*rho*c)) (clamped, layers spaced)")
P("   Rs     N=1    N=2    N=4    N=8")
for rs in (10, 25, 50, 100, 200, 400):
    P("   %4d  %5.2f  %5.2f  %5.2f  %5.2f" % (rs, *[20 * np.log10(1 + n * rs / (2 * RC)) for n in (1, 2, 4, 8)]))
P("   invert: Rs = 2*rho*c*(10^(IL_N/20)-1)/N. Error in Rs from +-0.3 dB measurement repeatability:")
for rs in (25, 50, 100):
    for n in (1, 4):
        il = 20 * np.log10(1 + n * rs / (2 * RC))
        lo = 2 * RC * (10 ** ((il - 0.3) / 20) - 1) / n
        hi = 2 * RC * (10 ** ((il + 0.3) / 20) - 1) / n
        P("   true Rs %3d, N=%d: IL %.2f dB -> Rs read %.0f..%.0f" % (rs, n, il, lo, hi))

P("")
P("3. DIY flow rig (no microphone): pressure drop dp = Rs*u (+b*u^2) across a 100 mm dia sample; flow read in a 40 mm throat")
A_s = np.pi * 0.05 ** 2; A_t = np.pi * 0.02 ** 2
P("   area ratio sample/throat = %.2f" % (A_s / A_t))
P("   u_face m/s  throat m/s   dp(Rs=25) dp(Rs=50) dp(Rs=100) dp(Rs=200) dp(Rs=400)  [Pa, incl. b term]")
for u in (0.05, 0.1, 0.15, 0.3, 0.6):
    P("   %8.2f  %9.2f   " % (u, u * A_s / A_t) + " ".join("%9.1f" % (rs * u + B * u * u) for rs in (25, 50, 100, 200, 400)))
P("   plane-wave particle velocity u=p/(rho*c): 130 dB pk -> %.2f m/s; 136 -> %.2f; 142 -> %.2f"
  % tuple(20e-6 * 10 ** (L / 20) / RC for L in (130, 136, 142)))
P("   (peak levels: p_pk = 20e-6*10^(L/20))")

P("")
P("4. Sample weighing with a kitchen scale (1 g resolution): mass of a square sample and resolution as % ")
for side in (0.2, 0.3, 0.5):
    for gsm in (150, 250):
        m = gsm * side * side
        P("   %2.0f cm square, %3d g/m2 -> %5.1f g ; 1 g = %.1f %%" % (side * 100, gsm, m, 100 / m))

P("")
P("5. Width versus panel size and quantity (room 6.2 x 5.8 x 2.8 m, all four walls, no deductions)")
per = 2 * (6.2 + 5.8); area = per * 2.8
P("   perimeter %.1f m, wall area %.1f m2" % (per, area))
for usable, wrap in ((1.60, 0.10), (1.68, 0.10), (1.60, 0.15)):
    wmax = usable - 2 * wrap
    P("   usable width %.2f m, wrap/selvedge allowance %.2f m each side -> max panel face width %.2f m" % (usable, wrap, wmax))
for pw in (0.6, 1.2, 1.4):
    n = int(np.ceil(per / pw)); drop = 2.8 + 0.3
    P("   panel width %.1f m: %d drops x %.1f m = %.0f m run; +10%% spare = %.0f m (one drop per width; 0.6 m panels get 2 per width -> %.0f m)"
      % (pw, n, drop, n * drop, 1.1 * n * drop, 1.1 * np.ceil(n / 2) * drop if pw <= 0.7 else 1.1 * n * drop))
P("   railroaded (weft vertical) needs usable width >= 2.8 m + wrap = ~3.0-3.1 m")

P("")
P("6. Sag from fabric growth: slack fabric over span L with length growth e -> mid sag s = L*sqrt(3e/8) (shallow parabola)")
for L in (0.6, 1.2, 2.8):
    P("   span %.1f m: " % L + ", ".join("e=%.1f%% -> %.0f mm" % (e, 1000 * L * np.sqrt(3 * e / 100 / 8)) for e in (0.1, 0.3, 0.5, 1.0)))
P("   pre-stretch needed to stay taut = at least the expected growth; e.g. 1%% growth needs >1%% mounting stretch")

open("review_practical_output.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
