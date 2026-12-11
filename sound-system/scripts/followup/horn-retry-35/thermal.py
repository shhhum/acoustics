"""Coil heat comparison (computed from simulated |Z| and SPL; I = 90 V/|Z|, heat = I^2 * Re_dc 3.3 ohm).
Also: acoustic power (half-space, 1 m) and heat needed to reach the REF's 90 V SPL at each frequency."""
import json, numpy as np, math
d=json.load(open('run7_final_noHPF.json'))
R={r['enclosureName']:r for r in d['results']}; R['REF ve']=[v for k,v in R.items() if k.startswith('REF')][0]; R['TH-35 ']=R['TH-35 21SW152 3.0m 458L f10 r88']
def curves(r):
    fr=r['result']['frequencyResponse']; f=np.array([p['frequency'] for p in fr])
    return f,np.array([p['spl'] for p in fr]),np.array([p['impedance'] for p in fr]),np.array([p['excursion'] for p in fr])*1e3,np.array([p.get('currentDraw') or np.nan for p in fr])
I=lambda f,a,q: float(np.interp(math.log(q),np.log(f),a))
fr,sr,zr,xr,cr=curves(R['REF ve']); ft,st,zt,xt,ct=curves(R['TH-35 '])
print(" f | REF SPL  |Z|  heat@90V | TH SPL |Z| heat@90V | TH heat at REF's SPL | TH V at REF SPL, x")
for q in (30,35,40,45,50,60,80):
    s1,z1=I(fr,sr,q),I(fr,zr,q); s2,z2,x2=I(ft,st,q),I(ft,zt,q),I(ft,xt,q)
    h1=(90/z1)**2*3.3; h2=(90/z2)**2*3.3; g=10**((s1-s2)/20)
    print(f"{q:3d} | {s1:6.1f} {z1:5.1f} {h1:6.0f} W | {s2:6.1f} {z2:5.1f} {h2:6.0f} W | {h2*g*g:6.0f} W | {90*g:5.1f} V, {x2*g:4.1f} mm")
