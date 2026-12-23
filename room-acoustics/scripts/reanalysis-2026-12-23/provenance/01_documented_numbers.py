"""Control, independent TMM check, layer-order check vs stored run, and a line-by-line check of documented numbers."""
import csv, json
import numpy as np
from common import *
control()

# --- independent implementation (no soundroom import used below): JCA + TMM written from the published equations
def indep(layers, Rs, ms, hp, f, nth=2000):
    r0, c, eta, kap, g, cp, P0 = 1.204, 343.0, 1.82e-5, .0257, 1.4, 1006.0, 101325.0
    w = 2*np.pi*f; th = np.radians(78)*(np.arange(nth)+.5)/nth; W = np.sin(2*th); W /= W.sum()
    ct, stt = np.cos(th), np.sin(th); num = np.zeros((len(f)), float); tau = num.copy()
    for i, wi in enumerate(w):
        kx = wi/c*stt; A = np.ones(nth, complex); B = np.zeros(nth, complex); C = B.copy(); D = A.copy()
        def mul(a, b, c2, d):
            nonlocal A, B, C, D
            A, B, C, D = A*a+B*c2, A*b+B*d, C*a+D*c2, C*b+D*d
        jm = 1j*wi*ms; mul(1, Rs*jm/(Rs+jm), 0, 1)
        for rho, t in layers:
            s = 3.18e-9*rho**1.53/(8e-6)**2; ph = 1-rho/2600; a = 1.05 if rho >= 90 else 1.0
            L = np.sqrt(8*a*eta/(s*ph)); Lp = 2*L
            re = a*r0/ph*(1+s*ph/(1j*wi*r0*a)*np.sqrt(1+4j*a*a*eta*r0*wi/(s*L*ph)**2))
            K = g*P0/ph/(g-(g-1)/(1-8j*kap/(Lp**2*cp*r0*wi)*np.sqrt(1+1j*Lp**2*cp*r0*wi/(16*kap))))
            kk = np.sqrt(wi**2*re/K-kx**2); Z = wi*re/kk; q = kk*t/1000      # Z = omega*rho/kz
            mul(np.cos(q), 1j*Z*np.sin(q), 1j*np.sin(q)/Z, np.cos(q))
        h = hp/1000; Dp = 8e9*h**3*(1+.03j)/12/(1-.09); mul(1, 1j*(wi*600*h-Dp*kx**4/wi), 0, 1)
        z = r0*c/ct; den = A+B/z+z*C+D
        num[i] = (abs((A+B/z-z*C-D)/den)**2)@W; tau[i] = (abs(2/den)**2)@W
    return num, -10*np.log10(tau)
f = np.geomspace(20, 10000, 400)
for lab, L, fm, pm in [("wall A", [(40,200),(160,25)], 1, 9), ("saved winner", [(30,200),(160,25)], 1, 9), ("presented", [(40,200),(160,25)], 3, 6)]:
    R, TL = indep(L, 300*fm, .3, pm, f); m = metrics(wall(L, fm, pm)); lowf = f < 1500
    print(f"independent {lab}: refl50-300={bm(f,R,50,300):.4f} engine {m['lo']:.4f}; max|dR| all f {abs(R-m['R']).max():.4f}; max|dTL| <1.5k {abs(TL-m['TLf'])[lowf].max():.3f}, all f {abs(TL-m['TLf']).max():.2f} dB")

# --- layer order: stored run 20260831-204154 (inputs = saved winner) vs file order and reversed
rd = ROOT/"data/runs/20260831-204154-a67b6fd2"; st = json.load(open(rd/"wall.json"))
a0 = np.array(st["alpha_air"]["field"]); print("\nstored run layer table:", [x["layer"] for x in st["layers"]])
w = WallStack(**json.load(open(ROOT/"data/walls/30x200|160x25 winner.json")))
print("saved file layer list :", [(l.density, l.thickness) for l in w.layers])
for lab, x in [("file order (160 at ply)", wall([(30,200),(160,25)])), ("reversed (160 at fabric)", wall([(160,25),(30,200)]))]:
    m = metrics(x); print(f"  {lab}: max|alpha - stored| = {abs(1-m['R']-a0).max():.2e}; refl50-300 {m['lo']:.3f}; warnings {m['warn']}")
m = metrics(w); print("  saved file itself      : max|alpha - stored| = %.2e" % abs(1-m['R']-a0).max())

# --- documented numbers
T = []  # section, label, layers, fabric, ply, metric, documented
def add(sec, lab, L, met, val, fab=1, ply=9): T.append((sec, lab, L, fab, ply, met, val))
P=12
for L,l,t in [([(20,237)],.236,20),([(20,119),(140,118)],.295,32),([(20,158),(140,79)],.244,27),([(20,79),(60,79),(140,79)],.277,30)]:
    add("grading 250/ply12",name(L),L,"lo",l,ply=P); add("grading 250/ply12",name(L),L,"tl",t,ply=P)
