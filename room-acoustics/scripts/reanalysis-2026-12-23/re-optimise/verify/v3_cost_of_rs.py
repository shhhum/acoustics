"""Verifier: (a) Rs 900->400 split into sub-bands and by the project's own objective (refl 50-300) incl. +-50 % sigma;
(b) areal mass interaction; (c) which Rs minimises each candidate objective."""
from v1_independent import *
P=[w_(40,200),w_(160,25)]
def b(Rs,m,lo,hi,**k): f=np.geomspace(lo,hi,161); return tmean(wall(P,6,Rs,m,f,**k)[0],lo,hi,f)
for lo,hi in ((50,100),(50,300),(100,150),(150,300),(300,1000),(1000,2000),(2000,4000),(4000,8000)):
    print(lo,hi,"Rs900 %.3f Rs400 %.3f Rs300 %.3f"%tuple(b(r,.3,lo,hi) for r in (900,400,300)))
print("50-300 diff (400-900) for sigma .5,.75,1,1.5,2:",[round(b(400,.3,50,300,sc=s)-b(900,.3,50,300,sc=s),3) for s in (.5,.75,1,1.5,2)])
R=np.r_[50:2001:50]
for fr in ("rigid","limp"):
  for sc in (.5,1,2):
    for m in (.1,.3,.5):
        X=np.array([bands(P,6,r,m,sc=sc,frame=fr) for r in R]); oc=np.log2([5/3,2,3,10/3,4])
        g=lambda y:(int(R[y.argmin()]),int(R[y<y.min()+.005][0]),int(R[y<y.min()+.005][-1]))
        print(fr,sc,m,"mean5 opt(lo,hi within .005)",g(X[:,:5].mean(1)),"per-octave",g(X[:,:5]@oc/oc.sum()),"r50-300",g(X[:,6]),"50-4k per-oct",g(X[:,1:5]@oc[1:]/oc[1:].sum()))
