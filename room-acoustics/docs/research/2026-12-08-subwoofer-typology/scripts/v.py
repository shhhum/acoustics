import json,sys
d=json.loads(open(sys.argv[1]).read())
for r in d['results']:
    fr=r['result']['frequencyResponse']
    out=[]
    for x in fr:
        if x['frequency'] in () : pass
    for f0 in (60,100,150,200):
        x=min(fr,key=lambda x:abs(x['frequency']-f0))
        out.append('%.0fHz V=%.1f VA=%.0f' % (x['frequency'],x['currentDraw']*x['impedance'],x['apparentPower']))
    print(r['enclosureName'][:30],out)
