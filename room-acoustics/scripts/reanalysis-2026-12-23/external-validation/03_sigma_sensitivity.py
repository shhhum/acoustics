"""Replace the simulator's sigma(rho) by measured/catalogue values: band means and ranking of the walls."""
import csv, itertools
from common import *
from soundroom.config import *
from soundroom.wall import compute_wall, build_layers
import compare_caps_presentation as cc
r0,t0=cc.control(); assert .2685<r0<.2705
print("sigma table kPa.s/m2"); 
for rho in(30,40,45,60,100,140,150,160): print(rho,{k:round(float(v(rho))/1e3,1) for k,v in LAWS.items()})
KN=KOMATSU; print("sim/komatsu at sample densities:",(LAWS["sim"](KN[:,0])/KN[:,1]).round(2)); print("sim/catalogue:",dict(zip([tuple(x) for x in CATALOG.astype(int).tolist()],(LAWS["sim"](CATALOG[:,0])/CATALOG[:,1]).round(2).tolist())))
print("floors violated by sim:",[(a,b,round(float(LAWS['sim'](a)))) for a,b in FLOORS if LAWS['sim'](a)<b])
S=cc.S
def mk(layers,fab,ply,law): return WallStack(fabric=Fabric(thickness=fab/1e3),plywood=Plywood(thickness=ply/1e3),
    layers=[RockwoolLayer(density=r,thickness=d/1e3,sigma=float(law[r] if isinstance(law,dict) else LAWS[law](r))) for r,d in layers])
W={"presented 40x200|160x25 fab3 ply6":([(40,200),(160,25)],3,6),"presented 40x200|100x25 fab3 ply6":([(40,200),(100,25)],3,6),
   "winner 30x200|160x25 fab1 ply9":([(30,200),(160,25)],1,9),"wall A 40x200|160x25 fab1 ply9":([(40,200),(160,25)],1,9),
   "winner reversed 160x25|30x200":([(160,25),(30,200)],1,9)}
def summ(st):
    r=compute_wall(st,S); f=r["f"]; R=r["energy"]["reflected"]; o=dict(zip(r["TL"]["octave"]["f"],r["TL"]["octave"]["field"]))
    return [cc.band(f,R,a,b) for a,b in((20,50),(50,300),(300,1000),(1000,4000))]+[o[63.],o[125.],o[250.]]
rows=[]
LAWSX=["sim","komatsu","catalogue","uts",{30:9500*1.,40:10300.,100:39300.,160:54800.},{30:9054*.5,40:14060*.5,100:57000*.5,160:117000*.5},{30:9054*1.5,40:14060*1.5,100:57000*1.5,160:117000*1.5}]
NAM=["sim","komatsu","catalogue","uts","knauf-points","sim x0.5","sim x1.5"]
print("\nwall | sigma set | refl 20-50 50-300 300-1k 1-4k | TL63 125 250")
for w,(l,fa,pl) in W.items():
    for n,law in zip(NAM,LAWSX):
        s=summ(mk(l,fa,pl,law)); rows.append([w,n]+[round(x,3) for x in s]); print(w.ljust(36),n.ljust(12)," ".join(f"{x:.3f}" for x in s[:4])," ".join(f"{x:.1f}" for x in s[4:]))
csv.writer(open(OUT/"sigma_sensitivity.csv","w",newline="")).writerows([["wall","sigma_set","refl20_50","refl50_300","refl300_1k","refl1k_4k","TL63","TL125","TL250"]]+rows)
# model-form check: Komatsu's measured-data regression for Zc,k in place of JCA, same sigma
f=np.array(compute_wall(mk(*W["wall A 40x200|160x25 fab1 ply9"],"sim"),S)["f"]); th,wg=tmm.paris_angles(64,78)
def Rfield(layers): return (np.abs(tmm.reflection(tmm.surface_impedance(layers,f,th,"air"),th))**2)@wg
print("\nmodel form: refl 50-300 / 300-1k  (JCA | Komatsu regression | Miki | JCA limp frame), and TL125 rigid vs limp frame")
for w,(l,fa,pl) in W.items():
    base,_=build_layers(mk(l,fa,pl,"sim")); out=[]; tls=[]
    for kind in("jca","kom","miki","limp"):
        mid=[tmm.FluidLayer(d/1e3,{"jca":jca_fn(r),"kom":komatsu_model(LAWS["sim"](r)),"miki":(lambda q,s=LAWS["sim"](r):porous.miki(q,s)),"limp":jca_fn(r,None,True)}[kind]) for r,d in l]
        L=[base[0]]+mid+[base[-1]]; R=Rfield(L); out+= [cc.band(f,R,20,50),cc.band(f,R,50,300),cc.band(f,R,300,1000)]
        t=tmm.field_transmission_loss(L,f,256); tls.append([round(cc.band(f,t,a,b),1) for a,b in((44,88),(88,177),(177,354))])
    print(w.ljust(36)," | ".join(" ".join(f"{x:.3f}" for x in out[i:i+3]) for i in range(0,12,3)),"TL oct63/125/250",tls)
# ranking: all ordered 1-3 layer stacks, 225 mm wool, 25 mm steps, fabric Rs 300 or 900, ply 9
rho=(30,40,60,80,100,160); ff=np.geomspace(50,300,50); tt,ww=tmm.paris_angles(24,78)
def T(x): return tmm.layer_matrix(x,ff,tt)
cands={}
for n in(1,2,3):
    for ds in itertools.product(rho,repeat=n):
        if any(a==b for a,b in zip(ds,ds[1:])): continue
        for q in itertools.product(range(1,10),repeat=n):
            if sum(q)==9: cands[tuple(zip(ds,[25*x for x in q]))]=0
print("\nranking over",len(cands),"stacks, refl 50-300, ply 9")
rk=[]
for allowed in((30,40,60,80,100,160),(40,100,160)):
  for law in("sim","komatsu","catalogue","uts"):
    M={(r,d):T(slab(r,d/1e3,float(LAWS[law](r)))) for r in rho for d in range(25,226,25)}
    P=T(tmm.PlateLayer(5.4,mat.plate_bending_stiffness(8e9,.009,.3,.03))); zb=(Z0/np.cos(tt))[None]; F=T(tmm.ScreenLayer(300.,.3)); res=[]
    for c in cands:
        if any(r not in allowed for r,_ in c): continue
        z=zb
        for m in [P]+[M[x] for x in c[::-1]]+[F]: z=(m[...,0,0]*z+m[...,0,1])/(m[...,1,0]*z+m[...,1,1])
        res.append((float(((np.abs((z-zb)/(z+zb))**2)@ww).mean()),c))
    res.sort(key=lambda x:x[0]); d={c:(i+1,v) for i,(v,c) in enumerate(res)}
    show=[((30,200),(160,25)),((40,200),(160,25)),((40,200),(100,25)),((40,175),(160,50)),((30,225),),((40,225),)]
    print(allowed,law,"best",[(round(v,3),c) for v,c in res[:3]]); print("    ",{str(c):(d[c][0],round(d[c][1],3)) for c in show if c in d},"of",len(res))
    rk+= [[str(allowed),law,str(c),d[c][0],len(res),round(d[c][1],4)] for c in show if c in d]+[[str(allowed),law,"BEST "+str(res[0][1]),1,len(res),round(res[0][0],4)]]
csv.writer(open(OUT/"ranking.csv","w",newline="")).writerows([["densities","sigma_law","stack","rank","n","refl50_300_log_mean"]]+rk)
