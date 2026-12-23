"""Can the undocumented counts 1244/322/9566 be produced by a natural enumeration with a variable leftover gap?"""
import itertools
from math import comb
D=(30,40,60,80,100,160); tgt=(322,1244,9566); hits=[]
for order in ("strict","nondecr","adjdiff","any"):
  for fr in (D,(30,),(30,40),(30,40,60)):
    for bk in (D,(60,80,100,160),(80,100,160),(100,160),(40,60,80,100,160)):
      nd={}
      for k in (1,2,3):
        c=0
        for p in itertools.product(D,repeat=k):
            if p[0] not in fr or (k>1 and p[-1] not in bk): continue
            pr=list(zip(p,p[1:]))
            if order=="strict" and not all(a<b for a,b in pr): continue
            if order=="nondecr" and not all(a<=b for a,b in pr): continue
            if order=="adjdiff" and not all(a!=b for a,b in pr): continue
            c+=1
        nd[k]=c
      for ks in ((1,2,3),(2,3),(1,2),(2,),(3,)):
        for posm in ((1,1,1),(1,2,2),(1,2,3),(2,3,4)):
          for slack in range(0,12):      # panels allowed to be left out
            for floor in (0,3,4,5,6):
              ok=True; out=[]
              for N in (7,9,15):
                t=sum(nd[k]*posm[k-1]*comb(n-1,k-1) for k in ks for n in range(max(k,floor,N-slack),N+1)); out.append(t)
              if out[0]==tgt[0] or out[1]==tgt[1] or out[2]==tgt[2]: hits.append((sum(a==b for a,b in zip(out,tgt)),out,order,fr,bk,ks,posm,slack,floor))
hits.sort(key=lambda h:-h[0]); print(len(hits),"partial hits; best matches exactly",hits[0][0] if hits else 0,"of 3 counts"); [print(h) for h in hits[:5]]
