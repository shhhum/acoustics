"""Verifier: is the grid finding 'dominated / not dominated' true off the grid? Differential evolution on the uniform
reflection margin subject to TL >= reference, continuous thickness/density/Rs/mass/front gap. Finalists rechecked at 400/64."""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import *; from scipy.optimize import differential_evolution as DE
from multiprocessing import Pool; import csv
OUTV=OUT/"verify"
def dec(x,mode,ref,depth):
    rm,rc,tc,gf,gm,Rs,ms,ip=x; ply=(6,9,12,18)[min(3,int(ip))]
    if mode.startswith("40"): rm=40; rc=160 if rc>130 else 100
    if "panel" in mode: tc=(12.5,25,37.5,50,75)[min(4,int(tc/15.01))]
    mm=depth-3-ply-tc-gf-gm
    return [("g",gf),("w",rm,mm),("g",gm),("w",rc,tc)],ply,Rs,ms,mm
def run(a):
    ref,mode,mmax,rlo,depth,sc=a; L,p,r,m=REFS[ref]; v=fast(L,p,[(r,m)],sc)[0]
    def J(x):
        L,p,R,ms,mm=dec(x,mode,ref,depth)
        if mm<25: return 9
        q=fast(L,p,[(R,ms)],sc)[0]; return -min((v[:5]-q[:5]).min(),(q[5]-v[5])*.02+0 if q[5]<v[5] else 9)
    s=DE(J,[(rlo,100),(60,160),(0,75),(0,60),(0,40),(50,2000),(.1,mmax),(0,3.999)],maxiter=250,popsize=14,seed=1,tol=1e-9)
    L,p,R,ms,mm=dec(s.x,mode,ref,depth); st=make_stack(L,p,R,ms,sc); q=metrics(st); v4=metrics(make_stack(*REFS[ref],sc))
    return [ref,mode,mmax,rlo,depth,sc,round(-s.fun,4),round((v4[:5]-q[:5]).min(),4),round(q[5]-v4[5],2)," ".join(f"{y[1]:.0f}x{y[2]:.1f}" if y[0]=="w" else f"gap{y[1]:.1f}" for y in L)+f" ply{p} Rs{R:.0f} m{ms:.2f}",*q[:6].round(3)]
if __name__=="__main__":
    control(); J=[]
    for ref,dep in (("presented 160 cap",234),("presented 100 cap",234),("saved winner",235)):
        for mode,rlo in (("free",30),("free",20),("40",30)):
            for mm in (.3,.5,1.): J.append((ref,mode,mm,rlo,dep,1))
        for sc in (.5,2): J+= [(ref,"free",1.,30,dep,sc),(ref,"40",1.,30,dep,sc)]
    with Pool(11) as P: R=P.map(run,J,chunksize=1)
    H="ref mode mass_max rho_min depth sigma margin_150 margin_400 dTL design r30 r50 r100 r300 r1k TL".split()
    for r in R: print(*r)
    with open(OUTV/"v2_continuous.csv","w",newline="") as fh: csv.writer(fh).writerows([H]+R)
