"""Post-process 00 Simulator curve results for the sound-room low-mid candidates.

Inputs: run JSON (resultProfile=curve) saved from get_simulation_results.
All sim results: half space (2pi), 1 m, drive set to 2.83 V (verified as I x |Z|).

Room/target model (computed, assumptions stated in report):
  target: 118 dB peak (sine-equivalent) at 3 m per top
  real SPL at 3 m = free-field 1 m - 9.54 + G ; sim(half space) = free + 6.02
  => required sim(1 m, half space) = 118 + 9.54 + 6.02 - G(f)
  G(f) = 6 dB for f <= 150 Hz (floor + partially reflective corner walls, |R|^2 0.4-0.6)
       = 3 dB for f >= 250 Hz (floor reflection power-sum only; walls ~anechoic)
       linear in log f between.
Crossover: LR4 (24 dB/oct) high-pass at fc applied to the top; system EQ'd flat to
the target inside the passband.  Voltage needed V(f) = 2.83*10^((Lreq+HP_dB-SPL283)/20).
Thermal ceiling (voltage rule): Vth = sqrt(Pe_AES * Znom) per driver (parallel pair: same V).
"""
import json, math, sys, cmath

RUN = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
d = json.load(open(RUN))

def G(f):
    if f <= 150: return 6.0
    if f >= 250: return 3.0
    return 6.0 - 3.0 * math.log(f/150)/math.log(250/150)

def Lreq(f):
    return 118 + 20*math.log10(3) + 6.02 - G(f)

def lr4_hp(f, fc):
    s = 1j*f/fc
    bw2 = s*s/(s*s + math.sqrt(2)*s + 1)
    return bw2*bw2

def lr4_lp(f, fc):
    s = 1j*f/fc
    bw2 = 1/(s*s + math.sqrt(2)*s + 1)
    return bw2*bw2

def interp(fr, f, key):
    fs = [p['frequency'] for p in fr]
    for i in range(len(fs)-1):
        if fs[i] <= f <= fs[i+1]:
            t = math.log(f/fs[i])/math.log(fs[i+1]/fs[i])
            a, b = fr[i][key], fr[i+1][key]
            if a is None or b is None: return None
            return a + t*(b-a)
    return None

def lr4_gd_ms(f, fc):
    # group delay of LR4 allpass sum (HP+LP) by numerical phase derivative
    h = 1e-3*f
    p1 = cmath.phase(lr4_hp(f-h, fc) + lr4_lp(f-h, fc))
    p2 = cmath.phase(lr4_hp(f+h, fc) + lr4_lp(f+h, fc))
    dp = p2 - p1
    while dp > math.pi: dp -= 2*math.pi
    while dp < -math.pi: dp += 2*math.pi
    return -dp/(2*math.pi*2*h)*1000

