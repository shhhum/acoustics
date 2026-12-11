# Band metrics from a 00 Simulator run (curve profile).
# usage: python3 metrics.py run.json  -> per enclosure/source: plateau (median of top 1/3 octave-smoothed), -3/-6 dB edges,
# ripple inside -6 dB band, deepest notch above band, |Z|min, max group delay in band, excursion at lower edge.
import json,sys,math,statistics as st
def load(fn):
    d=json.load(open(fn)); return d
def series(r,sid):
    out=[]
    for p in r['result']['frequencyResponse']:
        if sid and p.get('hornDrivers'):
            h=[q for q in p['hornDrivers'] if q['id']==sid][0]
            out.append(dict(f=p['frequency'],spl=h['spl'],Z=h['impedanceMagnitude'],x=h['coneExcursion'],V=h['voltageRms'],I=h['currentRms'],gd=p.get('groupDelay'),P=h.get('realPower')))
        else:
            out.append(dict(f=p['frequency'],spl=p['spl'],Z=p['impedance'],x=p['excursion'],V=None,I=p.get('currentDraw'),gd=p.get('groupDelay'),P=None))
    return out
def smooth(s,oct=1/6):
    res=[]
    for a in s:
        w=[b['spl'] for b in s if abs(math.log2(b['f']/a['f']))<=oct/2]
        res.append(10*math.log10(st.mean([10**(v/10) for v in w])))
    return res
def metrics(s,lo=None,hi=None):
    sm=smooth(s)
    idx=[i for i,a in enumerate(s) if (lo is None or a['f']>=lo) and (hi is None or a['f']<=hi)]
    pk=max(sm[i] for i in idx)
    ref=st.median(sorted([sm[i] for i in idx])[-max(3,len(idx)//3):])
    # edges: walk out from peak
    ipk=max(idx,key=lambda i:sm[i])
    def edge(th,dirn):
        i=ipk
        while 0<=i+dirn<len(s) and sm[i+dirn]>=ref-th: i+=dirn
        return s[i]['f']
    e3l,e3h,e6l,e6h=edge(3,-1),edge(3,1),edge(6,-1),edge(6,1)
    band=[i for i,a in enumerate(s) if e6l<=a['f']<=e6h]
    raw=[s[i]['spl'] for i in band]
    rip=max(raw)-min(raw)
    zmin=min(s[i]['Z'] for i in band)
    gdmax=max((s[i]['gd'] or 0) for i in band)
    # notch: deepest raw local min above e6h within 2 octaves relative to smoothed neighbour
    notch=None
    for i in range(1,len(s)-1):
        if s[i]['f']>e6h*0.8 and s[i]['f']<e6h*4 and s[i]['spl']<s[i-1]['spl'] and s[i]['spl']<s[i+1]['spl']:
            depth=sm[i]-s[i]['spl'] if False else (max(s[j]['spl'] for j in range(max(0,i-10),min(len(s),i+10)))-s[i]['spl'])
            if depth>6 and (notch is None or s[i]['spl']<notch[1]): notch=(s[i]['f'],s[i]['spl'],depth)
    xlo=s[min(band)]['x']*1e3
    return dict(ref=ref,e3=(e3l,e3h),e6=(e6l,e6h),ripple=rip,zmin=zmin,gdmax=gdmax,notch=notch,x_at_e6l_mm=xlo,V=s[0]['V'])
if __name__=='__main__':
    d=load(sys.argv[1]); lo=float(sys.argv[2]) if len(sys.argv)>2 else None; hi=float(sys.argv[3]) if len(sys.argv)>3 else None
    print('run',d['runId'],'rev',d['revision'])
    for r in d['results']:
        srcs=[x['id'] for x in r.get('driverSources',[])] or [None]
        for sid in srcs:
            s=series(r,sid)
            if max(a['spl'] for a in s)<-100: continue
            m=metrics(s,lo,hi)
            print('%-34s %-7s ref %.1f dB  -3dB %.0f-%.0f  -6dB %.0f-%.0f  ripple(in -6) %.1f  Zmin %.1f  gdmax %.1f ms  notch %s  x@lo %.2f mm'%(
                r['enclosureName'][:34],sid or '-',m['ref'],*m['e3'],*m['e6'],m['ripple'],m['zmin'],m['gdmax'],
                ('%.0f Hz %.1f dB (depth %.0f)'%m['notch']) if m['notch'] else 'none',m['x_at_e6l_mm']))
