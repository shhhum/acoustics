"""Adversarial reviewer: re-run the architect's margin model (architect/integrate.py, unchanged logic)
under alternative requirement assumptions, and add two 2-way candidates the architect omitted.
Labels: all outputs are [C] computed from the specialists' [S] curves; tilts/targets are [M] assumptions."""
import json, re, copy
SRC=open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/architect/integrate.py').read()
SRC=SRC.replace("json.dump(out,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/architect/integrate.json','w'),indent=1)","")
SRC=SRC.split("print('tilt renorm'")[0]
EXTRA='''
cands['K6 2-way: 2x10NDL88 vented 55 L + DE980TN/ME90 (omitted by architect)']=dict(top_h=0.78,bands=[
   ('LF 2x10NDL88',100,1000,cur(A,'LM6'),True,Vpk(700,8),('lowmid',2.2,100)),
   ('HF DE980TN',1000,18000,flat(108.5),False,Vpk(110,8),None)],lobe=(0.30,1000),drv_eur=2*180+282+90,wood=150,diff=2,cov='80x60')
cands['K7 2-way: 2x12NW100 vented 110 L + DE980TN/ME90 (cone count control)']=dict(top_h=1.0,bands=[
   ('LF 2x12NW100',100,1000,cur(A,'LM8'),True,Vpk(1000,8),('lowmid',6.8,100)),
   ('HF DE980TN',1000,18000,flat(108.5),False,Vpk(110,8),None)],lobe=(0.35,1000),drv_eur=2*230+282+90,wood=200,diff=2,cov='80x60')
'''
def run(tilt=None, shift=0.0, lm_lo=100):
    s=SRC
    if tilt is not None: s=s.replace("TILT=[6,6,1,0,-2,-5,-8]","TILT=%r"%tilt)
    s=s.replace("PAD_HF=9.0",EXTRA+"\nPAD_HF=9.0")
    if lm_lo!=100:
        s=s.replace("for (bn,lo,hi,crv,hs,vp,xs) in c['bands']:","for (bn,lo,hi,crv,hs,vp,xs) in c['bands']:\n        lo = %d if lo==100 else lo"%lm_lo)
    g={}
    exec(compile(s,'integ','exec'),g)
    REQ=g['REQ']
    for k in REQ: REQ[k]=[x+shift for x in REQ[k]]
    # recompute margins with shifted REQ: re-exec loop is simplest -> rerun with patched REQ
    return g
def margins(tilt=None, shift=0.0, lm_lo=100):
    s=SRC
    if tilt is not None: s=s.replace("TILT=[6,6,1,0,-2,-5,-8]","TILT=%r"%tilt)
    s=s.replace("REQ={k:[r+t+off for r,t in zip(v,TILT)] for k,v in REQ_PINK.items()}",
                "REQ={k:[r+t+off+(%f) for r,t in zip(v,TILT)] for k,v in REQ_PINK.items()}"%shift)
    s=s.replace("PAD_HF=9.0",EXTRA+"\nPAD_HF=9.0")
    if lm_lo!=100:
        s=s.replace("for (bn,lo,hi,crv,hs,vp,xs) in c['bands']:","for (bn,lo,hi,crv,hs,vp,xs) in c['bands']:\n        lo = %d if lo==100 else lo"%lm_lo)
    g={}; exec(compile(s,'integ','exec'),g)
    return {n.split(':')[0]:c['min_margin'] for n,c in g['out']['cands'].items()}, g['out']
V={
 'base (architect: 103 dBA+15 crest, tilt +6/+6, xo 100)':dict(),
 'tilt +4/+3 at 125/250 [M]':dict(tilt=[4,3,1,0,-2,-5,-8]),
 '103 dBA + 12 dB crest (-3 dB)':dict(shift=-3),
 '100 dBA + 12 dB crest (-6 dB)':dict(shift=-6),
 'sub/top xo 120 Hz':dict(lm_lo=120),
 'tilt +4/+3 and xo 120':dict(tilt=[4,3,1,0,-2,-5,-8],lm_lo=120),
}
res={}
for k,kw in V.items():
    m,out=margins(**kw); res[k]=m
    if k.startswith('base'): base_out=out
for k,m in res.items():
    print('\n==',k)
    for n,v in m.items(): print('  %-4s 2pt %+5.1f  4pt %+5.1f  hybrid %+5.1f'%(n,v['2pt'],v['4pt'],v['fill']))
for n,c in base_out['cands'].items():
    if n.startswith(('K6','K7')):
        print('\n'+n,c['first_null_deg'])
        for r in c['bands']: print('  ',r['band'],r['sens_ff_mean'],r['maxspl_ff_thermal'],r['2pt']['margin_thermal'],r['2pt']['margin_x'],r['4pt']['margin'])
json.dump(res,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/reviewer/sensitivity.json','w'),indent=1)
