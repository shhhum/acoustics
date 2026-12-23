"""Saved winner -> presented wall, one change at a time (forward and reverse order), band by band."""
import csv
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from common import *
control()
BD=[(20,30),(30,50),(50,100),(100,150),(150,300),(300,1000),(1000,4000),(4000,10000),(50,300),(20,50)]
cfg=[("winner as swept (g15 at mid)",[(30,200),(0,15),(160,25)],1,9,None),("saved: 30 | f1 | p9",[(30,200),(160,25)],1,9,None),("front 40",[(40,200),(160,25)],1,9,None),
 ("front 40, fabric 3",[(40,200),(160,25)],3,9,None),("PRESENTED: 40 | f3 | p6",[(40,200),(160,25)],3,6,None),("presented, 100 cap",[(40,200),(100,25)],3,6,None),
 ("saved + ply 6 only",[(30,200),(160,25)],1,6,None),("saved + fabric 3 only",[(30,200),(160,25)],3,9,None),("presented but Rs 300",[(40,200),(160,25)],3,6,300.),("30 front, f3, p6",[(30,200),(160,25)],3,6,None)]
M={}; rows=[]
for lab,L,fb,pl,Rs in cfg:
    m=M[lab]=metrics(wall(L,fb,pl,Rs)); rf=[bm(m["f"],m["R"],*b) for b in BD]; tl=[bm(m["f"],m["TLf"],*b) for b in BD]
    rows.append([lab]+[f"{x:.4f}" for x in rf]+[f"{x:.2f}" for x in tl]+[f"{m['TLo'][k]:.2f}" for k in (63.,125.,250.,500.,1000.)]+[f"{m['sd']:.1f}"])
h=["config"]+[f"refl_{a}-{b}" for a,b in BD]+[f"TL_{a}-{b}" for a,b in BD]+["TLoct63","TLoct125","TLoct250","TLoct500","TLoct1000","sigma_d_over_rho_c"]
with open(OUT/"saved_vs_presented.csv","w",newline="") as fh: c=csv.writer(fh); c.writerow(h); c.writerows(rows)
print("reflected".ljust(30)," ".join(f"{a}-{b}".rjust(10) for a,b in BD))
for r in rows: print(r[0].ljust(30)," ".join(x[:5].rjust(10) for x in r[1:11]))
print("TL dB".ljust(30)," ".join(f"{a}-{b}".rjust(10) for a,b in BD)," | oct 63/125/250/500/1k | sd")
for r in rows: print(r[0].ljust(30)," ".join(x.rjust(10) for x in r[11:21])," | ","/".join(r[21:26]),"|",r[26])
s,p=M["saved: 30 | f1 | p9"],M["PRESENTED: 40 | f3 | p6"]; f=s["f"]
print("max pointwise reflected difference presented-saved: %+.3f at %.0f Hz, %+.3f at %.0f Hz"%(max((p["R"]-s["R"])), f[np.argmax(p["R"]-s["R"])], min(p["R"]-s["R"]), f[np.argmin(p["R"]-s["R"])]))
print("presented warnings:",p["warn"])
# sigma +-50 % envelope (common factor) for each wall
def env(L,fb,pl):
    o=[]
    for k in (.5,.75,1,1.25,1.5):
        w=wall(L,fb,pl)
        for l in w.layers: l.sigma=mat.sigma_bies_hansen(l.density)*k
        o.append(metrics(w)["R"])
    return np.min(o,0),np.max(o,0)
fig,ax=plt.subplots(1,2,figsize=(13,5),dpi=130)
for m,L,fb,pl,c,l in ((s,[(30,200),(160,25)],1,9,"#2a78d6","saved: fabric 1 | 30K×200 | 160K×25 | ply 9"),(p,[(40,200),(160,25)],3,6,"#c2571a","presented: fabric 3 | 40K×200 | 160K×25 | ply 6")):
    lo,hi=env(L,fb,pl); ax[0].fill_between(f,lo,hi,color=c,alpha=.15,lw=0); ax[0].semilogx(f,m["R"],c,lw=2,label=l); ax[1].semilogx(f,m["TLf"],c,lw=2,label=l)
ax[0].set(ylim=(0,1),ylabel="reflected energy fraction",title="Reflected (band: rockwool σ ×0.5–1.5)",xlabel="Hz"); ax[1].set(ylabel="field TL, dB",title="Transmission loss",xlabel="Hz")
for a in ax: a.set_xlim(20,10000); a.grid(alpha=.25); a.legend(frameon=False,fontsize=8)
fig.tight_layout(); fig.savefig(OUT/"saved_vs_presented.png")
