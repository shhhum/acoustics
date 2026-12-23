"""Verifier checks on defects 1,3,5 and choice claims: fabric heat share by direct power, wider 40K-front search, sigma data, warnings."""
import sys, pathlib, json, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); from common import *
from soundroom import materials as mat
TH, WG = tmm.paris_angles(64)
def fabric_heat(w):
    f = np.geomspace(20, 10000, 400); L, _ = build_layers(w); Z = tmm.surface_impedance(L, f, TH, "air"); R = tmm.reflection(Z, TH)
    v2 = abs(1-R)**2; ws = 2*np.pi*f; s = L[0]; jm = 1j*ws*s.m_s; Zf = (s.Rs*jm/(s.Rs+jm)).real[:,None]
    return f, (v2*Zf*np.cos(TH)[None]/AIR.Z0)@WG          # power in screen / incident power
for Rs in (300, 900):
    f, h = fabric_heat(stack(160, Fabric(Rs=Rs))); r = compute_wall(stack(160, Fabric(Rs=Rs)), S); d = r["energy"]["dissipated"]
    print("Rs", Rs, {k: (round(band(f,h,*k),3), "total diss", round(band(f,d,*k),3)) for k in ((50,300),(300,1000),(1000,4000))})
print("same t=3 mm under each UI cloth preset:", {p["name"]: p["sigma"]*.003 for p in mat.load_presets()["fabric"]})
print("Bies-Hansen vs repo measured:", [(p["name"], p["density"], p["sigma_measured"], round(mat.sigma_bies_hansen(p["density"])), round(p["sigma_measured"]/mat.sigma_bies_hansen(p["density"]),2)) for p in mat.load_presets()["rockwool_measured"]])
# wider search, 225 mm wool, 40K front, 12.5 mm steps, caps 60-200; and rank stability
S2 = WallSolverSettings(f_min=20, f_max=10000, n_freq=120, n_theta=32)
def e(cap, c, Rs=900):
    r = compute_wall(stack(cap, Fabric(Rs=Rs), d1=225-c, d2=c), S2); f=r["f"]; E=r["energy"]["reflected"]; T=r["TL"]["field"]
    return round(band(f,E,50,300),4), round(band(f,E,20,50),3), cap, c, round(band(f,T,50,150),1)
for Rs in (300, 900):
    A = sorted({e(cap, c, Rs) for cap in (60,80,100,120,140,160,200) for c in (0,12.5,25,37.5,50,75,100)}); print("Rs",Rs,"top8 (R50-300,R20-50,cap,mm,TL50-150)",A[:8],"| 160x25",e(160,25,Rs),"| within .01:",sum(a[0]<=A[0][0]+.01 for a in A),"of",len(A))
    print("   best by R20-300:", sorted(((round(band(r["f"],r["energy"]["reflected"],20,300),4),cap,c) for cap in (100,160) for c in (0,25,50) for r in [compute_wall(stack(cap,Fabric(Rs=Rs),d1=225-c,d2=c),S2)]))[:6])
