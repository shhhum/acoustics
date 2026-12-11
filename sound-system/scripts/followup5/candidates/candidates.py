"""Horn market survey for the DCX464 top: candidate table + screening calculations.

Role: market survey / driver-horn compatibility (report 34). Nothing here is measured.
Tags used in the data: DS = maker datasheet / product page, RT = retailer listing, FORUM = forum post seen
only as a search-result excerpt, PRESS = trade-press test, M = from memory (unverified), E = estimate.
Everything this script prints or writes is [C] computed from those inputs.

Run:  PYTHONDONTWRITEBYTECODE=1 python3 candidates.py   (writes candidates.json, results.json, chart_data.json)

Controls run first (script aborts if they fail):
  1. Keele pattern-control frequencies must equal scripts/tops/hf/hf_results.json (report 20) for 4 horns.
  2. Crossover-null formula must give 72.3 deg for 400 Hz / 0.45 m (scripts/tops/hf/lobing_results.json).
  3. Coverage model (scripts/tops/coverage/model.py, imported unmodified) must reproduce sweep.json rows
     for 90x60 and 60x40, source 1.6 m, tilt -10, 2-point.
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tops', 'coverage'))
import model as M  # noqa: E402  (existing file, not modified)

C = 343.0
K_KEELE = 25000.0          # deg*m*Hz, same constant as tops/hf/hf_calcs.py (report 20) [M in that report]

# ----------------------------------------------------------------------------------------------- box
BOX_W, BOX_H, BOX_D = 0.70, 0.58, 0.72     # upper (horn) box, external, from README Addendum 4
PANEL = 0.018
IN_W, IN_H = BOX_W - 2 * PANEL, BOX_H - 2 * PANEL          # 0.664 x 0.544 m clear opening
DRIVER_DEPTH = 0.078                                         # DCX464 depth [DS]
MAX_HORN_DEPTH = BOX_D - PANEL - DRIVER_DEPTH - 0.02        # 0.604 m
ADAPTER_DEPTH_2IN = 0.05   # [E] 1.4"->2" conical adapter length
WOOFER_CTC = 0.33          # [E] centre spacing of the two 12NW100 side by side in a 0.70 m box
D_VERT_BASE = 0.20         # [E] 12" centre to underside of horn mouth; gives 0.4525 m for ME464 (report 20 used 0.45)
XO_NOW = 400.0
DCX464_EUR = 459.0         # [RT] Sonovente ex VAT (report 20)
ADAPTER_EUR = 40.0         # [E]
USD_PER_EUR = 1.10         # [E]

# ----------------------------------------------------------------------------------------------- data
# dims mm: W, H, D.  cutoff = maker's "cutoff"/"loads to";  rec_xo = maker's recommended minimum crossover.
# xo_basis: how xo_est (lowest crossover I would plan for with the DCX464) was chosen.
CAND = [
 dict(id='ME464', name='B&C ME464', throat=1.4, cov=(80, 60), cov_alt=(70, 55), dims=(575, 505, 460),
      cutoff=300, rec_xo=None, xo_est=400, xo_basis='B&C: loads to 300 Hz; trade-press test of DCX354 on it: output to ~350 Hz',
      kg=4.8, material='polyurethane', price_eur=506, price_note='EUR 506 ex VAT Sonovente [RT]; USD 780 Parts Express [RT]; ~EUR 428-466 blue-music (qty) [RT]',
      polar='colour maps (H and V) in datasheet, measured with DCX464; no beamwidth table or CLF/GLL found',
      status='current', group='baseline',
      src=['https://www.bcspeakers.com/en/products/horn/1-4/0/ME464', 'https://marketing.bcspeakers.com/ME464.pdf',
           'https://hifi-selbstbau.de/images/stories/chassis/BC_DCX464+SEOS30/ME464_Horn.pdf',
           'https://www.sonovente.com/en-gb/b-and-c-me464-p74367.html']),
 dict(id='HF950', name='RCF HF950', throat=1.4, cov=(90, 50), dims=(300, 300, 208),
      cutoff=400, rec_xo=None, xo_est=700, xo_basis='[E] maker says "loading down to 400 Hz" but mouth is 0.30 m; planned as 1.75 x cutoff',
      kg=None, material='structural polyurethane', price_eur=70, price_note='price not found; ~EUR 70 [M]',
      polar='datasheet polars', status='current', group='shortlist',
      src=['https://www.lautsprechershop.de/pdf/rcf/rcf_hf950.pdf', 'https://www.rcf.it/en/products/product-detail/hf950']),
 dict(id='XT1464', name='18 Sound XT1464', throat=1.4, cov=(60, 50), dims=(380, 304, 257),
      cutoff=500, rec_xo=800, xo_est=600, xo_basis='forum builders ran the DCX464 on it at 500-650 Hz [FORUM]; maker says usable >500 Hz, crossover >=800 Hz',
      kg=1.3, material='polyurethane', price_eur=82, price_note='EUR 82 Thomann guideline [RT]',
      polar='beamwidth, DI and polar maps in datasheet', status='current', group='shortlist',
      src=['https://en.toutlehautparleur.com/media/catalog/product/datasheet/eighteen_sound/XT1464.pdf', 'https://thomann.ae/eighteensound_xt_1464.htm']),
 dict(id='BMS2236', name='BMS 2236 (2" throat)', throat=2.0, cov=(60, 40), dims=(498, 348, 265),
      cutoff=400, rec_xo=None, xo_est=550, xo_basis='[E] 400 Hz cutoff [DS/RT], planned as ~1.4 x cutoff; no DCX464 data',
      kg=None, material='fibreglass', price_eur=150, price_note='price not found; ~EUR 150 [M]; Adam Hall shows an archive page as well as a shop page',
      polar='datasheet', status='check stock', group='shortlist',
      src=['https://www.adamhall.com/shop/en/diy-speakers/2236-bms2236', 'https://en.toutlehautparleur.com:443/horn-bms-2236-for-compression-driver-with-2-inch-exit.html']),
 dict(id='JBL2380A', name='JBL 2380A (2" throat)', throat=2.0, cov=(90, 40), dims=(445, 279, 236),
      cutoff=400, rec_xo=500, xo_est=600, xo_basis='JBL brochure: usable to 400 Hz, crossover >=500 Hz; [E] +adapter, diffraction-slot horn',
      kg=2.2, material='structural foam / fibreglass', price_eur=170, price_note='~USD 190 [M]; listed by Adorama [RT], price not captured',
      polar='full JBL polar set', status='current (old design, 1980s)', group='shortlist',
      src=['https://www.fullcompass.com/common/files/7942-2380ASpecsSheet.pdf', 'https://www.audio-database.com/JBL/unit/2380a.html', 'https://jblpro.com/en-US/products/2380a']),
 dict(id='LTH142', name='FaitalPRO LTH142', throat=1.4, cov=(60, 50), dims=(350, 240, 233),
      cutoff=500, rec_xo=800, xo_est=800, xo_basis='maker: range from 0.5 kHz, recommended crossover 0.8 kHz',
      kg=0.89, material='aluminium', price_eur=100, price_note='EUR 72 ex VAT Sonovente, EUR 100 Soundimports, USD 170 Parts Express [RT]',
      polar='datasheet', status='current', group='shortlist',
      src=['https://www.lautsprechershop.de/pdf/faital_pro/faital_pro_lth142.pdf', 'https://www.soundimports.eu/en/faitalpro-lth142.html']),
 dict(id='XR1496C', name='18 Sound XR1496C', throat=1.4, cov=(90, 60), dims=(270, 270, 180),
      cutoff=None, rec_xo=800, xo_est=900, xo_basis='maker: constant directivity down to 1.2 kHz; retailer: 0.8 kHz cutoff',
      kg=1.4, material='composite', price_eur=100, price_note='GBP 87 incl VAT Bax [RT]',
      polar='beamwidth, DI and polar maps in datasheet', status='current', group='shortlist',
      src=['https://en.toutlehautparleur.com/media/catalog/product/datasheet/eighteen_sound/XR1496C.pdf', 'https://www.bax-shop.co.uk/horns/18-sound-xr1496c-1-4-inch-horn']),
 # ---- catalogue horns that are clearly too small or wrong for a 400 Hz hand-over (listed for completeness)
 dict(id='ME90', name='B&C ME90', throat=1.4, cov=(80, 60), dims=(270, 270, 138), cutoff=900, rec_xo=None, xo_est=1000,
      xo_basis='maker cutoff 0.9 kHz', kg=1.45, material='cast aluminium', price_eur=90, price_note='~EUR 90 [M]',
      polar='datasheet', status='current', group='too small', src=['https://www.bcspeakers.com/en/products/horn/1-4/0/ME90']),
 dict(id='ME60', name='B&C ME60 (2" throat)', throat=2.0, cov=(60, 40), dims=(270, 237, 202), cutoff=800, rec_xo=None, xo_est=900,
      xo_basis='maker cutoff 0.8 kHz', kg=1.69, material='cast aluminium', price_eur=None, price_note='not found',
      polar='datasheet', status='current', group='too small', src=['https://www.bcspeakers.com/en/products/horn/2-0/0/ME60']),
 dict(id='XR1464C', name='18 Sound XR1464C', throat=1.4, cov=(60, 40), dims=(270, 270, None), cutoff=800, rec_xo=800, xo_est=900,
      xo_basis='maker: usable above 800 Hz', kg=None, material='composite', price_eur=None, price_note='not found',
      polar='datasheet', status='current', group='too small',
      src=['https://en.toutlehautparleur.com/media/catalog/product/datasheet/eighteen_sound/XR1464C.pdf']),
 dict(id='HF94', name='RCF HF94', throat=1.4, cov=(90, 40), dims=(250, 250, 150), cutoff=500, rec_xo=None, xo_est=900,
      xo_basis='[E] maker cutoff 500 Hz, mouth 0.25 m', kg=1.3, material='aluminium', price_eur=None, price_note='not found',
      polar='datasheet polars', status='current', group='too small', src=['https://www.lautsprechershop.de/pdf/rcf/rcf_hf94.pdf']),
 dict(id='HF64', name='RCF HF64', throat=1.4, cov=(60, 40), dims=(250, 250, 179), cutoff=500, rec_xo=None, xo_est=900,
      xo_basis='[E] maker cutoff 500 Hz, mouth 0.25 m', kg=None, material='aluminium', price_eur=None, price_note='one retailer lists it as discontinued',
      polar='datasheet polars', status='possibly discontinued', group='too small', src=['https://www.lautsprechershop.de/pdf/rcf/rcf_hf64.pdf']),
 dict(id='ME148', name='B&C ME148 (line-array waveguide)', throat=1.4, cov=(120, 10), dims=(240, 80, 175), cutoff=500, rec_xo=None, xo_est=500,
      xo_basis='B&C: for DCX464 use to 500 Hz, in arrays only', kg=0.75, material='polycarbonate', price_eur=None, price_note='not found',
      polar='datasheet', status='current', group='wrong type', src=['https://www.bcspeakers.com/en/products/horn/1-4/0/ME148']),
 dict(id='Limmer250', name='Limmer 250 (1.4" or 2")', throat=1.4, cov=(60, 40), dims=(390, 280, 225), cutoff=800, rec_xo=None, xo_est=900,
      xo_basis='retailer: usable cutoff 800 Hz', kg=None, material='fibreglass/PU', price_eur=224, price_note='EUR 224 ex VAT Sonovente (2" version) [RT]; coverage is [M]',
      polar='none found', status='current', group='too small', src=['https://www.sonovente.com/en-gb/limmer-horns-250-2-p71497.html']),
 # ---- large-format horns that do load low, but do not fit or are not purchasable
 dict(id='JBL2386', name='JBL 2386 (2" throat)', throat=2.0, cov=(40, 20), dims=(445, 279, 359), cutoff=350, rec_xo=400, xo_est=450,
      xo_basis='JBL: usable 350-400 Hz, crossover >=400 Hz', kg=5.5, material='fibreglass', price_eur=None, price_note='not found',
      polar='full JBL polar set', status='current/old', group='wrong coverage', src=['https://www.fullcompass.com/common/files/7945-2386SpecsSheet.pdf']),
 dict(id='JBL2360A', name='JBL 2360A (2" throat)', throat=2.0, cov=(90, 40), dims=(795, 795, 815), cutoff=350, rec_xo=None, xo_est=400,
      xo_basis='JBL brochure: full loading to 350 Hz', kg=None, material='fibreglass', price_eur=None, price_note='used only; depth is [M]',
      polar='full JBL polar set', status='discontinued', group='does not fit', src=['https://manualmachine.com/jbl/2360a/2364098-brochure']),
 dict(id='K402', name='Klipsch K-402 (2" throat)', throat=2.0, cov=(90, 60), dims=(900, 530, 420), cutoff=None, rec_xo=None, xo_est=350,
      xo_basis='forum: used at 200-500 Hz [FORUM]; coverage is [M]', kg=None, material='ABS', price_eur=None, price_note='not sold as a catalogue part',
      polar='none public', status='not a catalogue part', group='does not fit', src=['https://www.diyaudio.com/community/goto/post?id=4967627']),
 dict(id='EVHP940', name='Electro-Voice HP940 (2" throat)', throat=2.0, cov=(90, 40), dims=(533, 330, 284), cutoff=500, rec_xo=None, xo_est=600,
      xo_basis='EV: horizontal control from 500 Hz, vertical from 1.2 kHz', kg=3.2, material='fibreglass', price_eur=None, price_note='used only [M]',
      polar='EV data sheet', status='discontinued [M]', group='discontinued', src=['https://www.manualsdir.com/manuals/80979/electro-voice-constant-directivity-horn-hp940.html']),
 dict(id='SEOS30', name='SEOS-30 (2" throat, DIY group buy)', throat=2.0, cov=(90, 40), dims=(762, 400, 250), cutoff=None, rec_xo=None, xo_est=600,
      xo_basis='forum: a Celestion measurement of the Axi2050 on it falls below 600 Hz [FORUM]; dims and coverage are [M]', kg=None, material='fibreglass', price_eur=None,
      price_note='availability not confirmed', polar='none official', status='availability unknown', group='does not fit',
      src=['https://www.diyaudio.com/community/goto/post?id=5926765']),
 dict(id='ES290', name='Joseph Crowe ES-290 biradial (wood, No. 1670)', throat=1.4, cov=(90, 40), dims=(780, 300, 480), cutoff=290, rec_xo=None, xo_est=400,
      xo_basis='290 Hz exponential flare; maker tested the DCX464 on it; dims and coverage are [M]', kg=None, material='CNC wood / 3D-print plans', price_eur=None,
      price_note='CAD plans or finished wood horn; price not retrieved (site rate-limited)', polar='maker blog measurements; not constant directivity',
      status='made to order', group='does not fit', src=['https://josephcrowe.com/blogs/news/b-c-fb464-16-passive-crossover-test']),
 dict(id='AH340', name='Azura AH-340 (round, Le Cleac\'h)', throat=1.4, cov=(60, 60), dims=(505, 505, 460), cutoff=340, rec_xo=None, xo_est=600,
      xo_basis='[M] round Le Cleac\'h horns are normally crossed at ~2 x cutoff; dims from a used-sale post [FORUM]; coverage narrows with frequency (not constant)', kg=None,
      material='fibreglass', price_eur=None, price_note='used pair ~AUD 500 [FORUM]', polar='none', status='small maker (NZ)', group='wrong type',
      src=['https://www.stereonet.com/forums/topic/34996-fs-azurahorn-ah-340-horns/']),
 dict(id='A520G2', name='at-horns A520G2 (round, 3D-print files)', throat=1.4, cov=(80, 80), dims=(520, 520, 174), cutoff=None, rec_xo=None, xo_est=700,
      xo_basis='designer: A460G2 matches it "down to about 600 Hz"; coverage is [M]', kg=None, material='3D print', price_eur=None, price_note='files via Cults3D',
      polar='BEM simulations and designer measurements', status='DIY files only', group='wrong type', src=['https://at-horns.eu/gen2.html']),
 dict(id='BigRed', name='Celestion "Big Red Horn" (2" throat, show piece)', throat=2.0, cov=(90, 45), dims=(None, None, None), cutoff=400, rec_xo=None, xo_est=500,
      xo_basis='press: 400 Hz cutoff, built for the Axi2050', kg=None, material='fibreglass', price_eur=None, price_note='not a catalogue product',
      polar='none', status='not for sale', group='not purchasable',
      src=['https://www.audioxpress.com/news/celestion-features-big-red-horn-for-axi2050-axiperiodic-driver-at-prolight-sound-2019']),
 dict(id='Tromba', name='B&C "Tromba" prototype (pre-ME464)', throat=1.4, cov=(80, 60), dims=(597, 445, 445), cutoff=300, rec_xo=None, xo_est=400,
      xo_basis='press test: DCX464 -3 dB at 300 Hz on it', kg=None, material='3D print + fibreglass', price_eur=None, price_note='never sold; became the ME464',
      polar='horizontal 0-45 deg only (press test)', status='not for sale', group='not purchasable',
      src=['https://audioxpress.com/article/test-bench-b-c-speakers-dcx464-high-power-coaxial-compression-driver-and-horn']),
]

# hypothetical custom horn filling the box opening (for scale only; the design itself is another role's job)
CUSTOM = dict(id='CUSTOM90', name='Custom 90x50 horn filling the box (hypothetical)', throat=1.4, cov=(90, 50), dims=(660, 540, 480),
              cutoff=300, rec_xo=None, xo_est=400, xo_basis='[E] same flare rate and length as the ME464', kg=None, material='CNC ply or 3D print + fibreglass',
              price_eur=None, price_note='one-off; not priced here', polar='none until built and measured', status='does not exist', group='custom', src=[])


# ----------------------------------------------------------------------------------------------- formulas
def keele(theta_deg, mouth_m):
    return K_KEELE / (theta_deg * mouth_m)


def null_deg(f, d):
    s = (C / f) / (2 * d)
    return math.degrees(math.asin(s)) if s <= 1 else None


def pair_bw6(f, d=WOOFER_CTC):
    """-6 dB full beamwidth (deg) of two in-phase point sources d apart: cos(pi d sin(t)/lambda) = 0.5"""
    s = (C / f) / (3 * d)
    return 2 * math.degrees(math.asin(s)) if s <= 1 else 180.0


# ----------------------------------------------------------------------------------------------- controls
def controls():
    out = []
    ref = {r['horn']: r for r in json.load(open(os.path.join(ROOT, 'tops', 'hf', 'hf_results.json')))['horn_ctrl']}
    for key, th, tv, w, h in [('B&C ME464 70x55 575x505', 70, 55, .575, .505), ('18S XT1464 60x50 380x304', 60, 50, .38, .304),
                              ('B&C ME90 80x60 270x270', 80, 60, .27, .27), ('B&C ME60 60x40 270x237', 60, 40, .27, .237)]:
        mine = (round(keele(th, w)), round(keele(tv, h)))
        want = (ref[key]['f_ctrl_H'], ref[key]['f_ctrl_V'])
        assert mine == want, (key, mine, want)
        out.append(f'control 1 Keele {key}: mine {mine} = report-20 {want}')
    n = round(null_deg(400, 0.45), 1)
    assert n == 72.3, n
    out.append(f'control 2 crossover null 400 Hz / 0.45 m: mine {n} deg = report-20 72.3 deg')
    sweep = json.load(open(os.path.join(ROOT, 'tops', 'coverage', 'sweep.json')))
    for pat in ('90x60', '60x40'):
        want = [r for r in sweep if r['pattern'] == pat and r['hs'] == 1.6 and r['tilt'] == -10 and r['layout'] == '2pt'][0]
        got = cov_stats(pat, hs=1.6, tilt=-10)
        d1 = abs(got['std_bbA_all'] - want['std_bbA_all']); d2 = abs(got['std_4k_all'] - want['std_4k_all'])
        assert d1 < 1e-6 and d2 < 1e-6, (pat, d1, d2)
        out.append(f"control 3 coverage model {pat} hs1.6 tilt-10 2pt: std_bbA {got['std_bbA_all']:.4f} (sweep.json {want['std_bbA_all']:.4f}), "
                   f"std_4k {got['std_4k_all']:.4f} (sweep.json {want['std_4k_all']:.4f}); max diff {max(d1, d2):.1e} dB")
    return out


# ----------------------------------------------------------------------------------------------- coverage
RECS = {z: M.grid(z) for z in M.EARS}


def cov_stats(pat, hs=1.7, tilt=-10):
    """Same statistics as tops/coverage/sweep.py: pooled over 3 ear heights in the listening area, 2-point."""
    src = M.layout('2pt', hs, pat, tilt)
    Ls, Lb = {}, {}
    for z in M.EARS:
        E = M.band_energy(src, RECS[z]); Ls[z] = M.bbA(E); Lb[z] = M.db(E)
    pooled = np.concatenate([Ls[z][M.LA] for z in M.EARS])
    res = dict(std_bbA_all=float(np.std(pooled)), p5_bbA=float(np.percentile(pooled, 5)),
               mean_bbA=float(10 * np.log10(np.mean(10 ** (pooled / 10)))))
    for bi, nm in ((3, '1k'), (4, '2k'), (5, '4k')):
        p = np.concatenate([Lb[z][bi][M.LA] for z in M.EARS])
        res[f'std_{nm}_all'] = float(np.std(p)); res[f'p5_{nm}'] = float(np.percentile(p, 5))
    return res


def cov_for(c, cov=None):
    """Run the coverage model with this horn's own mouth size and nominal angles (model.py uses module globals WM, HM)."""
    w, h, _ = c['dims']
    if w is None:
        return None
    th, tv = cov or c['cov']
    key = f"{c['id']}_{th}x{tv}"
    M.PATTERNS[key] = ('horn', th, tv)
    wm0, hm0 = M.WM, M.HM
    M.WM, M.HM = w / 1000, h / 1000
    try:
        return cov_stats(key)
    finally:
        M.WM, M.HM = wm0, hm0
        del M.PATTERNS[key]


