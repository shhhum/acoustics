# Cabinet sizing (computed from simulator port area/length + stated ESTIMATES).
# 18 mm birch ply; top doubled to 36 mm (top-speaker load), baffle doubled to 36 mm, other panels 18 mm.
# Bottom full-width slot port with one 18 mm divider; if the slot is longer than the internal depth it
# turns up the back wall (L-slot); centre-line length = simulator portLength.
# Estimates: driver displacement 17 L per 21SW152 (frame+motor behind baffle), bracing 2.5 % of gross,
# ply density 680 kg/m3, driver mass 16 kg each, hardware/feet/handles/grille 6 kg.
import numpy as np
t=0.018; ttop=0.036; tbaf=0.036; feet=0.025
rho_ply=680
def design(name,n,Vnet,A,Lp,H,W=None):
    Hc=H-feet                        # carcass height
    hi=Hc-ttop-t                     # internal height
    Vdrv=0.017*n
    # iterate: choose square-ish footprint; width >= driver frame + 2*15 mm margin (553+30) -> 0.62 ext for 1x
    best=None
    for We in np.arange(0.62,1.30,0.005):
        if W and abs(We-W)>0.003: continue
        wi=We-2*t
        hs=A/wi                      # slot height
        Vport=A*Lp + t*wi*Lp + 0.004 # air + divider + corner fill
        Vgross_need=(Vnet+Vport+Vdrv)/(1-0.025)
        di=Vgross_need/(wi*hi)       # internal depth needed (front baffle 36, back 18)
        De=di+tbaf+t
        ok_drv = di>=0.33 and (hs+t+0.553+0.03)<=hi
        if n==2: ok_drv = ok_drv and wi>=0.56
        if ok_drv and De<=We+0.02:   # first width giving roughly square footprint
            best=(We,De,wi,di,hs,Vport,Vgross_need); break
    We,De,wi,di,hs,Vport,Vg=best
    # panel list (external faces, mm)
    P=[('top (2x18 laminated)',We,De,2),('bottom',We,De-0,1),('side',De,Hc-ttop-t,2),('back',wi,Hc-ttop-t,1),
       ('front baffle (2x18)',wi,Hc-ttop-t,2),('slot divider',wi,Lp,1)]
    if Lp>di: P[-1]=('slot divider (horizontal + vertical leg)',wi,Lp,1)
    area=sum(a*b*k for _,a,b,k in P); brace=0.025*Vg/t*0.35  # brace panels approx (35 % solid)
    mass=(area*t+brace*t)*rho_ply+16*n+6
    L_leg = max(0,Lp-di)
    print(f"\n{name} H={H:.2f} m (carcass {Hc:.3f}+feet {feet}): EXT W{We*1000:.0f} x D{De*1000:.0f} x H{Hc*1000:.0f} mm; int {wi*1000:.0f}x{di*1000:.0f}x{hi*1000:.0f}")
    print(f"   gross int {Vg*1000:.0f} L = net {Vnet*1000:.0f} + port {Vport*1000:.0f} (air {A*Lp*1000:.0f}) + drivers {Vdrv*1000:.0f} + bracing {0.025*Vg*1000:.0f}")
    print(f"   slot {wi*1000:.0f} x {hs*1000:.0f} mm (A {A:.4f} m2), centre-line {Lp*1000:.0f} mm{' -> L-slot, vertical leg %.0f mm'%(L_leg*1000) if L_leg>0 else ''}")
    print(f"   footprint {We*De:.2f} m2, ext vol {We*De*Hc*1000:.0f} L, ply area {area:.2f} m2 + bracing ~{brace:.2f} m2, mass est {mass:.0f} kg")
    for p in P: print(f"     {p[0]:40s} {p[1]*1000:5.0f} x {p[2]*1000:5.0f} mm  x{p[3]}")
    return We,De,hs
for H in (1.0,1.2):
    design('1x V300 Fb34',1,0.300,0.1068,0.650,H)
    design('1x V350 Fb34',1,0.350,0.1146,0.567,H)
    design('2x V600 Fb34',2,0.600,0.2096,0.526,H)
    design('2x V700 Fb32',2,0.700,0.2176,0.523,H)
