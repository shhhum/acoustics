"""Extras: notch table, vertical angle span, ceiling-hit share, kick-region coherent response vs frequency,
LR4 leakage numbers, DI / mouth-control table, and maps.json for the report heat-map.  All COMPUTED."""
import json, numpy as np, model as m

OUT = {}
c = m.C
# ---- 1. floor / ceiling first-notch table (omni point source, hard floor in phase) ----
amp_f, amp_c = np.sqrt(m.R_FLOOR), np.sqrt(m.R_CEIL)
tab = []
for hs in (0.45, 0.9, 1.3, 1.4, 1.6, 1.8):
    for he in m.EARS:
        for d in (2.0, 3.5, 5.0):
            rd = np.hypot(d, hs - he); rf = np.hypot(d, hs + he); rc = np.hypot(d, 2 * m.H - hs - he)
            ff = c / (2 * (rf - rd)); fcl = c / (2 * (rc - rd))
            tab.append(dict(hs=hs, he=he, d=d, floor_f1=round(ff), floor_f2=round(3 * ff),
                            floor_depth_db=round(20 * np.log10(1 - amp_f * rd / rf), 1),
                            ceil_f1=round(fcl), ceil_depth_db=round(20 * np.log10(1 - amp_c * rd / rc), 1)))
OUT['notch_table'] = tab
print('hs  he   d | floor f1 f2 depth | ceil f1 depth')
for t in tab:
    if t['d'] in (2.0, 3.5, 5.0):
        print(f"{t['hs']:.2f} {t['he']:.1f} {t['d']:.1f} | {t['floor_f1']:5d} {t['floor_f2']:5d} {t['floor_depth_db']:6.1f} | {t['ceil_f1']:5d} {t['ceil_depth_db']:6.1f}")

# ---- 2. vertical angle span of the listening area seen from a front-corner source ----
span = {}
for hs in (1.4, 1.6, 1.8):
    s = m.Source('FL', hs, '90x60')
    for he in m.EARS:
        rec = m.grid(he)[m.LA]; dh = np.hypot(rec[:, 0] - s.pos[0], rec[:, 1] - s.pos[1])
        el = np.degrees(np.arctan2(he - hs, dh))
        span[f'{hs}_{he}'] = [float(np.min(el)), float(np.percentile(el, 50)), float(np.max(el))]
OUT['elevation_span_deg_min_med_max'] = span
print('elevation span', {k: [round(x, 1) for x in v] for k, v in span.items()})
s = m.Source('FL', 1.6, '90x60'); rec = m.grid(1.6)[m.LA]
az = np.degrees(np.arctan2(rec[:, 1] - s.pos[1], rec[:, 0] - s.pos[0]) - s.az0)
OUT['azimuth_span_deg_FL'] = [float(az.min()), float(az.max())]
print('azimuth span re aim (FL):', OUT['azimuth_span_deg_FL'])

# ---- 3. ceiling-hit share and DI / control frequencies per pattern ----
cs = {}
for pat in m.PATTERNS:
    src = m.layout('2pt', 1.6, pat, -10.0)
    Ec = np.zeros(m.XX.size); Ed = np.zeros(m.XX.size)
    rec = m.grid(1.6)
    for s in src:
        for (r, az, el, re), (lat, vert) in zip(m.path_set(s, rec), [(a, b) for a in m.LAT for b in m.VERT]):
            e = np.tensordot(m.WBB, np.array([10 ** (m.att_db(pat, f, az, el) / 10) / r ** 2 for f in m.BANDS]), axes=1)
            if lat is None and vert[2] is None: Ed += e
            if lat is None and vert[2] == 'c': Ec += e / m.R_CEIL   # energy incident on the ceiling plane (before loss)
    cs[pat] = dict(ceiling_incident_re_direct_db=float(10 * np.log10(np.mean(Ec[m.LA]) / np.mean(Ed[m.LA]))),
                   DI=[round(m.directivity_index(pat, f), 1) for f in m.BANDS],
                   bw=[list(map(round, m.beamwidths(pat, f))) for f in m.BANDS])
    print(pat, cs[pat])
OUT['pattern_props'] = cs
OUT['horn_control_freq_Hz'] = {f'{h}deg_mouth{w}m': round(25300 / (h * w)) for h in (40, 60, 90) for w in (0.3, 0.4, 0.6, 0.78)}
print(OUT['horn_control_freq_Hz'])

# ---- 4. kick region: coherent narrow-band spatial std (pooled 3 ear heights, LA) vs frequency ----
fs = 63 * 2 ** (np.arange(0, 3 * 24 + 1) / 24)    # 63-504 Hz, 1/24 oct
recs = np.concatenate([m.grid(z)[m.LA] for z in m.EARS])
def spatial(src):
    st = []; mn = []
    for f in fs:
        L = 20 * np.log10(np.abs(m.coherent_p(src, recs, f)))
        st.append(float(np.std(L))); mn.append(float(10 * np.log10(np.mean(10 ** (L / 10)))))
    return st, mn
