"""Measured (SRL ISO 354, ASTM C423) vs simulator, rigid backing."""
import csv
from common import *
import compare_caps_presentation as cc
refl,tl=cc.control(); assert .2685<refl<.2705 and 22.45<tl<22.65,"control failed"
f=third_grid(); nb=len(TO)
bm=lambda y:y.reshape(nb,-1).mean(1)
hi=TO<=1000; fF=third_grid(TO[hi],3); th=(np.arange(24)+.5)/24*np.pi/2
# unit test: large patch -> 1/cos theta ; and infinite formula
t=zr_finite(np.array([200.]),np.array([.0,.6]),2500.,1.,2)[0].mean(1); print("Zr check 50x50 m, 200 Hz:",t.round(3),"expect",(1/np.cos([0,.6])).round(3))
zr={S:zr_finite(fF,th,S) for S in (10.8,11.4)}
rows=[];stats=[]
print(f"sigma fits: komatsu {KA:.2f}*rho^{KB:.3f} (sd {KS:.2f} ln) ; catalogue {CA:.2f}*rho^{CB:.3f} (sd {CS:.2f} ln)")
for name,(rho,d,S,meas) in SRL.items():
    meas=np.array(meas); res={}
    for law in ("sim","komatsu","catalogue"):
        L=[slab(rho,d,LAWS[law](rho))]
        res[law+"_inf"]=bm(random_alpha(L,f))
        fin=np.full(nb,np.nan); fin[hi]=thomasson(L,fF,S,zr=zr[S]).reshape(hi.sum(),-1).mean(1); res[law+"_fin"]=fin
    L=[slab(rho,d,None,True)]; fin=np.full(nb,np.nan); fin[hi]=thomasson(L,fF,S,zr=zr[S]).reshape(hi.sum(),-1).mean(1); res["simlimp_fin"]=fin
    print("\n",name,"sigma sim/kom/cat kPa:",[round(LAWS[l](rho)/1e3,1) for l in("sim","komatsu","catalogue")])
    oct_=[(63,(50,63,80)),(125,(100,125,160)),(250,(200,250,315)),(500,(400,500,630)),(1000,(800,1000,1250)),(2000,(1600,2000,2500)),(4000,(3150,4000,5000))]
    for c,bs in oct_:
        m=np.isin(TO,bs); r=[name,c,meas[m].mean()]+[res[k][m].mean() for k in("sim_inf","sim_fin","komatsu_fin","catalogue_fin","simlimp_fin")]
        if c==1000: r[4:]=[np.nan]*4
        rows.append(r); print(f"  {c:5d} meas {r[2]:.2f} | inf {r[3]:.2f} | finite {r[4]:.2f} kom {r[5]:.2f} cat {r[6]:.2f} limp {r[7]:.2f}")
    m=(TO>=100)&(TO<=630)
    stats.append([name]+[f(res[k][m]-meas[m]) for k in("sim_inf","sim_fin","komatsu_fin","catalogue_fin","simlimp_fin") for f in(np.mean,lambda e:np.sqrt(np.mean(e**2)))])
print("\nbias / rms 100-630 Hz third octaves: inf, finite, komatsu, catalogue, limp")
for s in stats: print(s[0].ljust(46),"  ".join(f"{s[i]:+.2f}/{s[i+1]:.2f}" for i in range(1,11,2)))
a=np.array([s[1:] for s in stats]); print("mean".ljust(46),"  ".join(f"{a[:,i].mean():+.2f}/{np.sqrt((a[:,i+1]**2).mean()):.2f}" for i in range(0,10,2)))
with open(OUT/"absorption_SRL.csv","w",newline="") as h:
    w=csv.writer(h); w.writerow("sample octave measured sim_infinite sim_finite komatsu_sigma_finite catalogue_sigma_finite sim_limp_finite".split()); w.writerows([[x if isinstance(x,(str,int)) else round(float(x),3) for x in r] for r in rows])
print("\nASTM C423 (area 6.7 m2 nominal assumed for the finite case)")
oc=np.array([125,250,500.]); fo=third_grid(np.concatenate([[c/2**(1/3),c,c*2**(1/3)] for c in oc]),3); z6=zr_finite(fo,th,6.7)
fa=third_grid(np.concatenate([[c/2**(1/3),c,c*2**(1/3)] for c in(125,250,500,1000,2000,4000)]),3); r2=[]
for n,(rho,d,ms) in C423.items():
    L=[slab(rho,d)]; i=random_alpha(L,fa).reshape(6,-1).mean(1); q=thomasson(L,fo,6.7,zr=z6).reshape(3,-1).mean(1)
    print(n.ljust(42),"meas",ms,"inf",i.round(2),"finite",q.round(2)); r2.append([n]+ms+list(i.round(3))+list(q.round(3)))
with open(OUT/"absorption_C423.csv","w",newline="") as h:
    w=csv.writer(h); w.writerow(["sample"]+[f"meas{c}" for c in(125,250,500,1000,2000,4000)]+[f"inf{c}" for c in(125,250,500,1000,2000,4000)]+["fin125","fin250","fin500"]); w.writerows(r2)
