"""Figure (measured vs predicted; sigma vs density) and plywood-E check on the presented wall."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from common import *
from soundroom.config import *
from soundroom.wall import compute_wall
import compare_caps_presentation as cc
for E in(8e9,3.83e9):
    st=cc.stack(160,3,6); st=st.model_copy(update={"plywood":Plywood(thickness=.006,E=E)}); r=compute_wall(st,cc.S); f=r["f"]
    print(f"presented wall E={E/1e9}: refl 50-300 {cc.band(f,r['energy']['reflected'],50,300):.4f}; TL octaves",[None if x is None else round(x,1) for x in r["TL"]["octave"]["field"]])
print("sim/komatsu mean",(LAWS["sim"](KOMATSU[:,0])/KOMATSU[:,1]).mean().round(2),"| sim/catalogue median",np.median(LAWS["sim"](CATALOG[:,0])/CATALOG[:,1]).round(2))
print("f/sigma range 50-300 Hz: 40k",[round(x/LAWS['sim'](40),4) for x in(50,300)],"160k",[round(x/LAWS['sim'](160),5) for x in(50,300)],"(Komatsu data start ~0.003-0.004)")
fig,ax=plt.subplots(2,2,figsize=(12,9),dpi=130); fx=third_grid(TO,3); th=(np.arange(24)+.5)/24*np.pi/2; hi=TO<=1000; fh=third_grid(TO[hi],3)
for a,n in zip(ax.flat,["RWA45 45k 100mm","RW6 140k 100mm","Cladding roll 180mm (density n/s, 30 assumed)"]):
    rho,d,S,m=SRL[n]; L=[slab(rho,d)]
    a.semilogx(TO,m,"ko",label="measured, ISO 354 (SRL 2025)"); a.semilogx(TO,random_alpha(L,fx).reshape(21,-1).mean(1),"#1f4e79",label="simulator, infinite wall, random incidence")
    a.semilogx(TO[hi],thomasson(L,fh,S).reshape(hi.sum(),-1).mean(1),"#d9822b",label="simulator + finite test-patch correction")
    a.axvspan(45,95,color="#eee"); a.set(title=n,ylim=(-.1,1.7),xlabel="Hz (shaded: outside lab accreditation)",ylabel="absorption coefficient"); a.legend(fontsize=8)
a=ax[1,1]; x=np.geomspace(20,170,50)
for k,c,t in(("sim","#1f4e79","simulator (Bies-Hansen, 8 um)"),("komatsu","#2a9d5c","fit to Komatsu 2008 measurements"),("catalogue","#d9822b","fit to catalogue values")): a.loglog(x,LAWS[k](x)/1e3,color=c,label=t)
a.loglog(KOMATSU[:,0],KOMATSU[:,1]/1e3,"o",color="#2a9d5c"); a.loglog(CATALOG[:,0],CATALOG[:,1]/1e3,"x",color="#d9822b"); a.loglog(FLOORS[:,0],FLOORS[:,1]/1e3,"k^",label="datasheet minimum (AFr)")
a.set(title="Airflow resistivity vs density",xlabel="kg/m3",ylabel="kPa.s/m2"); a.legend(fontsize=8); fig.tight_layout(); fig.savefig(O:=OUT/"validation.png"); print(O)
