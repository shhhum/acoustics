"""Verifier (2026-12-23): own solver, no soundroom.tmm/porous/materials import. Own JCA, own scattering-free
impedance recursion + pressure-chain transmission, Gauss-Legendre angle quadrature, trapezoid band means in log f.
Also: limp frame derived from Biot (K_frame=0), and elastic-frame Biot at NORMAL incidence with wool bonded to the ply."""
import numpy as np, csv
from pathlib import Path
from scipy.linalg import expm
OUT = Path(__file__).resolve().parents[4]/"docs/research/figures/2026-12-23-reanalysis/re-optimise/verify"
r0,c0,eta,kap,gam,cp,P0=1.204,343.,1.82e-5,.0257,1.4,1006.,101325.; Z0=r0*c0
gl,gw=np.polynomial.legendre.leggauss(400); TM=np.deg2rad(78); TH=(gl+1)/2*TM; W=gw*np.sin(2*TH); W/=W.sum()
BANDS=[(30,50),(50,100),(100,300),(300,1000),(1000,4000)]
def sig(rho): return 3.18e-9*rho**1.53/(8e-6)**2
def jca(rho,w,sc=1.):
    s=sc*sig(rho); ph=1-rho/2600; a=1.05 if rho>=90 else 1.
    L=np.sqrt(8*a*eta/(s*ph)); Lp=2*L
    re=a*r0/ph*(1+s*ph/(1j*w*r0*a)*np.sqrt(1+4j*a*a*eta*r0*w/(s*L*ph)**2))
    b=1+8*kap/(1j*w*Lp**2*r0*cp)*np.sqrt(1+1j*w*r0*Lp**2*cp/(16*kap))
    return re, gam*P0/ph/(gam-(gam-1)/b), ph
def limp(rho,re,ph):
    # Biot, K_frame->0, incompressible fibres: rho22=phi^2 re, rho12=phi r0-rho22, rho11=rho-rho12
    r22=ph*ph*re; r12=ph*r0-r22; r11=rho-r12
    rt=r11-r12**2/r22; g=ph*(r12/r22-(1-ph)/ph)
    return re*rt/(rt+re*g*g)
def wall(layers,ply,Rs,m,f,th=TH,w8=W,sc=1.,frame="rigid"):
    w=2*np.pi*f[:,None]; s=np.sin(th)[None]; c=np.cos(th)[None]; Zt=Z0/c; kx=w/c0*s
    h=ply/1e3; D=8e9*h**3*(1+.03j)/(12*(1-.09))
    Z=Zt+1j*(w*600*h-D*kx**4/w)            # impedance at room side of plate
    t=Zt/Z                                 # p_transmitted / p(front)
    for x in reversed(layers):
        d=x[-1]/1e3
        if d<=0: continue
        if x[0]=="g": re,K=np.full_like(w,r0,complex),np.full_like(w,r0*c0**2,complex)
        else:
            re,K,ph=jca(x[1],w,sc)
            if frame=="limp": re=limp(x[1],re,ph)
        k=np.sqrt(w*w*re/K-kx**2+0j); k=np.where(k.imag>0,-k,k); Zc=w*re/k
        G=(Z-Zc)/(Z+Zc); e=np.exp(-1j*k*d)
        t=t*(1+G)*e/(1+G*e*e); Z=Zc*(1+G*e*e)/(1-G*e*e)
    jm=1j*w*m; zf=Rs*jm/(Rs+jm); Zs=Z+zf; t=t*Z/Zs
    R=(Zs-Zt)/(Zs+Zt)
    return (abs(R)**2)@w8, -10*np.log10((abs(t*(1+R))**2)@w8)
def tmean(y,lo,hi,f):
    x=np.log(f); return np.trapezoid(y,x)/(x[-1]-x[0])
def bands(*a,**k):
    o=[]
    for lo,hi in BANDS: f=np.geomspace(lo,hi,161); o.append(tmean(wall(*a,f,**k)[0],lo,hi,f))
    f=np.geomspace(31.5,125,161); o.append(tmean(wall(*a,f,**k)[1],31.5,125,f))
    f=np.geomspace(50,300,241); o.append(tmean(wall(*a,f,**k)[0],50,300,f)); return np.array(o)
