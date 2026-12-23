"""Independent physics review of the fabric-skin studies. Own code; imports nothing from calc/.
Run: python3 review_physics.py > review_physics_output.txt
"""
import numpy as np
rho, c = 1.204, 343.0
Z0 = 413.0   # as used by the studies (rho*c = %.1f here)
def Zsheet(Rs, m, f):
    w = 2*np.pi*f
    if m is None: return Rs+0j           # clamped
    if Rs is None: return 1j*w*m          # impervious
    return Rs*1j*w*m/(Rs+1j*w*m)
def IL(Rs, m, f, th=0.0, z0=Z0):
    return 20*np.log10(abs(1+Zsheet(Rs, m, f)*np.cos(th)/(2*z0)))
print("=== A. Insertion loss, limp sheet Rs || jwm, normal incidence ===")
print("controls: Rs=0 ->", IL(0, .3, 1000), "; impervious 0.3 kg/m2 @100/1k/10k:",
      [round(IL(None, .3, f), 3) for f in (100, 1e3, 1e4)], "; clamped Rs=100:", round(IL(100, None, 50), 3))
fs = [20, 50, 100, 200, 500, 1000, 5000, 20000]
print("m=0.300 (calc table)   Rs: " + " ".join(f"{f:>6}" for f in fs) + "  clamped")
for Rs in (10, 25, 50, 100, 200, 400, 1000):
    print(f"{Rs:>24} " + " ".join(f"{IL(Rs,.3,f):6.2f}" for f in fs) + f"  {IL(Rs,None,1):6.2f}")
print("m=0.250 (literature table) 30/100/400/1k Hz")
for Rs in (25, 50, 100, 200, 400, 1000):
    print(f"{Rs:>6} " + " ".join(f"{IL(Rs,.25,f):6.2f}" for f in (30, 100, 400, 1000, 10000)))
print("mass effect at 100 Hz (100/200/300/400 g) and f_t at 300 g")
for Rs in (50, 100, 400):
    print(Rs, [round(IL(Rs, m, 100), 2) for m in (.1, .2, .3, .4)], round(Rs/(2*np.pi*.3), 0))
print("Rs for IL ceiling:", {L: round(2*Z0*(10**(L/20)-1), 1) for L in (.25, .5, 1, 2, 3)})
print("oblique incidence, clamped, IL(theta)=20log(1+Rs cos(theta)/2rc): Rs=100 at 0/30/60 deg:",
      [round(IL(100, None, 1, np.radians(a)), 2) for a in (0, 30, 60)])
print("ripple from reflection |R|=Rs/(2rc+Rs):", {Rs: (round(20*np.log10(1+Rs/(826+Rs)), 2), round(20*np.log10(1-Rs/(826+Rs)), 2)) for Rs in (25, 50, 100, 200)})
print("products IL max: ", {Rs: round(IL(Rs, None, 1), 2) for Rs in (11, 47, 107, 166, 250, 484, 957, 2241)})
print("transparency 95%% -> Rs =", round(2*Z0*np.sqrt(.05)/(1-np.sqrt(.05)), 0))

print("\n=== level dependence ===")
for L in (120, 130, 136, 142):
    p = 2e-5*10**(L/20); u = p/Z0; dR = 8/(3*np.pi)*137*u
    print(f"{L} dB pk: p={p:.1f} Pa u={u:.3f} m/s dR={dR:.1f}  extra IL on 25/50: "
          f"{IL(25+dR,None,1)-IL(25,None,1):.2f} / {IL(50+dR,None,1)-IL(50,None,1):.2f} dB;"
          f"  mesh b=13: {IL(50+8/(3*np.pi)*13*u,None,1)-IL(50,None,1):.3f}")
# NASA: R(u)=a+b u, R(2)/R(0.2)=1.16 with R(0.2)~150
a_ = 150/(1+0.2*0.16/1.768); b_ = 0.16*150/1.8
print("NASA 150-rayl mesh: b (lit formula 150*0.16/1.8) =", round(b_, 1), "; exact with R(0.2)=150: b=", round(0.16*150/1.8, 1))

print("\n=== C. unit conversions ===")
cfm = 0.3048**3/60/0.3048**2
print("1 cfm/ft2 = %.3f mm/s ; 1 m/s = %.2f cfm/ft2" % (cfm*1e3, 1/cfm))
print("20 mm WG = %.1f Pa -> Rs*q(l/m2/s) = %.3g ; 70 mbar, ml/cm2/min -> %.3g" % (20*9.80665, 20*9.80665*1e3, 7000/(1e-6/1e-4/60)))
for Rs in (10, 25, 50, 100, 200, 300, 400, 1000):
    print(f"Rs {Rs:>5}: {1e5/Rs:>7.0f} mm/s@100Pa {2e5/Rs:>7.0f} @200Pa {125/Rs/cfm:>6.0f} cfm/ft2@125Pa")
