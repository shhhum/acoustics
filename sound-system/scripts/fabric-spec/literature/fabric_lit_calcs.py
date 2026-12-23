#!/usr/bin/env python3
"""Literature-role calculations for the fabric-skin specification (2026-12-23).

Inputs are numbers read on primary sources (cited inline); everything printed is a
calculation [C] from those numbers. Re-run: python3 fabric_lit_calcs.py > fabric_lit_calcs_output.txt

Sources of input data
- Tang, Jeong & Yan, JASA 144(2) EL100 (2018), Table 1 (24 woven fabrics): air permeability
  (ISO 9237) at 50/100/150/200 Pa and specific airflow resistance (ISO 9053).
  https://backend.orbit.dtu.dk/ws/files/152225525/1.5049708.pdf
- Jones & Watson (NASA Langley), wire-mesh facesheets, NLF = Rf(2.0 m/s)/Rf(0.2 m/s) = 1.11-1.16.
  https://ntrs.nasa.gov/api/citations/20110012672/downloads/20110012672.pdf
- Fabric impedance model: Pieren, Textile Res. J. 82(9) 864 (2012) as quoted in Tang et al. Eq. (5):
  Zs = Rs*(j w m)/(Rs + j w m)  (flow resistance in parallel with the fabric's own mass).
"""
import numpy as np

RHO, C = 1.204, 343.0
Z0 = RHO * C  # ~413 Pa.s/m

# ---------------------------------------------------------------- 1. Tang Table 1
# name, surface density kg/m2, Q(mm/s) at 50,100,150,200 Pa, Rs ISO 9053 (Pa.s/m)
TANG = [
 ("F-1",0.292,486.4,753.2,951.7,1113.3,28.6),("F-2",0.319,504.0,799.2,1010.9,1222.9,32.4),
 ("F-3",0.253,568.8,887.8,1124.6,1349.1,34.8),("F-4",0.366,391.5,598.4,771.8,915.9,37.7),
 ("F-5",0.324,410.7,670.4,864.5,1015.5,38.8),("F-6",0.371,422.7,679.6,871.5,1019.3,39.0),
 ("F-7",0.373,385.3,611.2,806.2,968.7,45.0),("F-8",0.367,384.2,602.8,791.7,947.8,48.1),
 ("F-9",0.288,387.3,628.8,825.6,982.8,49.0),("F-10",0.301,342.5,547.1,732.4,888.4,49.4),
 ("F-11",0.326,338.4,522.3,689.2,827.9,49.5),("F-12",0.306,349.7,534.7,699.3,836.8,52.0),
 ("F-13",0.232,420.5,704.0,918.9,1093.6,52.6),("F-14",0.229,461.5,748.6,969.1,1151.7,55.0),
 ("F-15",0.368,416.7,655.3,845.3,995.4,64.5),("F-16",0.345,287.2,456.7,585.0,706.9,67.2),
 ("F-17",0.228,248.6,421.1,565.9,707.6,68.6),("F-18",0.276,326.9,519.9,695.2,842.9,72.6),
 ("F-19",0.247,481.7,805.4,1034.9,1262.2,79.0),("F-20",0.248,342.0,555.3,744.3,903.3,114.0),
 ("F-21",0.356,303.9,482.1,623.1,752.6,116.0),("F-22",0.315,255.5,411.9,544.7,664.7,129.0),
 ("F-23",0.273,261.6,436.4,578.2,718.0,135.0),("F-24",0.245,236.5,401.5,540.9,681.2,172.0),
]
DP = np.array([50.0, 100.0, 150.0, 200.0])

print("== 1. Tang et al. Table 1: apparent Rs = dp/Q at each test pressure, and Forchheimer fit dp = a*u + b*u^2")
print("fabric  Rs9053  dp/Q@50  @100  @150  @200   a(Pa.s/m)  b(Pa.s2/m2)  u_knee=a/b (m/s)")
ratios = {50: [], 100: [], 200: []}
a_all, b_all = [], []
for name, m, q50, q100, q150, q200, rs in TANG:
    u = np.array([q50, q100, q150, q200]) / 1000.0
    app = DP / u
    A = np.vstack([u, u * u]).T
    (a, b), *_ = np.linalg.lstsq(A, DP, rcond=None)
    a_all.append(a); b_all.append(b)
    for k, v in zip((50, 100, 200), (app[0], app[1], app[3])):
        ratios[k].append(v / rs)
    print(f"{name:5s} {rs:7.1f} {app[0]:8.0f} {app[1]:5.0f} {app[2]:5.0f} {app[3]:5.0f} {a:10.1f} {b:11.1f} {a/b:10.2f}")
for k in ratios:
    r = np.array(ratios[k])
    print(f"ratio (dp/Q at {k} Pa)/(ISO 9053 Rs): median {np.median(r):.2f}, min {r.min():.2f}, max {r.max():.2f}")
a_all, b_all = np.array(a_all), np.array(b_all)
print(f"Forchheimer linear term a: median {np.median(a_all):.0f} Pa.s/m (range {a_all.min():.0f}-{a_all.max():.0f}); "
      f"ISO 9053 median {np.median([t[6] for t in TANG]):.0f}")
