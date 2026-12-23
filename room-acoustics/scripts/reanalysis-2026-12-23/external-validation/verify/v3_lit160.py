"""(a) SRL table check incl. 50-80 Hz; (b) 60 mm cladding roll, tested in the same report but left out by the auditor;
(c) walls with the literature resistivities 70.6k @100 and 88.4k @160 kg/m3 (Ballesteros Villarreal 2023 Table 2);
(d) measured absorption in the 100-630 Hz octaves split, to see where the 'rms 0.15-0.23' comes from."""
import re,sys; from pathlib import Path; import numpy as np
H=Path(__file__).resolve().parent; sys.path[:0]=[str(H),str(H.parent)]
from common import *; import v1_independent as V
pages=[];cur=None
for l in Path(sys.argv[1]).read_text().splitlines():
    if "Sample Area" in l: cur={}; pages.append(cur)
    m=re.match(r"^\s+(\d{2,4})\*?\s+([\d.]+)\s+([\d.]+)\s+(-?[\d.]+)",l)
    if cur is not None and m and int(m[1]) in TO.astype(int) and int(m[1]) not in cur: cur[int(m[1])]=float(m[4])
for n,v in SRL.items():
    e=[max(abs(p.get(int(t),9)-x) for t,x in zip(TO,v[3])) for p in pages if len(p)==21]; print(n.ljust(48),"max |table-PDF|",round(min(e),3),"of",len(e),"full pages")
roll=[p for p in pages if abs(p.get(250,0)-.76)<.001][0]; m=np.array([roll[int(t)] for t in TO])
b=TO[TO<=630]; f=third_grid(b,3); print("\n60 mm roll measured",dict(zip(b.astype(int).tolist(),m[:len(b)])))
for rho in(30,40):
    y=thomasson([slab(rho,.06)],f,10.8).reshape(len(b),-1).mean(1); k=b>=100; e=(y-m[:len(b)])[k]; print("assumed",rho,"finite",y.round(2),f"bias {e.mean():+.2f} rms {np.sqrt((e**2).mean()):.2f}")
print("\nwalls, sigma cap at 160 = 88.4k, at 100 = 70.6k; front from sim / Komatsu / catalogue")
for k in("sim","komatsu","catalogue"):
    v=V.LAW[k]
    for n,fr,cap,Rs,p in(("presented160",40,(160,88400.),900,.006),("presented100",40,(100,70600.),900,.006),("winner",30,(160,88400.),300,.009)):
        o=[]
        for lim in(0,1):
            R,t=V.wall(V.f,[(fr,200,float(v(fr))),(cap[0],25,cap[1])],Rs,p,lim); TL=-10*np.log10(t); o.append(f"{V.B(R,50,300):.3f} TL63 {V.B(TL,44.2,88.4):.1f} TL125 {V.B(TL,88.4,176.8):.1f}")
        print(k.ljust(10),n.ljust(13),"rigid",o[0],"| limp",o[1])
c=np.array([[v[0],v[1]] for v in SRL.values()])
