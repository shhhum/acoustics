"""Report 42 - independent check of report 41's arithmetic (triangular sub base, standing waves, fit of the top)
and of the cross-report geometry (frame size, cone height, area ratios).  numpy only.
Triangle modes: closed form, plus a linear finite-ELEMENT solve on a node mesh (report 41 used cell-centred finite
differences) as an independent numerical check."""
import math, numpy as np
C = 343.0
print('--- sub base arithmetic')
A2 = 2 * 0.705 * 0.717; leg = math.sqrt(2 * A2); face = leg * math.sqrt(2); dep = leg / math.sqrt(2)
print(f' two boxes {A2:.4f} m2 -> legs {leg:.3f} m, face {face:.3f} m, depth on diagonal {dep:.3f} m   [41: 1.422 / 2.011 / 1.006]')
print(f' outer volume {A2*0.975:.3f} m3 whole, {A2*0.975/2:.3f} each half   [41: 0.986 / 0.493]')
w2 = 2 * 0.705; front = w2 / 2 + 0.717; reach = (front + w2 / 2) / math.sqrt(2); dead = (w2 / 2 * math.sqrt(2)) ** 2 / 2
print(f' turned pair: front face at {front:.3f} m on the diagonal, reaches {reach:.3f} m along each wall, dead triangle {dead:.3f} m2, total {A2+dead:.3f} m2   [41: 1.422 / 1.50 / 0.50 / 1.51]')
print(f' saving: {dead:.2f} m2 and {front-dep:.3f} m of projection   [41: 0.50 m2, 0.42 m]')
print(f' free front wall between two triangles in a 6.24 m wall: {6.24-2*leg:.2f} m   [41: 3.40]')
a_full = leg - 0.036 * math.sqrt(2) - 2 * 0.018; a_half = dep - 0.036 - 0.018 - 0.018 * math.sqrt(2); h = 0.975 - 0.018 - 0.036
print(f' inner leg: whole {a_full:.3f} m, half {a_half:.3f} m, inner height {h:.3f} m; half gross {0.5*a_half**2*h*1e3:.0f} L vs box {(0.705-0.036)*(0.717-0.054)*h*1e3:.0f} L   [41: 0.926 m, 0.921 m, 395 / 409 L]')
def tri_modes(a, h, n=6):
    out = []
    for m in range(0, 5):
        for q in range(0, m + 1):
            for p in range(0, 3):
                if m + q + p: out.append((C / 2 * math.sqrt((m * m + q * q) / a ** 2 + (p / h) ** 2), (m, q, p)))
    return sorted(out)[:n]
print('--- standing waves, closed form (m,n,p)')
print(' whole triangle :', ', '.join(f'{f:.1f} {i}' for f, i in tri_modes(a_full, h, 5)), '  [41: 128, 182, 186, 226]')
print(' one half       :', ', '.join(f'{f:.1f} {i}' for f, i in tri_modes(a_half, h, 4)), '  [41: 185, 186, 262, 263]')
bx = sorted([C / 2 / (0.705 - 0.036), C / 2 / (0.717 - 0.054), C / 2 / h]); print(' rectangular box:', ', '.join(f'{f:.1f}' for f in bx), '  [41: 186, 256, 259]')
def fem(a, N=36):
    idx = {}; pts = []
    for i in range(N + 1):
        for j in range(N + 1 - i):
            idx[(i, j)] = len(pts); pts.append((i * a / N, j * a / N))       # right angle at origin, legs on the axes
    n = len(pts); K = np.zeros((n, n)); M = np.zeros(n); hh = a / N; area = hh * hh / 2
    def add(t):
        P = np.array([pts[k] for k in t]); B = np.array([[P[1, 1] - P[2, 1], P[2, 1] - P[0, 1], P[0, 1] - P[1, 1]], [P[2, 0] - P[1, 0], P[0, 0] - P[2, 0], P[1, 0] - P[0, 0]]]) / (2 * area)
        Ke = area * B.T @ B
        for x in range(3):
            M[t[x]] += area / 3
            for y in range(3): K[t[x], t[y]] += Ke[x, y]
    for i in range(N):
        for j in range(N - i):
            add((idx[(i, j)], idx[(i + 1, j)], idx[(i, j + 1)]))
            if i + j < N - 1: add((idx[(i + 1, j)], idx[(i + 1, j + 1)], idx[(i, j + 1)]))
    Ms = 1 / np.sqrt(M); ev = np.linalg.eigvalsh(K * Ms[:, None] * Ms[None, :]); return [C / (2 * math.pi) * math.sqrt(max(e, 0)) for e in ev[1:4]]