print(f"quadratic term b: median {np.median(b_all):.0f} Pa.s2/m2 (range {b_all.min():.0f}-{b_all.max():.0f})")
print("NOTE: only 4 pressure points per fabric and no repeat data in the paper -> a and b are rough (n=1 per point).")

# ---------------------------------------------------------------- 2. conversion table
print("\n== 2. Linear conversion Rs = dp / v  (v in m/s; 1 mm/s = 1 l/m2/s; 1 cfm/ft2 = 5.08 mm/s)")
print("Rs target   ISO9237@100Pa  ISO9237@200Pa  ASTM D737 @125Pa")
print("(Pa.s/m)    (mm/s=l/m2/s)  (mm/s=l/m2/s)  (cfm/ft2)")
for rs in (10, 25, 50, 100, 150, 200, 300, 400, 1000):
    print(f"{rs:6d} {100/rs*1000:14.0f} {200/rs*1000:14.0f} {125/rs*1000/5.08:14.0f}")
print("These are LINEAR (Darcy) equivalents; section 1 shows real fabrics read 2-6x 'more resistive' at 50-200 Pa.")

# ---------------------------------------------------------------- 3. insertion loss
def il_db(rs, m, f):
    w = 2 * np.pi * f
    zs = rs * (1j * w * m) / (rs + 1j * w * m)
    return 20 * np.log10(np.abs(1 + zs / (2 * Z0)))

print("\n== 3. Normal-incidence plane-wave insertion loss of a thin limp resistive sheet in free air")
print("IL = 20 log10 |1 + Zs/(2 rho c)|, Zs = Rs || j w m ; rho c = %.0f" % Z0)
fs = [30, 60, 100, 400, 1000, 4000, 10000, 18000]
for m in (0.10, 0.25):
    print(f"-- surface mass {m*1000:.0f} g/m2")
    print("Rs\\f   " + "".join(f"{f:>8d}" for f in fs) + "   resistive limit")
    for rs in (10, 25, 50, 100, 150, 200, 400, 1000):
        print(f"{rs:5d}  " + "".join(f"{il_db(rs, m, f):8.2f}" for f in fs) + f"   {20*np.log10(1+rs/(2*Z0)):8.2f}")
print("Rs giving a resistive-limit IL of 0.5 / 1.0 / 2.0 / 3.0 dB:",
      ", ".join(f"{2*Z0*(10**(x/20)-1):.0f}" for x in (0.5, 1.0, 2.0, 3.0)), "Pa.s/m")

# ---------------------------------------------------------------- 4. level dependence
print("\n== 4. Acoustic particle velocity vs SPL (plane-wave, u = p/(rho c)) and non-linear resistance increment")
b_med = float(np.median(b_all))
print(f"using Forchheimer b (median of Tang fits) = {b_med:.0f} Pa.s2/m2; describing-function increment for a sine: dR = (8/(3 pi)) * b * u_peak")
print("SPL_peak(dB)  p_peak(Pa)  u_peak(m/s)  dR(Pa.s/m)  extra IL on a 50 Pa.s/m cloth (dB)")
for spl in (94, 110, 120, 130, 136, 142, 150):
    p = 20e-6 * 10 ** (spl / 20)
    u = p / Z0
    dR = 8 / (3 * np.pi) * b_med * u
    extra = 20 * np.log10((1 + (50 + dR) / (2 * Z0)) / (1 + 50 / (2 * Z0)))
    print(f"{spl:8d} {p:12.1f} {u:11.3f} {dR:10.1f} {extra:14.2f}")
print("130 dB peak at 1 m from a point-like source -> 136 dB at 0.5 m, 142 dB at 0.25 m, 150 dB at 0.1 m (6 dB per halving; near a horn mouth the true value is lower than this spherical extrapolation).")

# ---------------------------------------------------------------- 5. absorber facing
def miki(sigma, f):
    x = f / sigma
    zc = Z0 * (1 + 5.50 * (x * 1000) ** -0.632 - 1j * 8.43 * (x * 1000) ** -0.632)
    k = 2 * np.pi * f / C * (1 + 7.81 * (x * 1000) ** -0.618 - 1j * 11.41 * (x * 1000) ** -0.618)
    return zc, k

def alpha(rs, m, f, d=0.1, sigma=10000.0):
    zc, k = miki(sigma, f)
    zb = -1j * zc / np.tan(k * d)
    w = 2 * np.pi * f
    zs = rs * (1j * w * m) / (rs + 1j * w * m) if rs > 0 else 0
    z = zb + zs
    return 1 - np.abs((z - Z0) / (z + Z0)) ** 2

print("\n== 5. Normal-incidence absorption of 100 mm rockwool (Miki model, 10 kPa.s/m2, rigid back) with a fabric facing (250 g/m2)")
fa = [63, 125, 250, 500, 1000, 2000, 4000, 8000]
print("Rs\\f   " + "".join(f"{f:>7d}" for f in fa))
for rs in (0, 50, 100, 200, 400, 800, 1500, 3000):
    print(f"{rs:5d}  " + "".join(f"{alpha(rs, 0.25, f):7.2f}" for f in fa))
print("Miki/Delany-Bazley is outside its validated range below ~f/sigma = 0.01 (100 Hz here); low-frequency rows are indicative only.")
