# CONTROL: reproduce first-pass fine.py G for front-wall-centre source at Lz=2.9 (5x5 grid, z=1.6, src (0.35,2.9,0.35))
import numpy as np,sys; sys.path.insert(0,'/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/orig/roomphys')
from room import *
Ff=np.array([15,18,20,22,25,27,28,30,32,35,38,40,45,50,55,59,63,70.])
G5=grid(1.6,5,5)
for Lz in [2.9,2.84]:
    r=Room(Lz); h=r.H(Ff,[((0.35,2.9,0.35),1)],G5)
    g=10*np.log10(np.mean(np.abs(h)**2,axis=1)/p_half(Ff)**2)
    print(f"Lz={Lz} A front-centre: "+' '.join(f"{f:.0f}:{x:+.0f}" for f,x in zip(Ff,g)))
    print("   modes:",[ (round(r.ML[i,0],1),tuple(r.ML[i,1:].astype(int)), round(2*np.pi*r.ML[i,0]/(2*r.d[i]),1)) for i in np.argsort(r.ML[:,0])[:9]])
print("first-pass fine.py damped A: 15:+14 18:+10 20:+9 22:+9 25:+11 27:+14 28:+14 30:+10 32:+7 35:+3 38:+1 40:+0 45:+0 50:+2 55:+5 59:+5 63:+3 70:+1")