def biot_normal(layers,ply,Rs,m,f,E,loss=.1,sc=1.):
    """1-D Biot. state [us,uf,ss,sf]; wool bonded to ply; layers bonded to one another; free front face. returns |R|^2, TL"""
    R2=[];TL=[]
    for ff in f:
        w=2*np.pi*ff; h=ply/1e3
        T=np.eye(4,dtype=complex); phf=phb=None
        for _,rho,t in layers:
            re,K,ph=jca(rho,np.array(w),sc); r22=ph*ph*re; r12=ph*r0-r22; r11=rho-r12
            Kf=K*ph; Rb=ph*Kf; Q=(1-ph)*Kf; P=E(rho)*(1+1j*loss)+(1-ph)**2/ph*Kf
            C=np.linalg.inv(np.array([[P,Q],[Q,Rb]])); A=np.zeros((4,4),complex); A[:2,2:]=C; A[2:,:2]=-w*w*np.array([[r11,r12],[r12,r22]])
            if phf is None: phf=ph
            else:  # interface prev->this: x_new=J x_old ; continuity us, phi(uf-us), total stress, pore pressure
                q=phb/ph; J=np.zeros((4,4),complex); J[0,0]=1; J[1]=[1-q,q,0,0]; J[3,3]=ph/phb; J[2]=[0,0,1,1-ph/phb]; T=J@T
            T=expm(A*t/1e3)@T; phb=ph
        # unknown us0,uf0,p0 at front face, w plate -> eqs: us(d)=w, uf(d)=w, -(ss+sf)... plate: force in +x = -(ss+sf) - pt
        F=np.array([[1,0,0],[0,1,0],[0,0,-(1-phf)],[0,0,-phf]],complex); B=T@F
        zp=Z0+1j*w*600*h
        M=np.array([[*B[0],-1],[*B[1],-1],[*(-(B[2]+B[3])),-1j*w*zp],[(1-phf),phf,0,0]],complex)
        x=np.linalg.solve(M,np.array([0,0,0,1],complex)) # unit surface displacement
        v=1j*w; jm=1j*w*m; zf=Rs*jm/(Rs+jm); Zs=x[2]/v+zf; r=(Zs-Z0)/(Zs+Z0); pt=Z0*1j*w*x[3]
        R2.append(abs(r)**2); TL.append(-20*np.log10(abs(pt/(Zs*v)*(1+r))))
    return np.array(R2),np.array(TL)
w_=lambda r,t:("w",r,t)
D={"P160 Rs900":([w_(40,200),w_(160,25)],6,900,.3),"P100 Rs900":([w_(40,200),w_(100,25)],6,900,.3),"P160 Rs400":([w_(40,200),w_(160,25)],6,400,.3),
 "saved":([w_(30,200),w_(160,25)],9,300,.3),"T1":([w_(30,200),w_(160,25)],6,400,.3),"B1":([w_(40,175),w_(160,50)],6,400,.3),
 "200mm":([w_(40,166),w_(160,25)],6,400,.3),"300mm":([w_(40,266),w_(160,25)],6,400,.3),"reversed":([w_(160,25),w_(40,200)],6,400,.3)}
if __name__=="__main__":
    rows=[]; np.set_printoptions(suppress=True,linewidth=160)
    for fr in ("rigid","limp"):
        for sc in (1,.5,2):
            print("\n",fr,"sigma x",sc,"[5 bands, TL31.5-125, r50-300]")
            for n,a in D.items():
                b=bands(*a,sc=sc,frame=fr); rows.append([fr,sc,n,*b.round(4)]); print(n.ljust(12),b.round(3))
    print("\nRs sweep, own solver; P160 wall: mean5 | r50-300 | r100-300 | r1-4k ; octave-count weighted 30-4k")
    for fr in ("rigid","limp"):
        for Rs in (100,200,300,400,500,600,900,1500):
            b=bands([w_(40,200),w_(160,25)],6,Rs,.3,frame=fr); oc=np.log2([5/3,2,3,10/3,4]); print(fr,Rs,b[:5].mean().round(4),b[6].round(4),b[2].round(4),b[4].round(4),(b[:5]@oc/oc.sum()).round(4)); rows.append([fr+"_Rs",1,Rs,*b.round(4)])
    f=np.geomspace(31.5,125,80); th0=np.array([0.]); w0=np.array([1.])
    print("\nNormal incidence mean TL 31.5-125 / refl 30-125: rigid, limp, elastic frame Biot (longitudinal modulus E kPa at 40 kg/m3, scaled rho^1.5)")
    for n in ("P160 Rs900","P100 Rs900","saved","B1"):
        a=D[n]; o=[f"{wall(*a,f,th0,w0,frame=x)[1].mean():.1f}/{wall(*a,f,th0,w0,frame=x)[0].mean():.3f}" for x in ("rigid","limp")]
        for E0 in (.5,5,20,50,150,500,1e6):
            r,t=biot_normal(*a,f,lambda rho:E0*1e3*(rho/40)**1.5); o.append(f"E{E0:g}:{t.mean():.1f}/{r.mean():.3f}"); rows.append([f"biotE{E0:g}",1,n,t.mean().round(2),r.mean().round(3)])
        print(n.ljust(11),"  ".join(o))
    with open(OUT/"v1_independent.csv","w",newline="") as fh: csv.writer(fh).writerows([["model","sigma_scale","design","r30_50","r50_100","r100_300","r300_1k","r1k_4k","TL31_125","r50_300"]]+rows)