kick = {}
for h in (0.45, 1.3, 1.6, 1.8):
    kick[f'single_FL_h{h}'] = spatial([m.Source('FL', h, '90x60', 0.0)])
for nm, src in (('2pt_corr_h1.4', m.layout('2pt', 1.4, '90x60', 0.0)),
                ('4pt_mono_h1.4', m.layout('4pt', 1.4, '90x60', 0.0)),
                ('4pt_fill_g-6_d5_h1.4', m.layout('4pt', 1.4, '90x60', 0.0, -6, 5)),
                ('4pt_fill_g-10_d10_h1.4', m.layout('4pt', 1.4, '90x60', 0.0, -10, 10))):
    kick[nm] = spatial(src)
OUT['kick_freqs'] = [float(f) for f in fs]
OUT['kick_std_db'] = {k: v[0] for k, v in kick.items()}
OUT['kick_mean_db'] = {k: v[1] for k, v in kick.items()}
for k, (st, mn) in kick.items():
    sel = lambda lo, hi: np.mean([x for f, x in zip(fs, st) if lo <= f <= hi])
    print(f"{k:26s} spatial std mean 80-125: {sel(80,125):.2f}  125-200: {sel(125,200):.2f}  200-300: {sel(200,300):.2f}  300-500: {sel(300,500):.2f}")

# ---- 5. LR4 numbers for sub/top crossover ----
lr = {}
for fc in (80, 90, 100, 120):
    lp = lambda f: 10 * np.log10(1 / (1 + (f / fc) ** 4) ** 1)  # |LR4|^2 = 1/(1+(f/fc)^4)^... see note
    # LR4 = squared BW2: |H_LP|^2 = (1/(1+(f/fc)^4))^2 -> dB = 20 log10(1/(1+(f/fc)^4))
    lpdb = lambda f: 20 * np.log10(1 / (1 + (f / fc) ** 4))
    hpdb = lambda f: 20 * np.log10((f / fc) ** 4 / (1 + (f / fc) ** 4))
    lr[fc] = dict(sub_LP_at_150=round(lpdb(150), 1), sub_LP_at_200=round(lpdb(200), 1),
                  top_HP_at_45=round(hpdb(45), 1), top_HP_at_60=round(hpdb(60), 1))
OUT['LR4'] = lr
print('LR4', lr)
json.dump(OUT, open('extras.json', 'w'), indent=1)

# ---- 6. maps.json (recommended: 90x60, hs 1.6 m, tilt -10 deg; ear 1.6 m) ----
PAT, HS, TILT = '90x60', 1.6, -10.0
rec = m.grid(1.6)
def rel(L):
    Lr = L - 10 * np.log10(np.mean(10 ** (L / 10)))
    return np.round(Lr.reshape(29, 31), 1).tolist()
maps = {}
for k in ('2pt', '4pt'):
    src = m.layout(k, HS, PAT, TILT)
    E = m.band_energy(src, rec)
    maps[f'{k}_broad'] = rel(m.bbA(E))
    maps[f'{k}_4k'] = rel(m.db(E[5]))
    maps[f'{k}_250_coherent'] = rel(20 * np.log10(np.abs(m.coherent_p(src, rec, 250.0))))
    T = []; L = []
    for s in src:
        L.append(m.bbA(m.band_energy([s], rec, direct_only=True))); T.append(np.linalg.norm(rec - s.pos, axis=1) / c * 1000 + s.tau * 1000)
    T = np.array(T); L = np.array(L); ok = L >= L.max(0) - 10
    ds = np.nanmax(np.where(ok, T, np.nan), 0) - np.nanmin(np.where(ok, T, np.nan), 0)
    maps[f'{k}_delay_ms'] = np.round(ds.reshape(29, 31), 1).tolist()
doc = {"x0": 0.1, "y0": 0.1, "dx": 0.2, "nx": 31, "ny": 29,
       "note": "dB re the floor-average of the same map; ear height 1.6 m; best recommended pattern; rows are y (depth from front wall) ascending, each row lists x ascending",
       "maps": {k: maps[k] for k in ["2pt_broad", "4pt_broad", "2pt_4k", "4pt_4k", "2pt_250_coherent", "4pt_250_coherent", "2pt_delay_ms", "4pt_delay_ms"]}}
json.dump(doc, open('maps.json', 'w'), separators=(',', ':'))
for k, v in doc['maps'].items():
    a = np.array(v); print(k, a.shape, float(a.min()), float(a.max()))
