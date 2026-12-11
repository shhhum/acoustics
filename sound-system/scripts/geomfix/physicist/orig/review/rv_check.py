# Adversarial review checks (2026-12-08). Reuses roomphys/room.py + box.py unedited (imported).
import numpy as np,sys,io,contextlib
sys.path.insert(0,'/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/orig/roomphys')
from room import Room,grid,p_half
import box as B
R=Room(2.84); FQ=np.array([25,28,30,35,40,45,50,60.])
# 1) G for corner pair: roomphys geometry vs cabinet geometry, same room.py
SE=np.concatenate([grid(1.6),grid(0.9)])
xs2=np.linspace(1.8,5.2,5); ys2=np.linspace(1.0,4.8,5)
CS=np.array([(x,y,z) for x in xs2 for y in ys2 for z in (0.3,0.9,1.2)])
def G(srcs,rc):
    h=R.H(FQ,srcs,rc); L=20*np.log10(np.abs(h))-20*np.log10(p_half(FQ))[:,None]
    return 10*np.log10(np.mean(10**(L/10),1)), np.percentile(L,10,axis=1)
for lab,src,rc in [('rp src(.5,.5,.5) rp seats 1.6/0.9',(0.5,0.5,0.5),SE),('rp src, cab seats .3/.9/1.2',(0.5,0.5,0.5),CS),
                   ('cab src(.78,.42,.25) cab seats',(0.78,0.42,0.25),CS),('cab src, rp seats',(0.78,0.42,0.25),SE)]:
    x,y,z=src; g,p=G([((x,y,z),.5),((x,5.8-y,z),.5)],rc)
    print(f"{lab:38s} G "+' '.join(f"{f:.0f}:{v:+.1f}" for f,v in zip(FQ,g))+" | p10 40Hz %+.1f"%p[4])
# 2) below-band excursion, Fb34 350 L, 90 V, HPF 24 vs 27 (lumped, rms->pk)
F=np.arange(15,40,0.5)
for fc in (24,27):
    _,x,_=B.box(F,90.,'vented',Fb=34); xp=x*np.abs(B.hpf(F,fc))*1.414e3
    print(f"Fb34 90V HPF{fc}: max x_pk below 34 Hz {xp[F<34].max():.1f} mm at {F[F<34][xp[F<34].argmax()]:.1f} Hz; HPF loss at 28/30 Hz {20*np.log10(abs(B.hpf(28,fc))):.1f}/{20*np.log10(abs(B.hpf(30,fc))):.1f} dB")
# 3) port: required effective length vs physical for the cabinet report's slots
c=343.
for nm,V,A,L,fb in [('1x300/34',0.300,0.1069,0.651,34),('2x600/34',0.600,0.2093,0.525,34),('1x350/29 brief',0.350,0.078,0.561,29)]:
    Le=A/(V*(2*np.pi*fb/c)**2); print(f"port {nm}: Leff needed {Le:.3f} m, physical {L:.3f}, implied end corr {Le-L:.3f} m = {(Le-L)/np.sqrt(A/np.pi):.2f} x a_eq")
# 4) volume audit (ext dims -> gross, minus port air+walls, drivers 17 L, bracing 2.5 %)
for nm,W,D,H,n,A,Lp in [('1x 1.2m',0.640,0.656,1.175,1,0.1069,0.651),('2x 1.2m',0.870,0.884,1.175,2,0.2093,0.525),('2x 1.0m',0.955,0.971,0.975,2,0.2093,0.525)]:
    wi=W-0.036; di=D-0.054; hi=H-0.054; g=wi*di*hi; port=A*Lp+0.018*wi*Lp; net=g-port-0.017*n-0.025*g
    print(f"{nm}: int {wi*1e3:.0f}x{di*1e3:.0f}x{hi*1e3:.0f} gross {g*1e3:.0f} L, port air {A*Lp*1e3:.0f} L, net {net*1e3:.0f} L, plugged-sealed {(net+A*Lp)*1e3:.0f} L; slot h {A/wi*1e3:.0f} mm; vertical room above slot {(hi-A/wi-0.018)*1e3:.0f} mm vs 553+250 stagger = 803")
# 5) push-push radial gap mass (simple rho/(8 pi h), no exit terms)
for h in (0.05,0.10,0.15):
    m=1.2/(8*np.pi*h)*0.168**2; print(f"gap {h*1e3:.0f} mm: radial mass {m*1e3:.0f} g -> {20*np.log10(0.46/(0.46+m)):+.2f} dB mass-controlled")