# ----------------------------------------------------------------------------------------------- main
def screen(c):
    w, h, d = c['dims']
    th, tv = c['cov']
    r = dict(id=c['id'], name=c['name'], group=c['group'], throat_in=c['throat'], cov_h=th, cov_v=tv,
             w_mm=w, h_mm=h, d_mm=d, maker_cutoff_hz=c['cutoff'], maker_rec_xo_hz=c['rec_xo'], xo_est_hz=c['xo_est'])
    if w:
        r['keele_h_hz'] = round(keele(th, w / 1000)); r['keele_v_hz'] = round(keele(tv, h / 1000))
        depth = (d or 0) / 1000 + (ADAPTER_DEPTH_2IN if c['throat'] == 2.0 else 0)
        r['fits_w'] = w / 1000 <= IN_W; r['fits_h'] = h / 1000 <= IN_H; r['fits_d'] = depth <= MAX_HORN_DEPTH
        r['fits'] = bool(r['fits_w'] and r['fits_h'] and r['fits_d'])
        r['mouth_area_m2'] = round(w * h / 1e6, 3)
        dv = D_VERT_BASE + h / 2000
        r['ctc_to_12in_m'] = round(dv, 3)
        n = null_deg(c['xo_est'], dv)
        r['xo_vertical_null_deg'] = None if n is None else round(n, 1)
    r['pair_bw6_at_xo_deg'] = round(pair_bw6(c['xo_est']), 0)
    n = null_deg(c['xo_est'], WOOFER_CTC)
    r['pair_null_at_xo_deg'] = None if n is None else round(n, 1)
    r['needs_adapter'] = c['throat'] != 1.4
    if c['price_eur'] is not None:
        r['horn_eur'] = c['price_eur']
        r['horn_plus_driver_eur'] = round(c['price_eur'] + DCX464_EUR + (ADAPTER_EUR if r['needs_adapter'] else 0))
    cs = cov_for(c)
    if cs:
        r['coverage'] = {k: round(v, 3) for k, v in cs.items()}
    return r


