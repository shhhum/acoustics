"""Independent check of the sigma-sensitivity table and ranking: own JCA, own wave recursion (reflection-coefficient
form, no transfer matrices), Gauss-Legendre angles; does not import soundroom. Ranking also with a limp frame."""
import numpy as np, itertools
c0,r0,eta,g,P0,Pr=343.,1.204,1.84e-5,1.4,101325.,.71
import sys; sys.path.insert(0,"."); 
from soundroom.constants import AIR   # constants only
c0,r0,eta,g,P0=AIR.c0,AIR.rho0,AIR.eta,AIR.gamma,AIR.P0; Pr=AIR.eta*AIR.cp/AIR.kappa; Z0=r0*c0
x,w=np.polynomial.legendre.leggauss(48); T=np.deg2rad(78)
s2=(x+1)/2*np.sin(T)**2; w=w/2; cs=np.sqrt(1-s2)       # d(sin^2) = sin2theta dtheta
def eq(f,rho,sig,limp):
    om=2*np.pi*f; phi=1-rho/2600; a=1.05 if rho>=90 else 1.; L=np.sqrt(8*a*eta/(sig*phi)); Lt=2*L
    rh=a*r0/phi+sig/(1j*om)*np.sqrt(1+1j*om*4*a*a*eta*r0/(sig*L*phi)**2)
    al=1+8*eta/(1j*om*Pr*r0*Lt**2)*np.sqrt(1+1j*om*Pr*r0*Lt**2/(16*eta))
    K=g*P0/phi/(g-(g-1)/al)
    if limp: M=rho+phi*r0; rh=(M*rh-r0**2)/(M+rh-2*r0)
    return rh,K
def wall(f,layers,Rs,ply,limp=False,mf=.3,E=8e9):
    """layers [(rho,mm,sigma)] room side first. returns R2(f), tau(f) field averages"""
    om=(2*np.pi*f)[:,None]; kx2=(om/c0)**2*s2; za=Z0/cs
    m=600*ply; D=E*ply**3*(1+.03j)/(12*.91)
    Z=za+1j*(om*m-D*kx2**2/om); t=za/Z           # t: p_back/p_front accumulated
    for rho,d,sig in layers[::-1]:
        rh,K=eq(f,rho,sig,limp); rh=rh[:,None];K=K[:,None]
        q=np.sqrt(kx2-om**2*rh/K); q=np.where(q.real<0,-q,q); z=1j*om*rh/q; h=q*d/1e3
        r=(Z-z)/(Z+z); e=np.exp(-2*h); Zn=z*(1+r*e)/(1-r*e); t=t*np.exp(-h)*(1+r)/(1+r*e); Z=Zn
    zs=1/(1/Rs+1/(1j*om*mf)); t=t*Z/(Z+zs); Z=Z+zs
    R=(Z-za)/(Z+za); tt=t*(1+R)
    return (abs(R)**2)@w,(abs(tt)**2)@w
KN=np.array([[29.7,10100],[32.1,13500],[38.4,15100],[40.2,15600],[42.8,21600],[46.2,25100],[78.4,46000],[88.4,63400],[97.0,69400]])
CA=np.array([[32,9500],[40,10300],[50,13800],[60,14300],[30,7000],[23,8000],[35,10000],[40,10000],[40,10000],[40,10800],[50,14400],[46,16000],[50,16000],[70,20700],[55,22000],[60,28000],[80,42000],[100,43000],[100,50000],[120,49100],[150,54800]])
def fit(d): b,a=np.polyfit(*np.log(d.T),1); return lambda r:np.exp(a)*r**b
bh=lambda r:3.18e-9*r**1.53/(8e-6)**2
LAW={"sim":bh,"komatsu":fit(KN),"catalogue":fit(CA),"catalogue_no_forum":fit(CA[:-2]),"uts":lambda r:.164*r**2.748,"x0.5":lambda r:.5*bh(r),"x1.5":lambda r:1.5*bh(r)}
# front catalogue / back Komatsu and vice versa: the two layers need not err together
LAW["front cat,back kom"]=lambda r:LAW["catalogue"](r) if r<60 else LAW["komatsu"](r); LAW["front kom,back cat"]=lambda r:LAW["komatsu"](r) if r<60 else LAW["catalogue"](r)
f=np.geomspace(20,10000,400)
B=lambda y,a,b:y[(f>=a)&(f<b)].mean()
if __name__=="__main__":
    print("sigma kPa", {k:[round(float(v(r))/1e3,1) for r in(30,40,100,160)] for k,v in LAW.items()})
    print("wall law frame | refl 50-300 1-4k | TL63 TL125 (mean dB)")
    for n,l,Rs,p in(("presented160",[(40,200),(160,25)],900,.006),("presented100",[(40,200),(100,25)],900,.006),("winner",[(30,200),(160,25)],300,.009),("wallA",[(40,200),(160,25)],300,.009)):
        for k,v in LAW.items():
            for lim in(0,1):
                R,t=wall(f,[(r,d,float(v(r))) for r,d in l],Rs,p,lim); TL=-10*np.log10(t)
                print(f"{n:13s}{k:20s}{'limp ' if lim else 'rigid'} {B(R,50,300):.3f} {B(R,1000,4000):.3f} | {B(TL,44.2,88.4):5.1f} {B(TL,88.4,176.8):5.1f}")
    # ranking
    ff=np.geomspace(50,300,40); dens=(30,40,60,80,100,160); C=[]
    for n in(1,2,3):
        for ds in itertools.product(dens,repeat=n):
            if any(a==b for a,b in zip(ds,ds[1:])): continue
            C+=[tuple(zip(ds,[25*i for i in q])) for q in itertools.product(range(1,10),repeat=n) if sum(q)==9]
    print("\nranking",len(C)); fl=np.geomspace(20,50,12)
    for Rs,p in((300,.009),(900,.006)):
        for lim in(0,1):
            for k in("sim","komatsu","catalogue","uts","x0.5"):
                v=LAW[k]; o=[]
                for c in C: o.append(wall(ff,[(r,d,float(v(r))) for r,d in c],Rs,p,lim)[0].mean())
                o=np.array(o); i=o.argsort(); rk={C[j]:n+1 for n,j in enumerate(i)}
                sh=[((30,200),(160,25)),((40,200),(160,25)),((40,200),(100,25)),((30,225),),((40,225),)]
                print(Rs,p,"limp" if lim else "rigid",k,"best",C[i[0]],round(o[i[0]],3),"|"," ".join(f"{'/'.join(f'{a}x{b}' for a,b in c)}:#{rk[c]} {o[C.index(c)]:.3f}" for c in sh),flush=True)
