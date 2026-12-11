"""K3 low-mid voltage need in the hybrid when the rear fills are high-passed at 150 Hz (LR4), so they do not help
in the 125 Hz octave. Re-uses the architect's assumptions (club tilt, hs2ff rule, 4x Pnom peaks) copied from
architect/integrate.py; does NOT import it (importing would rewrite integrate.json)."""
import json, math
L10=math.log10
OCT=[125,250,500,1000,2000,4000,8000]
REQ={'2pt':[124.8,126.6,124.3,124.7,122.7,119.9,117.3],'fill':[122.5,123.7,122.2,123.5,121.4,118.5,116.0],'4pt':[119.3,121.0,120.0,121.8,119.8,116.9,114.3]}
A=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/lowmid/run1_lowmid_analysis.json'))
e=[x for x in A if x['name'].startswith('LM8')][0]; crv={float(k):v for k,v in e['resp'].items()}
def interp(f):
    ks=sorted(crv)
    for a,b in zip(ks,ks[1:]):
        if a<=f<=b: t=math.log(f/a)/math.log(b/a); return crv[a]+t*(crv[b]-crv[a])
def hs2ff(f): return -6.0 if f<=150 else 0.0 if f>=500 else -6.0*math.log(500/f)/math.log(500/150)
def frac(fo,lo,hi):
    a,b=max(fo/2**.5,lo),min(fo*2**.5,hi); return 0 if b<=a else math.log(b/a)/math.log(2)
def need(req,lo=100,hi=400):
    parts={}
    for i,fo in enumerate(OCT):
        fr=frac(fo,lo,hi)
        if fr<=0: continue
        fe=min(max(fo,lo*1.15),hi/1.15); s=interp(fe)+hs2ff(fe)
        parts[fo]=2.83*10**((req[i]+10*L10(fr)-s)/20)
    return math.sqrt(sum(v*v for v in parts.values())),{k:round(v,1) for k,v in parts.items()}
Vlim=2*math.sqrt(1000*8); out={}
for lab,req in [('2pt',REQ['2pt']),('4pt',REQ['4pt']),('fill (architect)',REQ['fill']),
                ('fill, fills HP150 -> 125 oct from 2pt',[REQ['2pt'][0]]+REQ['fill'][1:])]:
    v,p=need(req); out[lab]=dict(V_need=round(v,1),margin_dB=round(20*L10(Vlim/v),1),per_octave_V=p)
for lab,(lo,hi) in {'fc80':(80,400),'fc120':(120,400)}.items():
    v,p=need(REQ['2pt'],lo,hi); out['2pt '+lab]=dict(V_need=round(v,1),margin_dB=round(20*L10(Vlim/v),1),per_octave_V=p)
json.dump(out,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/review-physics/hybrid_hp.json','w'),indent=1)
print(json.dumps(out,indent=1))