def main():
    lines = controls()
    lines.append('CONTROLS OK')
    lines.append(f'box clear opening {IN_W:.3f} x {IN_H:.3f} m, max horn depth {MAX_HORN_DEPTH:.3f} m')
    rows = [screen(c) for c in CAND + [CUSTOM]]
    base = next(r for r in rows if r['id'] == 'ME464')
    # ME464 with the older 70x55 label as a sensitivity case
    me = next(c for c in CAND if c['id'] == 'ME464')
    alt = cov_for(me, cov=(70, 55))
    base['coverage_alt_70x55'] = {k: round(v, 3) for k, v in alt.items()}
    base['keele_alt_70x55'] = [round(keele(70, .575)), round(keele(55, .505))]
    for r in rows:
        if 'coverage' in r:
            r['d_std_bbA_vs_ME464'] = round(r['coverage']['std_bbA_all'] - base['coverage']['std_bbA_all'], 3)
            r['d_std_4k_vs_ME464'] = round(r['coverage']['std_4k_all'] - base['coverage']['std_4k_all'], 3)
            r['d_demand_p5_bbA_vs_ME464_db'] = round(base['coverage']['p5_bbA'] - r['coverage']['p5_bbA'], 3)

    lines.append('')
    lines.append(f"{'horn':44s} thr  cov    WxHxD mm        Keele H/V   xo_est fits  12in-pair bw@xo / null   vert null  horn+drv EUR  d_std(bbA/4k) d_demand")
    for r in rows:
        cv = r.get('coverage')
        lines.append(
            f"{r['name'][:44]:44s} {r['throat_in']:<4} {r['cov_h']}x{r['cov_v']:<3} "
            f"{str(r['w_mm'])+'x'+str(r['h_mm'])+'x'+str(r['d_mm']):15s} "
            f"{str(r.get('keele_h_hz','-'))+'/'+str(r.get('keele_v_hz','-')):11s} {r['xo_est_hz']:<6} {str(r.get('fits','-')):5s} "
            f"{r['pair_bw6_at_xo_deg']:>5.0f} / {str(r['pair_null_at_xo_deg']):6s}          {str(r.get('xo_vertical_null_deg','-')):6s}    "
            f"{str(r.get('horn_plus_driver_eur','-')):6s}        "
            + (f"{r['d_std_bbA_vs_ME464']:+.2f}/{r['d_std_4k_vs_ME464']:+.2f}   {r['d_demand_p5_bbA_vs_ME464_db']:+.2f}" if cv else '-'))
    lines.append('')
    lines.append(f"ME464 as 80x60: Keele H/V {base['keele_h_hz']}/{base['keele_v_hz']} Hz, std bbA {base['coverage']['std_bbA_all']:.2f}, std 4k {base['coverage']['std_4k_all']:.2f}")
    lines.append(f"ME464 as 70x55: Keele H/V {base['keele_alt_70x55'][0]}/{base['keele_alt_70x55'][1]} Hz, std bbA {alt['std_bbA_all']:.2f}, std 4k {alt['std_4k_all']:.2f}")
    lines.append('')
    lines.append('12-inch pair (two point sources 0.33 m apart, side by side): -6 dB beamwidth and first horizontal null vs frequency')
    pair = []
    for f in (300, 400, 500, 600, 700, 800, 1000):
        n = null_deg(f, WOOFER_CTC)
        pair.append(dict(f=f, bw6=round(pair_bw6(f), 1), null=None if n is None else round(n, 1)))
        lines.append(f"  {f:5d} Hz  bw6 {pair[-1]['bw6']:6.1f} deg   first null {pair[-1]['null']}")
    lines.append('')
    lines.append('Mouth width needed to hold a horizontal angle down to a frequency (Keele): W = 25000/(theta f)')
    need = []
    for th in (60, 70, 80, 90):
        for f in (400, 500, 600, 800):
            need.append(dict(theta=th, f=f, w_m=round(K_KEELE / (th * f), 3)))
        lines.append(f"  {th} deg: " + ', '.join(f"{n['f']} Hz -> {n['w_m']:.2f} m" for n in need[-4:]))

    print('\n'.join(lines))
    json.dump(CAND + [CUSTOM], open(os.path.join(HERE, 'candidates.json'), 'w'), indent=1)
    json.dump(dict(rows=rows, pair=pair, mouth_needed=need, box=dict(in_w=IN_W, in_h=IN_H, max_horn_depth=MAX_HORN_DEPTH)),
              open(os.path.join(HERE, 'results.json'), 'w'), indent=1)

    sized = [r for r in rows if r.get('w_mm')]
    chart = dict(
        meta=dict(report='reports/34-horn-candidates.md', generated_by='scripts/followup5/candidates/candidates.py',
                  note='Nothing measured. Datasheet inputs are in candidates.json with source URLs; everything here is computed from them.'),
        mouth_size=dict(
            note='Mouth width and height of each horn against the clear opening of the 0.70 x 0.58 m horn box (0.664 x 0.544 m). Points outside the rectangle do not fit.',
            x_unit='mm (mouth width)', y_unit='mm (mouth height)', box_opening_mm=[round(IN_W * 1000), round(IN_H * 1000)],
            series=[dict(label=r['name'], x=r['w_mm'], y=r['h_mm'], group=r['group'], fits=r['fits']) for r in sized]),
        lowest_crossover=dict(
            note='Lowest crossover to plan for with the DCX464 on each horn (maker figure, forum evidence or estimate; basis in candidates.json). Target is 400 Hz.',
            unit='Hz', target_hz=XO_NOW,
            series=[dict(label=r['name'], value=r['xo_est_hz'], maker_cutoff_hz=r['maker_cutoff_hz'], maker_rec_xo_hz=r['maker_rec_xo_hz'], group=r['group']) for r in rows]),
        pattern_control=dict(
            note='Frequency below which the horn can no longer hold its nominal angle (Keele rule, 25000/(angle x mouth)). Lower is better.',
            unit='Hz', series=[dict(label=r['name'], horizontal=r['keele_h_hz'], vertical=r['keele_v_hz'], group=r['group']) for r in sized]),
        woofer_pair_beamwidth=dict(
            note='Horizontal -6 dB beamwidth of the two side-by-side 12-inch drivers (0.33 m apart) versus crossover frequency. Above ~520 Hz a null appears inside the audience.',
            x_unit='Hz', y_unit='degrees', series=[dict(label='12-inch pair beamwidth', x=[p['f'] for p in pair], y=[p['bw6'] for p in pair]),
                                                   dict(label='first null angle off axis', x=[p['f'] for p in pair], y=[p['null'] for p in pair])]),
        cost=dict(note='Horn plus one DCX464 (EUR 459) per top, ex VAT, plus EUR 40 for a throat adapter where the horn has a 2-inch throat. Prices marked [M] in candidates.json are unverified.',
                  unit='EUR per top', series=[dict(label=r['name'], value=r['horn_plus_driver_eur'], horn_only=r['horn_eur'], group=r['group']) for r in rows if 'horn_plus_driver_eur' in r]),
        coverage_evenness=dict(
            note='Coverage model (tops/coverage/model.py, old 6.2 x 5.8 m room, 2-point, source 1.7 m, tilt 10 deg down) run with each horn\'s nominal angles and mouth size: spread of level over the listening area, all three ear heights. It ignores the crossover, so it only shows the effect of angle and mouth size.',
            unit='dB (standard deviation)', series=[dict(label=r['name'], broadband_A=r['coverage']['std_bbA_all'], band_2k=r['coverage']['std_2k_all'], band_4k=r['coverage']['std_4k_all'],
                                                         extra_drive_needed_db=r['d_demand_p5_bbA_vs_ME464_db'], group=r['group']) for r in rows if 'coverage' in r]),
    )
    json.dump(chart, open(os.path.join(HERE, 'chart_data.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
