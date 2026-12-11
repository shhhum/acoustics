"""Architect integration: normalise the per-band requirement and re-score every candidate top.
Requirement: coverage report per-octave on-axis 1 m peak per top (free-field-equivalent, pink, 118 dBA peak at
all standing/seated LA points), re-shaped to an ASSUMED club spectrum (memory) renormalised to the same dBA.
Capability: simulated half-space curves (00audio runs from lowmid / horn-meh specialists) converted to
free-field-equivalent with an assumed baffle-step rule; CD sensitivities are datasheet 1W/1m on horn.
Peak voltage = 2*sqrt(Pnom*Z) (4x rated power for peaks, the specialists' convention)."""
import json, math
L10=math.log10
OCT=[125,250,500,1000,2000,4000,8000]
AW=[-16.1,-8.6,-3.2,0.0,1.2,1.0,-1.1]                 # A-weighting (standard)
TILT=[6,6,1,0,-2,-5,-8]                              # ASSUMED club spectrum re pink (memory)
REQ_PINK={'2pt':[117.4,119.2,121.9,123.3,123.3,123.5,123.9],      # coverage report CHART_DATA
          '4pt':[111.9,113.6,117.6,120.4,120.4,120.5,120.9],
          'fill':[115.1,116.3,119.8,122.1,122.0,122.1,122.6]}
off=10*L10(sum(10**(a/10) for a in AW))-10*L10(sum(10**((a+t)/10) for a,t in zip(AW,TILT)))
REQ={k:[r+t+off for r,t in zip(v,TILT)] for k,v in REQ_PINK.items()}
def hs2ff(f):                                        # ASSUMED baffle-step rule for a ~0.65 m wide top
    if f<=150: return -6.0
    if f>=500: return 0.0
    return -6.0*math.log(500/f)/math.log(500/150)
def interp(curve,f):
    ks=sorted(curve); 
    if f<=ks[0]: return curve[ks[0]]
    if f>=ks[-1]: return curve[ks[-1]]
    for a,b in zip(ks,ks[1:]):
        if a<=f<=b:
            t=math.log(f/a)/math.log(b/a); return curve[a]+t*(curve[b]-curve[a])
def frac(fo,lo,hi):
    a,b=max(fo/2**.5,lo),min(fo*2**.5,hi)
    return 0 if b<=a else math.log(b/a)/math.log(2)
A=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/lowmid/run1_lowmid_analysis.json'))
M=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/lowmid/run2_mid_analysis.json'))
C=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/lowmid/run3_coax_analysis.json'))
H=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/horn-meh/CHART_DATA.json'))
H=H.get('CHART_DATA',H)['spl_at_2V83_1m_halfspace_simulated']
def cur(lst,prefix):
    e=[x for x in lst if x['name'].startswith(prefix)][0]; return {float(k):v for k,v in e['resp'].items()}
def hcur(name):
    return {f:v for f,v in zip(H['freq_Hz'],H['series'][name]) if v is not None}
def flat(s,roll8k=-3): return {1000:s,4000:s,8000:s+roll8k,16000:s+roll8k}   # ASSUMED CD response after EQ
Vpk=lambda P,Z: 2*math.sqrt(P*Z)
# lowmid's requirement in hs terms (for converting their excursion margins): L3+9.54+6.02-G
def G(f): return 6 if f<=150 else 3 if f>=250 else 6-3*math.log(f/150)/math.log(250/150)
def lm_req_hs(f): return 120.1+9.54+6.02-G(f)
def my_req_hs(f,lay):
    i=min(range(7),key=lambda k:abs(math.log(OCT[k]/f))); return REQ[lay][i]-hs2ff(f)
