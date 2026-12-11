"""Re-derive 2-pt vs 4-pt evenness from coverage/maps.json with the same keep-out radius around every occupied stack."""
import json, numpy as np
M=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/coverage/maps.json'))
x=M['x0']+M['dx']*np.arange(M['nx']); y=M['y0']+M['dx']*np.arange(M['ny']); X,Y=np.meshgrid(x,y)
LA=(X>=0.5-1e-9)&(X<=5.7+1e-9)&(Y>=1.5-1e-9)&(Y<=5.0+1e-9)
S={'2pt':[(0.55,0.55),(5.65,0.55)],'4pt':[(0.55,0.55),(5.65,0.55),(0.55,5.25),(5.65,5.25)]}
out={}
for R in (0,1.0,1.5):
  for lay in ('2pt','4pt'):
    dmin=np.min([np.hypot(X-p[0],Y-p[1]) for p in S[lay]],0)
    mask=LA&(dmin>=R)
    for key in ('broad','4k'):
      v=np.array(M['maps'][f'{lay}_{key}'],float)[mask]; v=v-v.mean()
      out[f'R{R} {lay} {key}']=dict(area_m2=round(mask.sum()*0.04,2),std=round(float(v.std()),2),p95_p5=round(float(np.percentile(v,95)-np.percentile(v,5)),2),max=round(float(v.max()),2))
  # same mask for both (4pt keep-out applied to both layouts): apples to apples
  dmin4=np.min([np.hypot(X-p[0],Y-p[1]) for p in S['4pt']],0); mask=LA&(dmin4>=R)
  for lay in ('2pt','4pt'):
    v=np.array(M['maps'][f'{lay}_broad'],float)[mask]; v=v-v.mean()
    out[f'R{R} common-mask {lay} broad']=dict(area_m2=round(mask.sum()*0.04,2),std=round(float(v.std()),2),p95_p5=round(float(np.percentile(v,95)-np.percentile(v,5)),2),max=round(float(v.max()),2))
json.dump(out,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/review-physics/sym_excl.json','w'),indent=1)
for k,v in out.items(): print(k,v)