f1, f2 = fem(a_full, 24), fem(a_full, 48)
print(' finite elements, whole triangle, in-plane (24 / 48 / extrapolated): ' + ', '.join(f'{x:.1f} / {y:.1f} / {y+(y-x)/3:.1f}' for x, y in zip(f1, f2)), ' [closed form 128.5, 181.7, 256.9]')
x = np.linspace(0, a_full, 9); u = np.cos(math.pi * x / a_full) + np.cos(math.pi * (a_full - x) / a_full)
print(f' lowest mode on the centre line (x + y = a): max |pressure| = {np.abs(u).max():.1e} (0 = node there: symmetric drivers cannot drive it)')
for fc in (100, 120):
    print(f' LR4 low-pass at {fc} Hz is {20*math.log10(1+(128.5/fc)**4):.1f} dB down at 128.5 Hz, {20*math.log10(1+(185.2/fc)**4):.1f} dB at 185 Hz   [41: 7-11 dB; 16 dB or more]')
print('--- top on the triangle')
print(f' box 0.70 wide toed 45 deg: rear corners at 0.350 m on the diagonal; front at {0.35+0.717:.3f}; overhang {0.35+0.717-dep:.3f} m; max depth without overhang {dep-0.35:.3f} m   [41: 62 mm, 0.656 m]')
print(f' two 62 mm chamfers remove {2*0.5*0.062**2*0.42*1e3:.1f} L (outside)   [41: 1.6 L]')
print('--- low-mid face')
Sd = 0.0531
print(f' inside {0.70-0.036:.3f} x {0.42-0.036:.3f} x {0.717-0.036:.3f} m = {(0.664*0.384*0.681)*1e3:.1f} L   [41: 173.6]')
print(f' two 319 mm frames in 664 mm: {664-638} mm spare; centre spacing {319+13} mm min, {323+18} mm with an 18 mm divider')
print(f' cell 0.323 x 0.384 = {0.323*0.384:.4f} m2 -> mouth/cone {0.323*0.384/Sd:.2f}, 10log = {10*math.log10(0.323*0.384/Sd):.2f} dB   [41: 2.34, +3.7]')
print(f' analysts\' mouth 0.33 x 0.40 = {0.132/Sd:.2f} x cone; two of them are {2*0.33+0.02:.2f} m wide and 0.40 m tall: larger than the 0.664 x 0.384 m inside face')
print(f' ratio 4: mouth height {4*2*Sd/0.664:.3f} m, box {4*2*Sd/0.664+0.036:.3f} m, stack {0.975+0.58+4*2*Sd/0.664+0.036:.3f} m   [41: 0.640, 0.676, 2.231]')
for S, lab in ((0.124, 'one cell'), (0.248, 'both cells'), (0.132, 'one 0.33x0.40'), (0.264, 'both 0.33x0.40')):
    print(f' mouth rule (circumference = wavelength) {lab}: free space {C/(2*math.pi*math.sqrt(S/math.pi)):.0f} Hz, against one large surface {C/(2*math.pi*math.sqrt(2*S/math.pi)):.0f} Hz')
print(f' mouth area for 100 Hz: free space {math.pi*(C/(2*math.pi*100))**2:.2f} m2, against one surface {math.pi*(C/(2*math.pi*100))**2/2:.2f} m2   [38 table 2.2 says 0.94 m2 "against one wall"; 41 and Addendum 4 say 0.47]')
print('--- cone height in the low-mid box (stack: sub 0.975, low-mid 0.42, horn box 0.58)')
top = 0.975 + 0.42; cmax = top - 0.018 - 0.319 / 2; cmid = 0.975 + 0.21
for HH, lab in ((1.71, 'horn centre used by report 40'), (top + 0.29, 'horn box centre'), (top + 0.018 + 0.497 / 2, 'horn mouth resting on the box floor')):
    print(f' {lab} {HH:.3f} m: cone as high as possible {HH-cmax:.3f} m below it, cone or mouth centred {HH-cmid:.3f} m; difference {cmax-cmid:.3f} m')
