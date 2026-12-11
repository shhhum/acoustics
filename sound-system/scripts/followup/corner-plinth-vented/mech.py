# COMPUTED estimates (lumped physics, not simulator): port inserts, push-push wall-gap loading,
# reaction forces (cone + port air), feet/isolator resonances. Inputs from 00 Simulator run3_final.json.
import json,numpy as np
rho,c=1.2,343.0
d=json.load(open('run3_final.json')); R={r['enclosureName']:r for r in d['results']}
# 1) Inserts: hold slot width & centre-line, reduce height. Sim convention Leff=L+1.45*sqrt(A/pi).
def solveA(A,L,f0,f1):
    tgt=A/(L+1.45*np.sqrt(A/np.pi))*(f1/f0)**2
    lo,hi=0.01,A
    for _ in range(60):
        m=(lo+hi)/2
        if m/(L+1.45*np.sqrt(m/np.pi))>tgt: hi=m
        else: lo=m
    return m
for nm,A,L,w in [('1x 300L',0.1069,0.651,0.604),('2x 600L',0.2093,0.525,0.834)]:
    A2=solveA(A,L,34,29); print(f"[insert] {nm}: full-length liner -> A' {A2:.4f} m2, slot h {A/w*1000:.0f}->{A2/w*1000:.0f} mm, liner {1000*(A-A2)/w:.0f} mm thick x {w*1000:.0f} x {L*1000:.0f}")
# partial liner (L-slot, only horizontal leg Lh lined): inertance sum
A,L,w,Lh=0.1069,0.651,0.604,0.44; e=1.45*np.sqrt(A/np.pi)
need=(L+e)/A*(34/29)**2
A2=Lh/(need-(L-Lh+e)/A); print(f"[insert] 1x L-slot, liner on {Lh*1000:.0f} mm horizontal leg only: A' {A2:.4f} -> liner {(A-A2)/w*1000:.0f} mm; peak speed in liner ~{16.9*0.09/A2:.0f} m/s @90V (scaled from sim 300L/29 Hz: 16.8 m/s at 0.090 m2)")
# 2) push-push wall gap: radial-slot acoustic mass vs free radiation mass
a=np.sqrt(0.168/np.pi); Sd=0.168; mrad_free=8/3*rho*a**3
for g in (0.05,0.10,0.15,0.20):
    b=0.42; Lexit=1.7
    Ma=rho/(8*np.pi*g)+rho/(2*np.pi*g)*np.log(b/a)+rho*(0.6*g)/(g*Lexit)
    m=Ma*Sd**2; dm=m-mrad_free
    fq=c/(4*(b+0.6*g+0.1))
    print(f"[gap] g={g*1000:.0f} mm: gap mass {m*1000:.0f} g vs free-side radiation mass {mrad_free*1000:.0f} g -> delta {dm*1000:+.0f} g ({dm/0.46*100:+.1f}% of Mms, {20*np.log10(0.46/(0.46+max(dm,0))):+.2f} dB above fs); channel 1/4-wave ~{fq:.0f} Hz; rim speed @45Hz x7.8mm {Sd*2*np.pi*45*0.0078/(2*np.pi*a*g):.1f} m/s")
# pressure on the wall facing a cone in the gap (g=0.15), 45 Hz
for x in (0.0078,0.0039):
    U=Sd*2*np.pi*45*x; Ma=rho/(8*np.pi*0.15)+rho/(2*np.pi*0.15)*np.log(0.42/a); p=2*np.pi*45*Ma*U
    print(f"[gap] wall pressure at 45 Hz, x={x*1000:.1f} mm: {p:.0f} Pa pk = {20*np.log10(p/np.sqrt(2)/2e-5):.0f} dB")
# 3) reaction forces on the cabinet
def force(name,V):
    r=R[name]['result']['frequencyResponse'];F=np.array([p['frequency'] for p in r])
    x=np.array([p['excursion'] for p in r]); vp=np.array([p.get('portVelocity') or 0 for p in r])
    n=R[name]['result']['config']['driverCount']; A=R[name]['summary'].get('portArea') or 0; Lp=R[name]['summary'].get('portLength') or 0
    mport=rho*A*(Lp+1.45*np.sqrt(A/np.pi)) if A else 0
    w=2*np.pi*F; s=V/90
    Fc=n*0.46*w**2*x*s; Fp=mport*w*vp*s
    for f in (27,33,40,45,50,60):
        i=np.argmin(abs(F-f)); print(f"[force] {name[:28]:28s} {V:3.0f}V {F[i]:5.1f}Hz: cone {Fc[i]:4.0f} N, port-air {Fp[i]:4.0f} N")
    bp=np.array([p.get('boxPressureMag') or 0 for p in r])*s; print(f"   box pressure max {bp.max():.0f} Pa pk @ {F[bp.argmax()]:.1f} Hz")
force('FINAL 1x V300 Fb34 slot 604x177 HPF27',90); force('FINAL 1x V300 Fb34 slot 604x177 HPF27',64)
force('FINAL 2x V600 Fb34 slot 834x251 HPF27',90); force('FINAL 2x V600 Fb34 slot 834x251 HPF27',32)
# 4) feet & isolators
for M in (118,148,165,195):
    for nm,k in [('4x NBR pad 50mm dia x5mm (E~4MPa)',4*4e6*np.pi*0.025**2/0.005),('4x steel cone on steel disc (k~1e8 each)',4e8)]:
        print(f"[feet] mass {M} kg on {nm}: bounce f ~ {np.sqrt(k/M)/2/np.pi:.0f} Hz; slip margin mu0.6 {0.6*M*9.81:.0f} N, mu0.35 {0.35*M*9.81:.0f} N")
for fn in (8,10,12,15):
    print(f"[top iso] f_n {fn} Hz: static deflection {9.81/(2*np.pi*fn)**2*1000:.1f} mm, transmissibility at 30/40 Hz {1/abs(1-(30/fn)**2):.2f}/{1/abs(1-(40/fn)**2):.2f}")
