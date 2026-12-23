"""Rigid-frame assumption (wool cannot move) vs limp frame (wool free to move), and whether the layer choice survives.
Limp density: Panneton 2007 JASA 122 EL217, from memory; both limits asserted below."""
import csv, itertools
from common import *
F = np.geomspace(20, 10000, 400); TH, WG = tmm.paris_angles(64); TH2, WG2 = tmm.paris_angles(256); r0 = AIR.rho0
def limp(req, rho1, phi): rt = rho1+phi*r0; return (rt*req-r0**2)/(rt+req-2*r0)
assert abs(limp(5-3j, 1e12, .98)-(5-3j)) < 1e-6 and abs(limp(1e12, 40., .98)-(40+.98*r0)) < 1e-6
from soundroom import materials as mat
def wool(rho, d, frame, sc=1.):
    p = mat.jca_from_density(rho, sigma=sc*mat.sigma_bies_hansen(rho))
    def fn(f):
        r = porous.jca_density(f, p); r = limp(r, rho, p.phi) if frame == "limp" else r
        return porous.characteristic(r, porous.jca_bulk_modulus(f, p), f)
    return tmm.FluidLayer(d, fn)
def ev(ws, Rs, h, frame, sc=(1.,1.), tl=True, f=F):
    ly = [tmm.ScreenLayer(Rs, .3)]+[wool(r, d, frame, s) for (r, d), s in zip(ws, sc) if d > 0]+[tmm.PlateLayer(600*h, mat.plate_bending_stiffness(8e9, h, .3, .03))]
    R = (abs(tmm.reflection(tmm.surface_impedance(ly, f, TH, "air"), TH))**2)@WG
    return R, tmm.field_transmission_loss(ly, f, 256) if tl else None
R, T = ev([(40,.2),(160,.025)], 900, .006, "rigid"); q = compute_wall(stack(160), S)
assert np.max(abs(R-q["energy"]["reflected"])) < 1e-9 and np.max(abs(T-q["TL"]["field"])) < 1e-9; print("rigid branch reproduces compute_wall")
print("decoupling frequency sigma*phi^2/(2 pi rho1):", {r: round(mat.sigma_bies_hansen(r)*(1-r/2600)**2/2/np.pi/r) for r in (30,40,100,160)}, "Hz")
B = [(20,30),(30,50),(50,100),(100,150),(50,300),(300,1000),(1000,4000)]; rows = []; cur = {}
print("wall frame |", B, "| TL same bands")
for (n, ws, Rs, h) in (("control A",[(40,.2),(160,.025)],300,.009),("presented 160",[(40,.2),(160,.025)],900,.006),("presented 100",[(40,.2),(100,.025)],900,.006),("no cap 40x225",[(40,.225)],900,.006),("30x200|160x25",[(30,.2),(160,.025)],900,.006)):
    for fr in ("rigid", "limp"):
        R, T = ev(ws, Rs, h, fr); cur[n, fr] = R, T; x = [n, fr]+[round(band(F,R,*b),3) for b in B]+[round(band(F,T,*b),1) for b in B]; rows.append(x); print(x)
with open(OUT/"limp_vs_rigid.csv","w",newline="") as h: csv.writer(h).writerows([["wall","frame"]+[f"refl{a}-{b}" for a,b in B]+[f"TL{a}-{b}" for a,b in B]]+rows)
m = [600*.006, 600*.006+12]
print("field TL of bare 6 mm ply limp mass 3.6 and ply+wool mass 15.6 at 20/31.5/63 Hz:", [[round(float(v),1) for v in tmm.field_transmission_loss([tmm.PlateLayer(x)], [20,31.5,63], 256)] for x in m])
print("\nTwo-layer choice at 225 mm wool: front x cap, cap thickness in 25 mm steps; ranked on refl 50-300")
f = np.geomspace(20, 300, 120); out = []
for Rs, h, fr, sc in itertools.product((300, 900), (.006,), ("rigid","limp"), ((1,1),(.5,.5),(1.5,1.5),(1.5,.5),(.5,1.5))):
    res = []
    for r1 in (30, 40, 60):
        for r2 in (100, 160):
            for c in range(0, 5):
                if c == 0 and r2 == 160: continue
                R, _ = ev([(r1,.225-.025*c),(r2,.025*c)], Rs, h, fr, sc, False, f); res.append((band(f,R,50,300), band(f,R,20,50), r1, r2 if c else 0, 25*c))
    res.sort(); g = lambda *k: next(z for z in res if z[2:] == k)
    best40 = min(z for z in res if z[2] == 40); p = g(40,160,25); p1 = g(40,100,25); nc = g(40,0,0)
    line = [Rs, fr, *sc, "best", *res[0][2:], round(res[0][0],3), "best40", *best40[2:], round(best40[0],3), "160x25", round(p[0],3), round(p[1],3), "100x25", round(p1[0],3), round(p1[1],3), "nocap", round(nc[0],3), round(nc[1],3)]
    out.append(line); print(line)
with open(OUT/"choice_robustness.csv","w",newline="") as h: csv.writer(h).writerows([["Rs","frame","sigma_scale_front","sigma_scale_cap","","front","cap","cap_mm","refl50-300","","front","cap","cap_mm","refl50-300","","50-300","20-50","","50-300","20-50","","50-300","20-50"]]+out)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), dpi=140)
for n, c in (("presented 160","#1f4e79"),("presented 100","#d9822b")):
    for fr, ls in (("rigid","-"),("limp","--")):
        ax[0].semilogx(F, 100*cur[n,fr][0], c=c, ls=ls, label=f"{n}, {fr} frame"); ax[1].semilogx(F, cur[n,fr][1], c=c, ls=ls)
ax[0].set(xlabel="Hz", ylabel="% reflected, 0-78 deg field", xlim=(20,1000), ylim=(0,100), title="Reflected"); ax[1].set(xlabel="Hz", ylabel="TL, dB", xlim=(20,1000), ylim=(0,70), title="Transmission loss, no openings"); ax[0].legend(frameon=False)
for a in ax: a.minorticks_off(); a.grid(alpha=.3); a.set_xticks([20,50,100,200,500,1000],["20","50","100","200","500","1k"])
fig.tight_layout(); fig.savefig(OUT/"rigid_vs_limp.png")