# band = (name, lo, hi, curve, is_hs_sim, Vpk, xmargin_spec)  xmargin_spec=('lowmid',X2pt,fb) or ('cap_hs',cap,fb) or None
cands={
 'K1 2-way: 12NDL76 vented 50 L + DE980TN/ME90':dict(top_h=0.78,bands=[
   ('LF 12NDL76',100,1000,cur(A,'LM9'),True,Vpk(400,8),('lowmid',-0.8,100)),
   ('HF DE980TN',1000,18000,flat(108.5),False,Vpk(110,8),None)],lobe=(0.29,1000),drv_eur=200+282+90,wood=150,diff=2,cov='80x60 (ME90)'),
 'K2 3-way horn-mid: 2x12NW100 110 L + 8NSM64 horn + DE980TN/ME90':dict(top_h=1.0,bands=[
   ('LM 2x12NW100',100,300,cur(A,'LM8'),True,Vpk(1000,8),('lowmid',6.8,100)),
   ('MID 8NSM64 horn',300,1000,cur(M,'M4'),True,Vpk(250,8),('lowmid',3.9,300)),
   ('HF DE980TN',1000,18000,flat(108.5),False,Vpk(110,8),None)],lobe=(0.26,1000),drv_eur=2*230+200+282+90,wood=220,diff=3,cov='80x60 above 1.2 kHz'),
 'K3 coax 3-way: 2x12NW100 110 L + DCX464 on ME464':dict(top_h=1.0,bands=[
   ('LM 2x12NW100',100,400,cur(A,'LM8'),True,Vpk(1000,8),('lowmid',6.8,100)),
   ('MF DCX464',400,4000,flat(111.1),False,Vpk(110,8),None),
   ('HF DCX464',4000,18000,flat(111.4),False,Vpk(80,8),None)],lobe=(0.41,400),drv_eur=2*230+459+720,wood=200,diff=2,cov='70x55 (ME464)'),
 'K4 MEH3b: 2x10NW64 + 4x6NSM51 + 1.4in CD':dict(top_h=0.70,bands=[
   ('LM 2x10NW64 (horn)',100,250,hcur('MEH3b low-mids 2x10NW64 (4 ohm, 2 W)'),True,Vpk(600,4),('cap_hs',127.5+20*L10(6/4.41),100)),
   ('MID 4x6NSM51 (horn)',250,1000,hcur('MEH3b mids 4x6NSM51'),True,Vpk(1000,8),('cap_hs',127.5+20*L10(2.8/0.69),250)),
   ('HF DE980TN in MEH',1000,18000,{1000:108.5-5,2000:108.5-2,4000:108.5-0.6,8000:105.5,16000:105.5},False,Vpk(110,8),None)],
   lobe=(0.05,1000),drv_eur=1300,wood=250,diff=5,cov='~60x40 (MEH2/3 geometry)'),
 'K5 coax 2-way: 15CXN88 vented 90 L':dict(top_h=0.78,bands=[
   ('LF 15CXN88',100,1200,cur(C,'C2'),True,Vpk(500,8),('lowmid',5.4,100)),
   ('HF 15CXN88',1200,18000,flat(106),False,Vpk(80,8),None)],lobe=(0.0,1200),drv_eur=550,wood=150,diff=1,cov='coax, pattern not on datasheet'),
 'K0 hi-fi DR 3-way (reference): 15NW100 + 8MDN51 + TW29BN dome':dict(top_h=0.78,bands=[
   ('LM 15NW100',100,400,cur(A,'LM4'),True,Vpk(1000,8),('lowmid',4.6,100)),
   ('MID 8MDN51 sealed',400,2600,cur(M,'M1'),True,Vpk(200,8),None),
   ('HF TW29BN dome',2600,20000,{2000:95,20000:95},False,Vpk(80,4),None)],lobe=(0.15,2600),drv_eur=257+130+300,wood=150,diff=2,cov='DR, beams above ~1.3 kHz'),
}
PAD_HF=9.0   # hiss pad on CD channels (HF report)
out={'req_ff_1m_peak_club':{k:[round(x,1) for x in v] for k,v in REQ.items()},'tilt_renorm_dB':round(off,2),'cands':{}}
for name,c in cands.items():
    rb=[]
    for (bn,lo,hi,crv,hs,vp,xs) in c['bands']:
        row={'band':bn,'lo':lo,'hi':hi,'Vpk':round(vp,1)}
        # capability at band centre(s)
        caps=[]
        for fo in OCT:
            fr=frac(fo,lo,hi)
            if fr<=0: continue
            fe=min(max(fo,lo*1.15),hi/1.15)
            s=interp(crv,fe)+(hs2ff(fe) if hs else 0)
            caps.append((fo,fr,s))
        row['sens_ff_mean']=round(sum(s for _,_,s in caps)/len(caps),1)
        row['maxspl_ff_thermal']=round(min(s for _,_,s in caps)+20*L10(vp/2.83),1)
        for lay in REQ:
            vn=math.sqrt(sum((2.83*10**((REQ[lay][OCT.index(fo)]+10*L10(fr)-s)/20))**2 for fo,fr,s in caps))
            m_th=20*L10(vp/vn)
            if xs is None: m_x=None
            elif xs[0]=='lowmid': m_x=xs[1]+lm_req_hs(xs[2])-my_req_hs(xs[2],lay)
            else: m_x=xs[1]-my_req_hs(xs[2],lay)
            pad=PAD_HF if bn.startswith(('HF','MF')) and not 'dome' in bn else 0
            row[lay]={'V_need':round(vn,1),'margin_thermal':round(m_th,1),'margin_x':None if m_x is None else round(m_x,1),
                      'margin':round(min(m_th, m_x if m_x is not None else 99),1),
                      'amp_V_pk_with_pad':round(vn*10**(pad/20),1)}
        rb.append(row)
    d,f=c['lobe']; lam=343/f
    null=None if d==0 or lam/(2*d)>=1 else round(math.degrees(math.asin(lam/(2*d))),1)
    out['cands'][name]=dict(bands=rb,top_h=c['top_h'],first_null_deg=null,drv_eur=c['drv_eur'],wood_eur=c['wood'],diff=c['diff'],cov=c['cov'],
        min_margin={lay:min(r[lay]['margin'] for r in rb) for lay in REQ})
json.dump(out,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/architect/integrate.json','w'),indent=1)
print('tilt renorm',round(off,2)); 
for lay,v in REQ.items(): print(lay,[round(x,1) for x in v])
for n,c in out['cands'].items():
    print('\n'+n,'| null',c['first_null_deg'],'| min margin',c['min_margin'])
    for r in c['bands']:
        print('  %-22s %5d-%5d sensFF %.1f maxFF %.1f Vpk %.0f | 2pt th %+.1f x %s Vneed %.0f ampV %.0f | 4pt %+.1f | fill %+.1f'%(r['band'],r['lo'],r['hi'],r['sens_ff_mean'],r['maxspl_ff_thermal'],r['Vpk'],
          r['2pt']['margin_thermal'],r['2pt']['margin_x'],r['2pt']['V_need'],r['2pt']['amp_V_pk_with_pad'],r['4pt']['margin'],r['fill']['margin']))