for L,l,mm,t in [([(20,200),(140,40)],.204,.043,21),([(20,185),(0,15),(140,40)],.214,.043,21),([(20,175),(0,25),(140,40)],.221,.043,21),([(20,240)],.227,.044,18),([(20,140),(0,60),(140,40)],.250,.044,20)]:
    add("reflection-first 250/ply9",name(L),L,"lo",l); add("reflection-first 250/ply9",name(L),L,"300-2000",mm); add("reflection-first 250/ply9",name(L),L,"tl",t)
for L,l,t in [([(30,150),(160,25),(0,15)],.284,20),([(30,200),(160,25),(0,15)],.229,23),([(30,300),(160,75),(0,15)],.179,36),
              ([(30,150),(0,15),(160,25)],.284,20),([(30,200),(0,15),(160,25)],.229,23),([(30,300),(0,15),(160,75)],.179,36),
              ([(30,175),(0,15)],.317,17),([(30,225),(0,15)],.258,20),([(30,375),(0,15)],.189,28)]:
    add("buildable",name(L),L,"lo",l); add("buildable",name(L),L,"tl",t)
for L,v in [([(30,200),(160,25)],.310),([(30,75),(60,75),(160,75)],.320),([(30,50),(40,50),(60,50),(100,50),(160,25)],.332)]:
    add("sharp vs gradient (splits not recorded)",name(L),L,"50-150",v)
for c,v in [(100,(.525,.525,.326,.093)),(140,(.570,.540,.315,.093)),(160,(.590,.548,.311,.093))]:
    for b,x in zip(("20-30","30-50","50-150","150-300"),v): add("sub-band cap",f"30x200|{c}x25|g15",[(30,200),(c,25),(0,15)],b,x)
for b,x in zip(("20-30","30-50","50-150","150-300"),(.447,.517,.357,.094)): add("sub-band cap","30x225|g15",[(30,225),(0,15)],b,x)
for L,l,s,t in [([(40,150),(0,15),(160,25)],.302,.61,22),([(40,175),(0,15),(160,50)],.265,.63,27),([(40,275),(160,100),(0,15)],.244,.54,43)]:
    add("40/160 only",name(L),L,"lo",l); add("40/160 only",name(L),L,"20-50",s); add("40/160 only",name(L),L,"tl",t)
for L,l,t in [([(40,175),(0,15)],.331,19),([(40,225),(0,15)],.287,22),([(40,375),(0,15)],.249,32)]:
    add("40/160 only",name(L),L,"lo",l); add("40/160 only",name(L),L,"tl",t)
for L,a,b,l,t in [([(40,200),(160,25)],.63,.58,.269,(16.5,34.8,67.8)),([(40,175),(160,50)],.68,.61,.269,(19.0,37.9,77.0))]:
    n="final 235"; add(n,name(L),L,"20-30",a); add(n,name(L),L,"30-50",b); add(n,name(L),L,"lo",l)
    for q,x in zip((63,250,1000),t): add(n,name(L),L,f"TL{q}",x)
for c,rf,tl in [(160,(.620,.562,.401,.207,.106,.111,.159),(14.5,15.1,16.8,20.5,28.2,50.7,83.4)),(100,(.572,.544,.420,.211,.106,.111,.159),(12.3,12.6,14.0,18.2,27.4,49.4,78.5))]:
    for (b,x,y) in zip(("20-30","30-50","50-100","100-150","150-300","300-1000","1000-4000"),rf,tl):
        L=[(40,200),(c,25)]; add("presented (dec. 2026-12-06)",name(L),L,b,x,3,6); add("presented (dec. 2026-12-06)",name(L),L,"TL"+b,y,3,6)
def get(m, k):
    if k in ("lo","tl"): return m[k]
    if k.startswith("TL"): return m["TLo"][float(k[2:])] if "-" not in k else bm(m["f"],m["TLf"],*map(float,k[2:].split("-")))
    return bm(m["f"],m["R"],*map(float,k.split("-")))
cache={}; rows=[]
for sec,lab,L,fb,pl,k,v in T:
    key=(tuple(L),fb,pl)
    if key not in cache: cache[key]=(metrics(wall(L,fb,pl),S_UI),metrics(wall(L,fb,pl),S_SW))
    a=get(cache[key][0],k)
    try: b=get(cache[key][1],k)
    except ValueError: b=float("nan")
    tl = k=="tl" or k.startswith("TL"); tol=.6 if tl and v==int(v) else .11 if tl else (.0051 if v==round(v,2) and k in("20-30","30-50","20-50") else .0016)
    best=min(abs(a-v),abs(b-v) if np.isfinite(b) else 9)
    rows.append([sec,lab,fb,pl,k,v,round(a,4),round(b,4),"OK" if best<=tol else f"DIFF {best:+.3f}"])
with open(OUT/"documented_numbers.csv","w",newline="") as fh:
    c=csv.writer(fh); c.writerow("section stack fabric_mm ply_mm metric documented engine_grid20-10k engine_grid31-8k status".split()); c.writerows(rows)
print()
for r in rows: print(f"{r[0][:28]:28s} {r[1]:26s} {r[4]:>9s} doc {r[5]:<6} | {r[6]:<8} {r[7]:<8} {r[8]}")
print(sum(r[-1]=="OK" for r in rows),"of",len(rows),"documented numbers reproduce")
