"""Reviewer spot checks [C]: crossover-region summation for near/lying listeners (vertical, LR4 in phase,
time-aligned at seated ear at room centre), horizontal pair narrowing, hiss vs chain dynamic range, top weight."""
import math, json
c=343.0
def vsum(h_lo,h_hi,f,r,ear,ref_r=3.47,ref_ear=0.9):
    d=lambda h,rr,e: math.hypot(rr,h-e)
    mis=(d(h_hi,r,ear)-d(h_lo,r,ear))-(d(h_hi,ref_r,ref_ear)-d(h_lo,ref_r,ref_ear))
    ph=2*math.pi*f*mis/c
    return 20*math.log10(abs(0.5+0.5*complex(math.cos(ph),math.sin(ph))))
out={}
# K3: 12in pair centre 1.20 m, coax centre 1.61 m, xo 400 Hz.  K7/K1-type 2-way: woofer 1.20, HF 1.55, xo 1000. K2: mid horn 1.45 / CD 1.75 at 1 kHz
cases={'K3 coax 3-way (xo 400 Hz, 0.41 m)':(1.20,1.61,400),'2-way 12in+horn (xo 1 kHz, 0.35 m)':(1.20,1.55,1000),'K2 stacked mid horn/CD (xo 1 kHz, 0.30 m)':(1.45,1.75,1000)}
for k,(a,b,f) in cases.items():
    out[k]={'lying_1.5m':round(vsum(a,b,f,1.5,0.3),1),'seated_1.5m':round(vsum(a,b,f,1.5,0.9),1),'lying_3m':round(vsum(a,b,f,3.0,0.3),1),'standing_5m':round(vsum(a,b,f,5.0,1.6),1)}
# horizontal: two 12in side by side, 0.33 m c-c, at +-41 deg
for f in (200,300,400,700,1000):
    ph=2*math.pi*f*0.33*math.sin(math.radians(41))/c
    out.setdefault('pair_12in_side_by_side_at_41deg_dB',{})[f]=round(20*math.log10(abs(math.cos(ph/2))+1e-9),1)
# hiss: SPL_hiss(1 m) = SPL at DSP full scale - chain DR ; full scale set at driver limiter (MF DCX464 4x110 W @8 ohm)
S=111.1; Vlim=2*math.sqrt(110*8); Vneed=22.0
for label,V in (('fullscale=thermal limiter 59 V',Vlim),('fullscale=1.5x club need 33 V',1.5*Vneed)):
    spl_fs=S+20*math.log10(V/2.83)
    out.setdefault('hiss_1p5m_per_section_dBSPL',{})[label]={str(dr):round(spl_fs-dr-3.5,1) for dr in (105,110,115,120)}
# historian chain: DSP -90 dBu + 32 dB amp gain -> -58 dBu at amp out, pad 9 dB
vn=0.775*10**((-58-9)/20); out['historian_chain_with_9dB_pad_1p5m']=round(S+20*math.log10(vn/2.83)-3.5,1)
# weight
panels=2*(1.0*0.70+1.0*0.72+0.70*0.72)*0.018*680
out['top_weight_kg']={'panels_18mm_birch_680kgm3':round(panels,1),'bracing_baffle_allow':10,'2x12NW100_DS':16.4,'DCX464_DS':3.64,'ME464_DS':4.8,
  'total':round(panels+10+16.4+3.64+4.8,1)}
json.dump(out,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/reviewer/checks.json','w'),indent=1)
print(json.dumps(out,indent=1))
