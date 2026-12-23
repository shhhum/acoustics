"""Invert the SRL 100 mm tests for the sigma that best matches 100-630 Hz (finite patch, rigid frame)."""
from common import *
b=TO[(TO>=100)&(TO<=630)]; f=third_grid(b,3); th=(np.arange(24)+.5)/24*np.pi/2; zr=zr_finite(f,th,10.8)
gs=np.geomspace(4e3,3e5,60)
for n,(rho,d,S,ms) in SRL.items():
    if S!=10.8: continue
    m=np.array(ms)[(TO>=100)&(TO<=630)]
    e=[np.sqrt(np.mean((thomasson([slab(rho,d,s)],f,S,zr=zr).reshape(len(b),-1).mean(1)-m)**2)) for s in gs]
    e=np.array(e); i=e.argmin(); ok=gs[e<e.min()+.02]
    print(n.ljust(18),f"best {gs[i]/1e3:.0f}k (rms {e.min():.2f}; within +.02 rms: {ok.min()/1e3:.0f}-{ok.max()/1e3:.0f}k) | sim {LAWS['sim'](rho)/1e3:.0f}k komatsu {LAWS['komatsu'](rho)/1e3:.0f}k catalogue {LAWS['catalogue'](rho)/1e3:.0f}k")
