# Summarise 00 Simulator run JSON (resultProfile=curve). Usage: python3 analyze.py run.json [enclosureNameFilter]
import json,sys,math
d=json.load(open(sys.argv[1]))
flt=sys.argv[2] if len(sys.argv)>2 else ''
def band_stats(fr,key_spl,src=None):
    pass
for r in d['results']:
    name=r['enclosureName']
    if flt and flt not in name: continue
    fr=r['result']['frequencyResponse']
    print('=====',name,'| summary f3 %.0f'%r['summary']['f3'] if r['summary'].get('f3') else '', '| sim sens (catalogue-ish) %.1f'%r['summary']['sensitivity'])
    srcs=[s['id'] for s in r.get('driverSources',[])] or [None]
    for sid in srcs:
        rows=[]
        for p in fr:
            if sid is None or not p.get('hornDrivers'):
                spl=p['spl'];V=None;I=p.get('currentDraw');Z=p['impedance'];x=p['excursion']
            else:
                h=[q for q in p['hornDrivers'] if q['id']==sid][0]
                spl=h['spl'];V=h['voltageRms'];I=h['currentRms'];Z=h['impedanceMagnitude'];x=h['coneExcursion']
            rows.append((p['frequency'],spl,V,I,Z,x,p.get('groupDelay')))
        live=[r_ for r_ in rows if r_[1]>-100]
        if not live: print('  src',sid,'muted'); continue
        pk=max(live,key=lambda q:q[1])
        print('  src',sid,'peak %.1f dB @ %.0f Hz'%(pk[1],pk[0]), 'V=%.2f'%(live[0][2] if live[0][2] is not None else float('nan')))
        # print a sparse table
        for f0 in (50,63,80,100,125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000):
            q=min(rows,key=lambda q:abs(math.log(q[0]/f0)))
            if abs(math.log(q[0]/f0))<0.05:
                print('   %5.0f Hz spl %6.1f  |Z| %5.1f  x %.2f mm  V %s I %.3f gd %s'%(q[0],q[1],q[4],q[5]*1e3,('%.2f'%q[2]) if q[2] is not None else '-',q[3] or 0,('%.2f'%q[6]) if q[6] is not None else '-'))