print("8000 l/min/m2 = %.1f mm/s -> %.0f Pa.s/m if at 100 Pa" % (8000/60, 100/(8/60)))
print("Texaa 2096/6596 l/m2/s: @100Pa", round(1e5/2096, 1), round(1e5/6596, 1), " @200Pa", round(2e5/2096, 1), round(2e5/6596, 1))
print("oz/lin yd @66in -> g/m2: 16.0 ->", round(16*28.3495/(0.9144*66*.0254)), "; 15.2 ->", round(15.2*28.3495/(0.9144*66*.0254)))
print("Reynolds Rs50@100Pa, 30%% open, 0.2 mm pore:", round(2/0.3*2e-4/1.5e-5))
print("Tang two-term median fabric a=82,b=137: dp/u at 100 Pa:", end=" ")
u = (-82+np.sqrt(82**2+4*137*100))/(2*137); print(f"u={u*1e3:.0f} mm/s, apparent Rs={100/u:.0f} (ratio {100/u/82:.1f})")
for a in (25, 50, 100, 200):
    out = []
    for dp in (100, 200):
        for b in (13, 137):
            u = (-a+np.sqrt(a*a+4*b*dp))/(2*b); out.append(f"{u*1e3:.0f}")
    print(f"  true Rs {a}: mm/s at 100Pa (b=13 / b=137) = {out[0]} / {out[1]} ; at 200Pa = {out[2]} / {out[3]}")

print("\n=== B. absorber facing (Miki, bulk-reacting, facing in series) ===")
def miki(f, sig):
    X = f/sig
    Zc = rho*c*(1+0.070*X**-0.632-1j*0.107*X**-0.632)
    k = 2*np.pi*f/c*(1+0.109*X**-0.618-1j*0.160*X**-0.618)
    return Zc, k
def alpha(f, th, layers, Rs, m, backing=None):
    """layers listed from backing to room side: (d, sigma). backing None=rigid, else limp plate mass with air behind."""
    k0 = 2*np.pi*f/c; s = np.sin(th); ct = np.cos(th)
    Z = None if backing is None else 1j*2*np.pi*f*backing+rho*c/ct
    for d, sig in layers:
        Zc, k = miki(f, sig); kx = np.sqrt(k*k-(k0*s)**2+0j)
        if kx.imag > 0: kx = -kx
        Zl = Zc*k/kx; t = np.tan(kx*d)
        Z = -1j*Zl/t if Z is None else Zl*(Z+1j*Zl*t)/(Zl+1j*Z*t)
    if Rs: Z = Z+Zsheet(Rs, m, f)
    r = (Z*ct-rho*c)/(Z*ct+rho*c)
    return 1-abs(r)**2
th = (np.arange(90)+0.5)*np.pi/180
def diffuse(f, *a, **k):
    w = np.sin(2*th); return sum(alpha(f, t, *a, **k)*wi for t, wi in zip(th, w))/w.sum()
def band(fc, fn, *a, **k):
    fl = fc*2**(np.linspace(-1, 1, 7)/6*0.86)
    return np.mean([fn(f, *a, **k) for f in fl])
norm = lambda f, *a, **k: alpha(f, 0.0, *a, **k)
print("control: Rs=0 facing vs none:", norm(500, [(0.1, 2e4)], 0, .3)-norm(500, [(0.1, 2e4)], None, .3),
      "; 2x50 vs 100:", norm(500, [(0.05, 2e4), (0.05, 2e4)], None, .3)-norm(500, [(0.1, 2e4)], None, .3))
print("literature table: 100 mm, 10 kPa.s/m2, normal, single freq, 250 g/m2")
for Rs in (None, 100, 200, 400, 800):
    print(f"{str(Rs):>5} " + " ".join(f"{norm(f,[(0.1,1e4)],Rs,.25):.2f}" for f in (125, 250, 1000, 4000, 8000)))
B = [50, 63, 80, 100, 125, 160, 200, 250, 315, 500, 1000, 2000, 4000, 8000]
def table(name, layers, backing=None, fn=diffuse, m=.3):
    print(name); bare = np.array([band(f, fn, layers, None, m, backing) for f in B])
    print(" bare " + " ".join(f"{x:5.2f}" for x in bare))
    for Rs in (50, 100, 200, 300, 400, 1000):
        d = np.array([band(f, fn, layers, Rs, m, backing) for f in B])-bare
        print(f"{Rs:>5} " + " ".join(f"{x:+5.2f}" for x in d) + f"   min {d.min():+.3f}")
