"""Post-process 00 Simulator midrange curves (half space, 1 m, 2.83 V verified as I x |Z|).
Requirement (computed): 118 dB at 3 m per top, G = 3 dB above 250 Hz (floor only) ->
sim(half-space 1 m) target 130.5 dB (2-point case); 4-point case per-top 113.8 dB at 3 m -> 126.3 dB.
LR4 high-pass at fc in {250, 300, 400} Hz, flat target in passband up to fu = 1500 Hz.
Thermal: AES voltage ceiling Vth = sqrt(Pe*Znom); 'peak' convention +6 dB (4x AES) reported separately.
Beaming: ka = 1 at f = c/(2 pi a), a = sqrt(Sd/pi); ka = 2 at twice that.
Keele pattern control: f_pc = 25,000 / (W[m] * theta[deg])  (equivalently 1e6/(W[in]*theta)).
"""
import json, math, sys
FU = float(sys.argv[3]) if len(sys.argv) > 3 else 1500
d = json.load(open(sys.argv[1]))
c = 343.0
def lr4_hp(f, fc):
    s = 1j*f/fc; b = s*s/(s*s+math.sqrt(2)*s+1); return b*b
rows = []
for res in d['results']:
    r = res['result']; drv = r['config']['driver']; name = res['enclosureName']
    fr = [p for p in r['frequencyResponse'] if p.get('spl') is not None]
    p = min(fr, key=lambda p: abs(p['frequency']-500)); V = p['currentDraw']*p['impedance']
    def avg(lo, hi):
        b = [q['spl'] for q in fr if lo <= q['frequency'] <= hi]; return sum(b)/len(b)
    s = avg(400, 1500)
    a = math.sqrt(drv['Sd']/math.pi)
    Vth = math.sqrt(drv['Pe']*drv['Znom'])
    o = dict(name=name, model=drv['model'], Vcheck=round(V, 3), sens_400_1500=round(s, 1), sens_250_500=round(avg(250, 500), 1),
             sens_1k_2k=round(avg(1000, 2000), 1), ka1=round(c/(2*math.pi*a)), ka2=round(2*c/(2*math.pi*a)),
             datasheet_fhigh=drv.get('frequencyHigh'), Vth=round(Vth, 1))
    low = [q for q in fr if q['frequency'] < 600]
    o['f_minus3'] = next((round(q['frequency']) for q in sorted(low, key=lambda q: -q['frequency']) if q['spl'] < s-3), None)
    o['f_minus6'] = next((round(q['frequency']) for q in sorted(low, key=lambda q: -q['frequency']) if q['spl'] < s-6), None)
    o['resp'] = {str(round(q['frequency'])): round(q['spl'], 1) for q in fr if any(abs(q['frequency']-t)/t < 0.025 for t in (150, 200, 250, 300, 400, 500, 700, 1000, 1500, 2000, 2500))}
    # max SPL at AES voltage (sim units) and Xmax
    o['maxspl_AES_400_1500'] = round(s + 20*math.log10(Vth/2.83), 1)
    xo = {}
    for fc in (250, 300, 400):
        for tgt_name, tgt in (('2pt', 130.5), ('4pt', 126.3)):
            worstV = 0; worstx = 0; fV = fx = None
            for q in fr:
                f = q['frequency']
                if f < 0.5*fc or f > FU: continue
                Vn = 2.83*10**((tgt + 20*math.log10(abs(lr4_hp(f, fc))) - q['spl'])/20)
                x = q['excursion']*Vn/2.83
                if f >= 0.8*fc and Vn > worstV: worstV, fV, PV = Vn, f, Vn**2/q['impedance']
                if x > worstx: worstx, fx = x, f
            xo[f'{fc}_{tgt_name}'] = dict(maxV=round(worstV, 1), fV=round(fV), V_over_Vth=round(worstV/Vth, 2), P_W=round(PV),
                                          max_x_mm=round(worstx*1000, 2), fx=round(fx), x_over_xmax=round(worstx/drv['Xmax'], 2))
    o['xo'] = xo
    rows.append(o)
json.dump(rows, open(sys.argv[2], 'w'), indent=1)
for o in rows:
    print('\n==', o['name'], {k: v for k, v in o.items() if k not in ('xo', 'resp', 'name')})
    print('  resp', o['resp'])
    for k, v in o['xo'].items(): print('  ', k, v)
print('\nKeele pattern-control limit f = 25000/(W*theta):')
for W in (0.3, 0.45, 0.6):
    print('  W=%.2f m:' % W, {th: round(25000/(W*th)) for th in (60, 75, 90)})
