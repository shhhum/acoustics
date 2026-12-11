"""Scores + CHART_DATA assembly. Scoring logic (architect):
club = clip(5 + 5*m/6) with m = min per-band 2-point margin (dB) from integrate.json
lowlevel/evenness = rubric (see report); build = 10-2*(difficulty-1); cost = 10*(2000-EUR)/1500 clipped; fit: 0.78 m top =10, MEH depth =8, 1.0 m top only =7."""
import json
d=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/architect/integrate.json'))
clip=lambda x:max(0,min(10,x))
rub={'K1':(4,5,10,2),'K2':(6,5,7,3),'K3':(8,8,7,3),'K4':(7,6,8,3),'K5':(6,7,10,2),'K0':(5,4,9,3)}  # lowlevel, evenness, fit, channels
rows=[]
for n,c in d['cands'].items():
    k=n[:2]; m=c['min_margin']['2pt']; tot=c['drv_eur']+c['wood_eur']
    ll,ev,fit,ch=rub[k]
    s=dict(club=round(clip(5+5*m/6),1),lowlevel=ll,evenness=ev,build=10-2*(c['diff']-1),cost=round(clip(10*(2000-tot)/1500),1),fit=fit)
    b0=c['bands'][0]
    rows.append(dict(name=n,scores=s,score_sum=round(sum(s.values()),1),lowest_band_sens_ff_2p83V=b0['sens_ff_mean'],
      lowest_band_maxspl_ff_peak=b0['maxspl_ff_thermal'],min_margin_dB=c['min_margin'],cost_eur_per_stack=tot,
      channels_per_stack=ch,top_height_m=c['top_h'],first_null_deg=c['first_null_deg']))
for r in rows: print(r['name'][:40],r['scores'],r['score_sum'],r['cost_eur_per_stack'],r['min_margin_dB'])
json.dump(rows,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/architect/scores.json','w'),indent=1)