rows = []
for res in d['results']:
    name = res['enclosureName']
    r = res['result']
    cfg = r['config']
    drv = cfg['driver']
    n = cfg.get('driverCount', 1)
    znom_sys = drv['Znom']/n  # parallel
    pe = drv['Pe']
    xmax = drv['Xmax']
    fr = [p for p in r['frequencyResponse'] if p.get('spl') is not None]
    # verify drive voltage at 200 Hz
    p200 = min(fr, key=lambda p: abs(p['frequency']-200))
    V = p200['currentDraw']*p200['impedance']
    # sensitivity: mean SPL 100-500 Hz (log-spaced points) at 2.83 V
    band = [p['spl'] for p in fr if 100 <= p['frequency'] <= 500]
    sens283 = sum(band)/len(band)
    band2 = [p['spl'] for p in fr if 150 <= p['frequency'] <= 1000]
    sens283_hi = sum(band2)/len(band2)
    sens1w = sens283 - 10*math.log10((2.83**2/znom_sys))
    # -3 dB / -6 dB points relative to sens283 (low side)
    def low_corner(db):
        for p in sorted(fr, key=lambda p: -p['frequency']):
            if p['frequency'] < 300 and p['spl'] < sens283 - db:
                return round(p['frequency'], 1)
        return None
    def high_corner(db):
        for p in fr:
            if p['frequency'] > 300 and p['spl'] < sens283 - db:
                return round(p['frequency'], 0)
        return None
    resp = {str(f): round(interp(fr, f, 'spl'), 1) for f in [60, 80, 100, 120, 150, 200, 300, 500, 700, 1000, 1500]}
    Vth = math.sqrt(pe*drv['Znom'])  # per-driver voltage ceiling (parallel pair same)
    out = dict(name=name, model=drv['model'], n=n, Vcheck=round(V, 3), sens283=round(sens283, 1),
               sens283_150_1k=round(sens283_hi, 1), sens1w=round(sens1w, 1),
               f_minus3=low_corner(3), f_minus6=low_corner(6), f_hi_minus3=high_corner(3), f_hi_minus6=high_corner(6),
               resp=resp, Vth=round(Vth, 1))
    # max SPL (sim units: half space 1 m) per frequency: min of Xmax and voltage ceiling
    msp = {}
    for f in [80, 100, 120, 150, 200, 300, 500, 1000]:
        spl = interp(fr, f, 'spl'); x = interp(fr, f, 'excursion')
        lx = spl + 20*math.log10(xmax/x)
        lv = spl + 20*math.log10(Vth/2.83)
        msp[str(f)] = dict(xmax_lim=round(lx, 1), volt_lim=round(lv, 1), limit=round(min(lx, lv), 1),
                           by='Xmax' if lx < lv else 'thermal',
                           room3m=round(min(lx, lv) - 9.54 - 6.02 + G(f), 1))
    out['maxspl'] = msp
    # per crossover: voltage and excursion needed for flat target
    xo = {}
    for fc in [80, 100, 120]:
        worstx = 0; worstV = 0; fworstx = None; fworstV = None; xat = {}
        band_V = {}
        for p in fr:
            f = p['frequency']
            if f < 0.4*fc or f > 1500: continue
            hp_ = abs(lr4_hp(f, fc))
            Vn_ = 2.83*10**((Lreq(f) + 20*math.log10(hp_) - p['spl'])/20)
            for fu in (400, 1000):
                if 0.8*fc <= f <= fu and Vn_ > band_V.get(fu, (0,))[0]:
                    band_V[fu] = (Vn_, f, Vn_**2/p['impedance'])
            hp = abs(lr4_hp(f, fc))
            need_db = Lreq(f) + 20*math.log10(hp) - p['spl']
            Vn = 2.83*10**(need_db/20)
            x = p['excursion']*Vn/2.83
            if f >= 0.8*fc and Vn > worstV: worstV, fworstV = Vn, f
            if x > worstx: worstx, fworstx = x, f
        for f in [fc]:
            hp = abs(lr4_hp(f, fc))
            spl = interp(fr, f, 'spl'); x = interp(fr, f, 'excursion')
            Vn = 2.83*10**((Lreq(f) + 20*math.log10(hp) - spl)/20)
            pv = interp(fr, f, 'portVelocity') if 'portVelocity' in fr[0] else None
            gd = interp(fr, f, 'groupDelay')
            xat = dict(V=round(Vn, 1), x_mm=round(x*Vn/2.83*1000, 2), x_over_xmax=round(x*Vn/2.83/xmax, 2),
                       port_ms=(round(pv*Vn/2.83, 1) if pv is not None else None),
                       box_gd_ms=round(gd, 2) if gd is not None else None,
                       lr4_sum_gd_ms=round(lr4_gd_ms(f, fc), 2))
        # power at worst voltage, using |Z| at that frequency: P = V^2/|Z|  (per system), avg at 12 dB crest
        pw = None
        for p in fr:
            if p['frequency'] == fworstV:
                pw = worstV**2/p['impedance']
        xo[str(fc)] = dict(at_fc=xat, max_x_mm=round(worstx*1000, 2), max_x_f=round(fworstx, 1),
                           max_x_over_xmax=round(worstx/xmax, 2), max_V=round(worstV, 1), max_V_f=round(fworstV, 1),
                           V_over_Vth=round(worstV/Vth, 2), P_peak_W_system=round(pw, 0) if pw else None,
                           P_avg_W_12dBcrest=round(pw/10**1.2, 0) if pw else None,
                           band={str(fu): dict(V=round(v[0],1), f=round(v[1],1), V_over_Vth=round(v[0]/Vth,2), P_W=round(v[2])) for fu, v in band_V.items()})
    out['xo'] = xo
    rows.append(out)

if OUT:
    json.dump(rows, open(OUT, 'w'), indent=1)
for o in rows:
    print(f"\n== {o['name']} ({o['n']}x{o['model']}) Vcheck={o['Vcheck']}V  sens@2.83V(100-500)={o['sens283']} (150-1k {o['sens283_150_1k']})  1W={o['sens1w']}  -3dB low {o['f_minus3']} -6dB {o['f_minus6']}  hi -3 {o['f_hi_minus3']} -6 {o['f_hi_minus6']}  Vth={o['Vth']}")
    print('  resp', o['resp'])
    print('  maxSPL(sim hs1m)/room3m', {k: (v['limit'], v['by'][0], v['room3m']) for k, v in o['maxspl'].items()})
    print('  Xmax-lim room3m', {k: round(v['xmax_lim']-9.54-6.02+G(int(k)),1) for k, v in o['maxspl'].items()}, ' AES-V-lim room3m', {k: round(v['volt_lim']-9.54-6.02+G(int(k)),1) for k, v in o['maxspl'].items()})
    for fc, v in o['xo'].items():
        print(f"  fc{fc} band V:", v['band'])
        print(f"  fc{fc}: at fc {v['at_fc']} | max x {v['max_x_mm']}mm @{v['max_x_f']} ({v['max_x_over_xmax']}xXmax) | max V {v['max_V']} @{v['max_V_f']} ({v['V_over_Vth']}xVth) P {v['P_peak_W_system']}W pk/{v['P_avg_W_12dBcrest']}W avg")
