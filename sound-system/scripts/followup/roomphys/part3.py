# Part 3: vertical (0,0,1) mode at 60.4 Hz (Lz 2.84) vs (0,2,0) 59.1 Hz; lying listeners; sub driver height
import numpy as np,sys; sys.path.insert(0,'.')
from room import *
R=Room(2.84); R9=Room(2.9)
print("modes:",[(round(R.ML[i,0],2),tuple(R.ML[i,1:].astype(int)),round(np.pi*R.ML[i,0]/R.d[i],1)) for i in np.argsort(R.ML[:,0])[4:7]])
print("coupling cos(pi z/Lz):",{z:round(np.cos(np.pi*z/2.84),2) for z in [0.2,0.3,0.5,0.88,0.9,1.4,1.6]})
xf,zs=0.5,0.5
def corners(zlist): return [((xf,y,z),1) for y in (0.5,5.3) for z in zlist]
L={'a corners z.5':corners([.5]),'a corners z.9 (driver high in 1.2m box)':corners([.9]),'b 2/corner z.30+.88':corners([.30,.88]),
   'b2 2/corner z.5+1.4':corners([.5,1.4]),'c quarter-pts z.5':[((xf,1.45,.5),1),((xf,4.35,.5),1)],
   'G4 canceller (rear corners z.5)':corners([.5])+[((5.7,y,.5),(lambda F:-0.75*np.exp(-2j*np.pi*F*0.018))) for y in (0.5,5.3)]}
F=np.arange(50,70.01,0.25)
def norm(srcs):
    t=sum(abs(g(np.array([40.]))[0]) if callable(g) else abs(g) for _,g in srcs)
    return [(p,(lambda F,g=g,t=t: g(F)/t) if callable(g) else g/t) for p,g in srcs]
def run(Rm,srcs,z,kill001=False):
    if kill001:
        i=np.where((Rm.ML[:,1]==0)&(Rm.ML[:,2]==0)&(Rm.ML[:,3]==1))[0][0]; save=Rm.d[i]; Rm.d[i]=1e6
    h=Rm.H(F,norm(srcs),grid(z))
    if kill001: Rm.d[i]=save
    Ld=20*np.log10(np.abs(h)/p_half(F)[:,None]); return 10*np.log10(np.mean(10**(Ld/10),1)),Ld.max(1)-Ld.min(1),Ld.std(1)
pk=lambda f0: np.argmin(abs(F-f0))
for name,srcs in L.items():
    print(f"\n## {name}")
    for z in (1.6,0.9,0.2):
        G,rg,sd=run(R,srcs,z); Gk,_,sdk=run(R,srcs,z,True)
        sel=(F>=55)&(F<=66)
        print(f"  ear {z}: G@55/59/60.4/63/66 "+' '.join(f"{G[pk(f)]:+5.1f}" for f in (55,59,60.4,63,66))+
              f" | peak 55-66 {G[sel].max():+.1f} @ {F[sel][np.argmax(G[sel])]:.1f} | sd@60.4 {sd[pk(60.4)]:.1f} | w/o (0,0,1): G@60.4 {Gk[pk(60.4)]:+.1f}, peak {Gk[sel].max():+.1f}")
# old height reference
G9,_,_=run(R9,L['a corners z.5'],0.2); print("\nLz 2.90 corners z.5 lying: G@59/60.4/63", [round(G9[pk(f)],1) for f in (59,60.4,63)], "peak55-66",round(G9[(F>=55)&(F<=66)].max(),1))
