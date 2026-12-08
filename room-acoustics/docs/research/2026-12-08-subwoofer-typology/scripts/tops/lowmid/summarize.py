"""Consolidated, chart-ready summary of the low-mid / mid study (computed from 00 Simulator curves).

Layout targets (computed by point_count_requirement.py, incoherent sum, worst seat):
  per-top level at 3 m: 2-point 120.1 dB, 4-point 113.8 dB (for 118 dB system at every seat).
Boundary allowance G: 6 dB <=150 Hz, 3 dB >=250 Hz (log-interpolated).  Sim = half space, 1 m.
Peak convention: amplifier/driver may deliver 4x AES power on peaks (V <= 2*Vth, +6 dB) -- a
common pro-audio rating convention (from memory, not a datasheet value for these exact parts).
Excursion window: f >= 0.6*fc (below that the LR4 HP plus sub band carry the content).
"""
import json, math, cmath
c = 343.0
def G(f):
    if f <= 150: return 6.0
    if f >= 250: return 3.0
    return 6.0 - 3.0*math.log(f/150)/math.log(250/150)
def Lreq(f, T): return T + 20*math.log10(3) + 6.02 - G(f)
def hp(f, fc):
    s = 1j*f/fc; b = s*s/(s*s+math.sqrt(2)*s+1); return abs(b*b)

def load(path):
    out = {}
    for res in json.load(open(path))['results']:
        r = res['result']; out[res['enclosureName']] = (r['config'], [p for p in r['frequencyResponse'] if p.get('spl') is not None])
    return out

runs = {}
for p in ('run1_lowmid_curves.json', 'run3_coax_curves.json', 'run2_mid_curves.json'):
    runs.update(load(p))

def demand(cfg, fr, fc, fu, T):
    drv = cfg['driver']; n = cfg.get('driverCount', 1)
    Vth = math.sqrt(drv['Pe']*drv['Znom'])
    Vw = 0; xw = 0; fV = fx = None; Pw = 0
    for p in fr:
        f = p['frequency']
        if f < 0.6*fc or f > fu: continue
        Vn = 2.83*10**((Lreq(f, T) + 20*math.log10(hp(f, fc)) - p['spl'])/20)
        x = p['excursion']*Vn/2.83
        if f >= 0.8*fc and Vn > Vw: Vw, fV, Pw = Vn, f, Vn**2/p['impedance']
        if x > xw: xw, fx = x, f
    return dict(V=round(Vw, 1), f_V=round(fV), P_W_total=round(Pw), P_W_per_driver=round(Pw/n),
                V_margin_dB_peak=round(20*math.log10(2*Vth/Vw), 1),
                V_margin_dB_AES=round(20*math.log10(Vth/Vw), 1),
                x_mm=round(xw*1000, 2), f_x=round(fx), X_margin_dB=round(20*math.log10(drv['Xmax']/xw), 1))

lowmid = []
for name, (cfg, fr) in runs.items():
    if name.startswith('M'): continue
    drv = cfg['driver']
    band = [p['spl'] for p in fr if 100 <= p['frequency'] <= 500]
    row = dict(name=name, sens_2p83V_100_500=round(sum(band)/len(band), 1))
    pv = {}
    for fc in (80, 100, 120):
        for lay, T in (('2pt', 120.1), ('4pt', 113.8)):
            for mode, fu in (('3way', 400), ('2way', 1000)):
                row[f'{lay}_{mode}_fc{fc}'] = demand(cfg, fr, fc, fu, T)
        # port velocity at fc for 2-point demand
        p = min(fr, key=lambda q: abs(q['frequency']-fc))
        if 'portVelocity' in p:
            Vn = 2.83*10**((Lreq(fc, 120.1) + 20*math.log10(hp(fc, fc)) - p['spl'])/20)
            pv[str(fc)] = round(p['portVelocity']*Vn/2.83, 1)
    row['port_velocity_at_fc_2pt_ms'] = pv
    row['spl_curve'] = [[round(p['frequency'], 1), round(p['spl'], 2)] for p in fr if 40 <= p['frequency'] <= 1600]
    lowmid.append(row)

mids = []
for name, (cfg, fr) in runs.items():
    if not name.startswith('M'): continue
    band = [p['spl'] for p in fr if 400 <= p['frequency'] <= 1000]
    row = dict(name=name, sens_2p83V_400_1000=round(sum(band)/len(band), 1))
    for fc in (250, 300, 400):
        for lay, T in (('2pt', 120.1), ('4pt', 113.8)):
            for fu in (1000, 1200):
                row[f'{lay}_fc{fc}_fu{fu}'] = demand(cfg, fr, fc, fu, T)
    row['spl_curve'] = [[round(p['frequency'], 1), round(p['spl'], 2)] for p in fr if 100 <= p['frequency'] <= 3000]
    mids.append(row)

