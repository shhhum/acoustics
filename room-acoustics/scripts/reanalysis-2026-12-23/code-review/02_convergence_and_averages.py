"""Angle/frequency grid convergence; averaging conventions; angle limits."""
import csv
from common import *
from soundroom import statistical as st
W = {"presented_160": stack(160), "presented_100": stack(100), "control_A": stack(160, Fabric(thickness=.001), 9)}
B = [(20,30),(50,100),(50,300),(1000,4000)]; rows = []
def met(w, **k):
    r = compute_wall(w, WallSolverSettings(**{**dict(f_min=20, f_max=10000, n_freq=400, n_theta=64), **k})); f = r["f"]
    return [band(f, r["energy"]["reflected"], *b) for b in B] + [band(f, r["TL"]["field"], 50, 100), tl_oct(r), band(f, r["TL"]["field"], 1000, 4000)], r
hd = ["wall","n_theta","n_freq"] + [f"refl{a}-{b}" for a,b in B] + ["TL50-100","TL125oct","TL1-4k"]; print(hd)
for n, w in W.items():
    for nt in (16, 32, 64, 128):
        for nf in (100, 400, 1600):
            m, _ = met(w, n_theta=nt, n_freq=nf); rows.append([n, nt, nf]+[f"{x:.5f}" for x in m]); print(rows[-1])
with open(OUT/"convergence.csv", "w", newline="") as h: csv.writer(h).writerows([hd]+rows)
w = W["presented_160"]
print("theta max:", {t: [round(x, 4) for x in met(w, theta_field_max=t)[0]] for t in (60, 78, 85, 90)})
print("sweep_wall grid (160 f, 32 th, 31.5-8k):", [round(x,4) for x in met(w, f_min=31.5, f_max=8000, n_freq=160, n_theta=32)[0][1:]])
_, r = met(w); f = np.array(r["f"]); R = np.array(r["energy"]["reflected"]); TL = np.array(r["TL"]["field"])
print("refl 50-300 mean: over log f", band(f, R, 50, 300), " over linear f", np.trapezoid(np.interp(g:=np.linspace(50,300,4000), f, R), g)/250)
print("TL band: mean of dB (used) vs -10log mean tau")
for lo, hi in ((20,30),(50,100),(88.4,176.8),(150,300),(300,1000),(1000,4000)):
    print(f"  {lo}-{hi}: {band(f,TL,lo,hi):.2f}  {-10*np.log10(band(f,10**(-TL/10),lo,hi)):.2f}")
print("presented 125 octave", tl_oct(r), "sweep 'tl_lo' style mean of octave dB 63/125/250:", np.mean([tl_oct(r,x) for x in (63,125,250)]))
t = -10*np.log10(np.array(r["energy"]["transmitted"])); print("TL (256 angles) vs -10log energy.transmitted (64 angles): max diff dB", np.max(abs(t-TL)), "at", f[np.argmax(abs(t-TL))])
