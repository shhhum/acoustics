# Sensitivity of the rear-corner canceller objective (mean seat-sd + seat-avg flatness sd, 25-60 Hz, z1.6+0.9) to gain/delay
import numpy as np,sys; sys.path.insert(0,'.')
from room import *
R=Room(2.84); FO=np.arange(25,60.01,0.5); S=np.concatenate([grid(1.6),grid(0.9)])
C=[((0.5,0.5,0.5),1),((0.5,5.3,0.5),1)]; RC=[((5.7,0.5,0.5),1),((5.7,5.3,0.5),1)]
Hf=R.H(FO,C,S); Hr=R.H(FO,RC,S)
def J(a,tau,pol=-1):
    h=Hf+(a*pol*np.exp(-2j*np.pi*FO*tau))[:,None]*Hr; Ld=20*np.log10(np.abs(h)); G=10*np.log10(np.mean(10**(Ld/10),1))
    return Ld.std(1).mean(),G.std()
print("front-only (a=0):",np.round(J(0,0),2))
for a in [0.5,0.6,0.75,0.9,1.0]:
    print(f"a={a:.2f}: "+' '.join(f"tau{t*1e3:.0f}ms:{sum(J(a,t)):.1f}" for t in [0.012,0.015,0.018,0.021,0.024]))