table("calc table: 100 mm 20 kPa rigid, DIFFUSE, 1/3-oct deltas", [(0.1, 2e4)])
table("same, NORMAL incidence", [(0.1, 2e4)], fn=norm)
wallA = [(0.2, 9e3), (0.025, 117e3)]   # cap on room side
wallB = [(0.025, 117e3), (0.2, 9e3)]   # cap against plywood
table("project wall, cap room side, plywood 5.4 kg/m2 limp + air, DIFFUSE", wallA, 5.4)
table("project wall, cap at plywood, DIFFUSE", wallB, 5.4)
table("project wall, cap room side, NORMAL", wallA, 5.4, fn=norm)
print("threshold sweep: largest Rs with no 1/3-oct band losing more than x (step 25)")
def thresh(layers, backing, fn):
    bare = np.array([band(f, fn, layers, None, .3, backing) for f in B]); res = {}
    for Rs in range(25, 1001, 25):
        d = (np.array([band(f, fn, layers, Rs, .3, backing) for f in B])-bare).min()
        for x in (.02, .05, .10):
            if d >= -x: res[x] = Rs
    return res
for nm, L, bk in (("50mm 10k", [(0.05, 1e4)], None), ("100mm 10k", [(0.1, 1e4)], None), ("100mm 20k", [(0.1, 2e4)], None),
                  ("150mm 40k", [(0.15, 4e4)], None), ("wall cap-room", wallA, 5.4), ("wall cap-ply", wallB, 5.4)):
    print(f" {nm:14} diffuse {thresh(L,bk,diffuse)}  normal {thresh(L,bk,norm)}")
print("mass sensitivity, 100mm 20k diffuse, max |delta| across m=0.1..0.4 & clamped:")
for Rs in (100, 400):
    v = np.array([[band(f, diffuse, [(0.1, 2e4)], Rs, m) for f in B] for m in (.1, .2, .3, .4, None)])
    i = np.argmax(v.max(0)-v.min(0)); print(" Rs", Rs, "spread %.3f at %d Hz" % ((v.max(0)-v.min(0))[i], B[i]))

print("\n=== sub: lumped vented box, 21SW152-4, 300 L, 34 Hz, Sp=0.1156, Ql=10, 90 V ===")
Fs, Re, Qes, Qms, Vas, Sd, Bl, Mms, Le = 32, 3.3, .31, 7.0, .200, .168, 32.5, .460, 1.5e-3
def sub(f, V=90, Rport=0.0, Rcone=0.0, Vb=.3, Fb=34, Sp=.1156, Ql=10):
    w = 2*np.pi*f; Cms = Vas/(rho*c*c*Sd*Sd); Rms = 2*np.pi*Fs*Mms/Qms
    Ze = Re+1j*w*Le*0.5; Cab = Vb/(rho*c*c); Map = 1/((2*np.pi*Fb)**2*Cab); Ral = Ql*2*np.pi*Fb*Map
    Zd = (Bl**2/Ze+Rms+1j*w*Mms+1/(1j*w*Cms))/Sd**2+Rcone/Sd
    Zp = 1j*w*Map+Rport/Sp
    Zb = 1/(1j*w*Cab+1/Zp+1/Ral)
    Ud = V*Bl/(Ze*Sd)/(Zd+Zb); Pb = Ud*Zb; Up = Pb/Zp
    return 20*np.log10(rho*w*abs(Ud-Up)/(2*np.pi)/2e-5), abs(Up)/Sp*np.sqrt(2), Map*Sp
print("no cloth: port peak m/s at 30/34 Hz:", round(sub(30)[1], 1), round(sub(34)[1], 1),
      "; port reactance per area at 34 Hz:", round(2*np.pi*34*sub(34)[2], 0), "Pa.s/m; stroke at 30 Hz mm:", round(sub(30)[1]/(2*np.pi*30)*1e3))
print("cloth on port  Rs: Q  28 30 34 40 50 Hz dB | v30 | dp Pa")
for Rs in (2, 5, 10, 25, 50, 100):
    d = [sub(f, Rport=Rs)[0]-sub(f)[0] for f in (28, 30, 34, 40, 50)]; v = sub(30, Rport=Rs)[1]
    print(f"{Rs:>5} {2*np.pi*34*sub(34)[2]/Rs:6.1f} " + " ".join(f"{x:+.2f}" for x in d) + f" | {v:.1f} | {v*Rs:.0f}")
print("cloth at cone (area = Sd) 28/34/50/100 Hz")
for Rs in (25, 50, 100, 200, 400):
    print(f"{Rs:>5} " + " ".join(f"{sub(f,Rcone=Rs)[0]-sub(f)[0]:+.2f}" for f in (28, 34, 50, 100)))
print("dynamic pressure at 16.7 m/s:", round(.5*rho*16.7**2), "Pa")