# beaming: rigid piston in infinite baffle, -6 dB when 2J1(v)/v = 0.5 -> v = 2.215
beam = []
for label, sd in (('6.5in', 0.0132), ('8in', 0.022), ('10in', 0.032), ('12in', 0.0522), ('15in', 0.0855)):
    a = math.sqrt(sd/math.pi)
    row = dict(size=label, a_m=round(a, 3), ka1_Hz=round(c/(2*math.pi*a)), ka2_Hz=round(2*c/(2*math.pi*a)))
    for f in (300, 500, 800, 1000, 1200, 1500):
        ka = 2*math.pi*f*a/c
        row[f'bw6_{f}'] = 180 if ka <= 2.215 else round(2*math.degrees(math.asin(2.215/ka)))
    beam.append(row)

# Keele: pattern control limit of a horn mouth W (m) for coverage theta (deg): f = 25e3/(W*theta)
keele = [dict(W_m=W, **{f'theta{t}': round(25000/(W*t)) for t in (60, 75, 90)}) for W in (0.30, 0.40, 0.50, 0.60)]

# Doppler FM (computed): beta = 2 pi f2 x / c ; each first-order sideband ~ 20log10(beta/2)
def dop(f2, x): b = 2*math.pi*f2*x/c; return dict(beta=round(b, 4), sideband_dB=round(20*math.log10(b/2), 1), approx_pct=round(100*b/math.sqrt(2), 2))
doppler = {
    '2way_12in_kick_x5mm_vocal1k': dop(1000, 0.005),
    '2way_15in_kick_x4mm_vocal1k': dop(1000, 0.004),
    '3way_lowmid_x5mm_f300': dop(300, 0.005),
    '3way_mid_horn_x0.6mm_f1k': dop(1000, 0.0006),
}
json.dump(dict(lowmid=lowmid, mids=mids, beam=beam, keele=keele, doppler=doppler), open('summary.json', 'w'), indent=1)

# print compact tables
print('LOW-MID  margins at fc=100 Hz (dB, +ve = OK).  V margin uses peak convention (2xVth).')
print(f"{'name':40s} sens  | 2pt-3way Vm Xm | 2pt-2way Vm | 4pt-3way Vm Xm | 4pt-2way Vm | port m/s@fc(2pt)")
for r in lowmid:
    a, b, cc, d = r['2pt_3way_fc100'], r['2pt_2way_fc100'], r['4pt_3way_fc100'], r['4pt_2way_fc100']
    print(f"{r['name']:40s} {r['sens_2p83V_100_500']:5} | {a['V_margin_dB_peak']:6} {a['X_margin_dB']:5} | {b['V_margin_dB_peak']:6} | {cc['V_margin_dB_peak']:6} {cc['X_margin_dB']:5} | {d['V_margin_dB_peak']:6} | {r['port_velocity_at_fc_2pt_ms']}")
print('\nfc=80 Hz X margins (3-way, 2pt / 4pt):')
for r in lowmid:
    print(f"  {r['name']:40s} {r['2pt_3way_fc80']['X_margin_dB']:6} {r['4pt_3way_fc80']['X_margin_dB']:6}  (x {r['2pt_3way_fc80']['x_mm']} mm @ {r['2pt_3way_fc80']['f_x']} Hz)   fc120: {r['2pt_3way_fc120']['X_margin_dB']} / {r['4pt_3way_fc120']['X_margin_dB']}")
print('\nMIDS margins fc=300 Hz, fu=1000 / 1200 (dB, peak convention):')
for r in mids:
    print(f"  {r['name']:40s} sens {r['sens_2p83V_400_1000']:5} | 2pt V {r['2pt_fc300_fu1000']['V_margin_dB_peak']:6} / {r['2pt_fc300_fu1200']['V_margin_dB_peak']:6} X {r['2pt_fc300_fu1000']['X_margin_dB']:5} | 4pt V {r['4pt_fc300_fu1000']['V_margin_dB_peak']:6} / {r['4pt_fc300_fu1200']['V_margin_dB_peak']:6} X {r['4pt_fc300_fu1000']['X_margin_dB']:5} | fc250 2pt X {r['2pt_fc250_fu1000']['X_margin_dB']}  P/drv 2pt {r['2pt_fc300_fu1000']['P_W_per_driver']} W")
print('\nBEAM', json.dumps(beam, indent=0))
print('KEELE', keele)
print('DOPPLER', doppler)
