"""Search-space edges, gap-label/grid check, and remaining documented claims that have no committed script."""
import numpy as np
from common import *
from soundroom.wall import build_layers
control(); F=Fast(); f=F.f; lo=lambda s,F=F: round(bm(f,F.refl(s),50,300),4); sb=lambda s: round(bm(f,F.refl(s),20,50),3)
print("front density scan, X x200|160x25 (refl 50-300, 20-50):",[(d,lo(((d,200),(160,25))),sb(((d,200),(160,25)))) for d in (10,15,20,25,30,35,40,50,60)])
print("cap density scan, 30x200|X x25:",[(d,lo(((30,200),(d,25))),sb(((30,200),(d,25)))) for d in (30,60,100,140,160,200,250)])
print("cap density scan, 40x200|X x25:",[(d,lo(((40,200),(d,25))),sb(((40,200),(d,25)))) for d in (40,60,100,128,140,160,200)])
print("total depth, 30 front + 160x25:",[(t+25,lo(((30,t),(160,25)))) for t in (100,150,200,250,300)])
print("fabric Rs on 30x200|160x25 / 40x200|160x25, ply 9:",[(Rs,lo(((30,200),(160,25)),Fast(fab=(Rs,.3))),lo(((40,200),(160,25)),Fast(fab=(Rs,.3)))) for Rs in (0.,50.,300.,600.,900.,1500.)])
print("\nwhich gap position gives the documented .284/.229/.179 ? (grid scan)")
for S in [S_UI,S_SW,WallSolverSettings(f_min=20,f_max=4000,n_freq=120,n_theta=32),WallSolverSettings(f_min=20,f_max=8000,n_freq=120,n_theta=32),WallSolverSettings(f_min=20,f_max=5000,n_freq=100,n_theta=24)]:
    print(f"  {S.f_min}-{S.f_max} n{S.n_freq}: ",[(p,[round(metrics(wall([(30,a)]+([(0,15),(160,c)] if p=='mid' else [(160,c),(0,15)])),S)['lo'],4) for a,c in ((150,25),(200,25),(300,75))]) for p in ("mid","at-ply")])
def show(lab,m,bands,doc): print(f"{lab:46s}",[round(bm(m['f'],m['R'],*b),3) for b in bands],"doc",doc)
print("\nglass / 40-front substitution (gap 15; both positions)")
for lab,d,s,doc in (("stone30",30,None,(.31,.09)),("glass32 s15k",32,15000,(.34,.16)),("stone40",40,None,(.34,.15)),("glass32 s26k",32,26000,(.42,.26))):
    for p,L in (("ply",[(d,200),(160,25),(0,15)]),("mid",[(d,200),(0,15),(160,25)])):
        w=wall(L); w.layers[0].sigma=s; show(f"{lab} gap {p}",metrics(w),[(50,150),(150,300)],doc)
m=metrics(wall([(40,100),(0,215),(160,25)])); 
for L in ([(40,100),(0,215),(160,75)],[(40,100),(0,215),(160,25)],[(40,100),(160,75),(0,215)],[(40,175),(0,215)]): m=metrics(wall(L)); print("huge gap",name(L),round(m['lo'],3),"20-50",round(bm(m['f'],m['R'],20,50),3),"TL",round(m['tl'],1),"(doc 40x100+g215: .241)")
print("\ndecisions 2026-08-30 table, alpha 63-125/125-250/250-1k/1k-4k, ply 12")
for L,doc in (([(40,50),(100,100)],(.45,.71,.89,.95)),([(100,100),(40,50)],(.43,.57,.73,.88)),([(60,150)],(.48,.73,.84,.93))):
    m=metrics(wall(L,1,12)); print(name(L),[round(1-bm(m['f'],m['R'],*b),3) for b in ((63,125),(125,250),(250,1000),(1000,4000))],"doc",doc,"sd",round(m['sd'],1))
print("\nnear-brick (rigid behind 250 mm air), g15 at ply/mid")
S=S_UI; ff=np.geomspace(20,10000,400); th,w_=tmm.paris_angles(64,78.)
for lab,L,ply,doc in (("B as-built g15 ply",[(30,200),(160,25),(0,15)],9,(.65,.49,.28,.09)),("B as-built g15 mid",[(30,200),(0,15),(160,25)],9,(.65,.49,.28,.09)),("C no ply",[(30,200),(160,25)],0,(.65,.49,.26,.10)),("D no ply, cavity +30x150",[(30,200),(160,25),(30,150)],0,(.57,.46,.26,.10))):
    ls,_=build_layers(wall(L,1,ply)); g=.25 if "D" not in lab else .10
    ls=ls+[tmm.FluidLayer(g,tmm.air_model())]; Z=tmm.surface_impedance(ls,ff,th,"rigid"); R=(np.abs(tmm.reflection(Z,th))**2)@w_
    print(f"  {lab:26s}",[round(bm(ff,R,*b),3) for b in ((20,30),(30,50),(50,150),(150,300))],"doc",doc)
print("\nround-trip loss through 200 mm of 30K, dB (normal):",[(x,round(float(-2*8.686*porous.jca(np.array([x]),mat.jca_from_density(30))[1].imag[0]*.2),1)) for x in (20.,30.,63.,250.,2000.)],"doc 8-9 @20-30, 14 @63, 42 @2k")
print("sigma BH/Strutt:",[(d,round(mat.sigma_bies_hansen(d)),round(mat.sigma_strutt(d))) for d in (30,40,100,160)])
