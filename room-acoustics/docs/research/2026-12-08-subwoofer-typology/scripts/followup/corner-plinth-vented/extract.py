# Extract headline numbers from 00 Simulator run JSON (simulated values; drive = 90 Vrms per driver,
# verified from currentDraw*impedance / |HPF|). Excursion and port velocity are peak values per the simulator docs.
import json,sys,numpy as np
def hp(f,fc=24.):
    s=1j*f/fc; return abs(s**4/((s**2+0.7654*s+1)*(s**2+1.8478*s+1)))
for fn in sys.argv[1:]:
    d=json.load(open(fn)); print('RUN',d['runId'],'rev',d['revision'],fn)
    for r in d['results']:
        s=r['summary']; fr=r['result']['frequencyResponse']
        F=np.array([p['frequency'] for p in fr]); g=lambda k: np.array([p.get(k) if p.get(k) is not None else np.nan for p in fr],float)
        spl=g('spl'); x=g('excursion')*1e3; vp=g('portVelocity'); Z=g('impedance'); gd=g('groupDelay'); I=g('currentDraw')
        V=I*Z/np.array([hp(f) for f in F])
        at=lambda a,f: np.interp(f,F,a)
        band=(F>=20)&(F<=120)
        print(f"\n{r['enclosureName']}: f3 {s.get('f3',0):.1f} f10 {s.get('f10',0):.1f} portA {s.get('portArea')} portL {s.get('portLength')} firstPortRes {s.get('firstPortResonance')} Vdrive@60Hz {at(V,60):.1f}")
        print("   f   :"+"".join(f"{f:>7}" for f in [25,30,35,40,50,60,80]))
        print("   SPL :"+"".join(f"{at(spl,f):7.1f}" for f in [25,30,35,40,50,60,80]))
        print("   x mm:"+"".join(f"{at(x,f):7.1f}" for f in [25,30,35,40,50,60,80]))
        print(f"   GD ms 30/40/60: {at(gd,30):.1f}/{at(gd,40):.1f}/{at(gd,60):.1f}  Zmin(20-200) {np.nanmin(Z[(F>20)&(F<200)]):.2f} @ {F[(F>20)&(F<200)][np.nanargmin(Z[(F>20)&(F<200)])]:.0f} Hz")
        if np.isfinite(vp).any() and np.nanmax(vp)>0:
            i=np.nanargmax(vp); print(f"   port vmax {vp[i]:.1f} m/s @ {F[i]:.1f} Hz; x max 20-120 {np.nanmax(x[band]):.1f} mm @ {F[band][np.nanargmax(x[band])]:.1f}")
        else: print(f"   x max 20-120 {np.nanmax(x[band]):.1f} mm @ {F[band][np.nanargmax(x[band])]:.1f}")
        # voltage for Xmax 15mm peak, worst 25-80
        b2=(F>=25)&(F<=80); print(f"   Vrms for 15mm in 25-80Hz: {90*15/np.nanmax(x[b2]):.1f} V (worst at {F[b2][np.nanargmax(x[b2])]:.1f} Hz)")
