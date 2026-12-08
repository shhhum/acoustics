"""Print SPL/excursion at 90 V and M(f)=min(SPL@90V, SPL@15mm) per frequency, plus room proxy.
Room proxy (front-wall-centre G from first pass, given values only 25-55 Hz): M+G, min over 30-55 Hz."""
import json,sys,numpy as np
G={25:11,28:14,30:10,35:3,40:0,50:2,55:5}
fq=[20,25,28,30,32,34,36,38,40,42,45,48,50,55,60,65,70,80,90,100,120,150]
for fn in sys.argv[1:]:
  d=json.load(open(fn))
  print(fn,'\nf      '+' '.join(f'{q:5d}' for q in fq))
  for r in d['results']:
    fr=r['result']['frequencyResponse']; f=np.array([p['frequency'] for p in fr]); s=np.array([p['spl'] for p in fr]); x=np.array([p['excursion'] for p in fr])*1e3
    XL=11.5 if '21DS115' in r['result']['config']['driver']['model'] else 15.0
    M=s+20*np.log10(np.minimum(1,XL/x))
    I=lambda a,q: float(np.interp(np.log(q),np.log(f),a))
    print(r['enclosureName'][:40]); print(' SPL   '+' '.join(f'{I(s,q):5.1f}' for q in fq)); print(' x mm  '+' '.join(f'{I(x,q):5.1f}' for q in fq)); print(' M     '+' '.join(f'{I(M,q):5.1f}' for q in fq))
    band=(f>=33)&(f<=80); band2=(f>=35)&(f<=80)
    room=min(I(M,q)+g for q,g in G.items() if q>=30)
    print(f'  flatM 33-80={M[band].min():.1f}  35-80={M[band2].min():.1f}  M30={I(M,30):.1f}  roomproxy min(M+G,30-55)={room:.1f}  f3={r["summary"].get("f3",0):.1f}')
