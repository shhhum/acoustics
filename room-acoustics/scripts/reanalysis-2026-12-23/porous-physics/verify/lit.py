"""Elastic-frame walls with literature stone-wool inputs: Forum Acusticum 2023 paper 000635 Table 2 (compiled from its refs [20],[12]):
100 kg/m3: r=70600, E=398, loss .3 ; 160 kg/m3: r=88400, E=1375, loss .3. E is printed as MPa; read here as kPa (MPa would exceed solid plastics; assumption).
E at 30/40 = power-law extrapolation through those two points (exponent 2.64), x1/3..x3 tried."""
import numpy as np, biot as B
from functools import partial
I=B.I; F=np.geomspace(20,1000,160); m=(F>=50)&(F<300); lo=(F>=50)&(F<100); o=(F>=88.4)&(F<176.8)
q=np.log(1375/398)/np.log(1.6); E=lambda r:398e3*(r/100)**q
print("exponent %.2f; E30 %.1f E40 %.1f kPa; code sigma/lit: 100: %.2f 160: %.2f"%(q,E(30)/1e3,E(40)/1e3,I.bh(100)/70600,I.bh(160)/88400))
orig=B.layer; B.layer=lambda *a,**k: orig(*a,**{**k,"loss":.3})
W={"40|160":[(.2,40),(.025,160)],"40|100":[(.2,40),(.025,100)],"30|160":[(.2,30),(.025,160)],"40x225":[(.225,40)],"160|40rev":[(.025,160),(.2,40)]}
lit=lambda r:{100:70600.,160:88400.}.get(r,I.bh(r)); fit=lambda r:{100:70600.,160:88400.}.get(r,66.2*r**1.4)
for Rs,ply in ((900,6),(300,9)):
  for n,s in (("front code, cap lit",lit),("front refit, cap lit",fit)):
    for ef in (1/3,1,3):
      for bc in ("bonded","slip"):
        out=[]
        for k,w in W.items():
            v=B.solve(F,[(d,r,s(r),E(r)*(ef if r<90 else 1)) for d,r in w],Rs,ply,bc,bc)
            out.append("%s %.3f/%.3f/%.1f"%(k,v[0][m].mean(),v[0][lo].mean(),np.mean(-10*np.log10(v[1][o]))))
        print(Rs,ply,n,"Efront x%.2f"%ef,bc,"[R50-300/R50-100/TL125]"," ".join(out))
