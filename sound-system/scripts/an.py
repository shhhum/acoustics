import json,sys,math
p=sys.argv[1]
raw=open(p).read()
try:
    d=json.loads(raw)
except Exception:
    # may be wrapped list
    d=json.loads(raw)
if isinstance(d,list): d=json.loads(d[0]['text'])
print('run',d['runId'],'rev',d['revision'])
def interp(fr,key,f):
    for a,b in zip(fr,fr[1:]):
        if a['frequency']<=f<=b['frequency']:
            t=(math.log(f)-math.log(a['frequency']))/(math.log(b['frequency'])-math.log(a['frequency']))
            va,vb=a.get(key),b.get(key)
            if va is None or vb is None: return None
            return va+(vb-va)*t
for r in d['results']:
    fr=r['result']['frequencyResponse']
    s=r['summary']
    print('\n==',r['enclosureName'],'|',r.get('enclosureId'))
    print(' summary',{k:(round(v,2) if isinstance(v,(int,float)) else v) for k,v in s.items()})
    extra={k:v for k,v in r['result'].items() if k not in('frequencyResponse','config','summary')}
    if extra: print(' extra',json.dumps(extra)[:800])
    for k in ('portVolumeIssues','warnings','insights'):
        if r.get(k): print(' ',k,json.dumps(r[k])[:600])
    print(' keys',sorted(fr[0].keys()))
    for f in (20,25,28,30,32,35,40,50,60,80,100,120):
        row=[f]
        for key in ('spl','maxSpl','maxSplMechanical','maxSplThermal','excursion','groupDelay','impedance','portVelocity','rearPortVelocity','frontPortVelocity'):
            v=interp(fr,key,f)
            row.append(None if v is None else round(v*1000 if key=='excursion' else v,1))
        print(' f=%s spl=%s max=%s mech=%s therm=%s x=%smm gd=%s Z=%s pv=%s rpv=%s fpv=%s'%tuple(row))
    zmin=min((x['impedance'],x['frequency']) for x in fr if x['frequency']<=200)
    xm=max((x['excursion'],x['frequency']) for x in fr)
    print(' Zmin(<=200Hz)=%.2f@%.1f  peak x=%.1fmm@%.1f'%(zmin[0],zmin[1],xm[0]*1000,xm[1]))
    m=[(x['maxSpl'],x['frequency']) for x in fr if 25<=x['frequency']<=100]
    print(' maxSpl 25-100: min %.1f@%.1f max %.1f@%.1f'%(min(m)[0],min(m)[1],max(m)[0],max(m)[1]))
    pv=[k for k in fr[0].keys() if 'ort' in k or 'utlet' in k]
    print(' port-ish keys',pv)
