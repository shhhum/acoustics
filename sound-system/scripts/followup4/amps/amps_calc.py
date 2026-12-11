"""Amplifier study for the sound room (report 28, 2026-12-09).
Hiss method reused from scripts/tops/review-physics/check.py (report 24):
    SPL(r) = S(2.83 V, 1 m) + 20log10(Vnoise/2.83) - pad_dB - 20log10(r)
Nothing here is measured. Labels: [D] datasheet/retailer value typed in below (URL in SRC),
[S] computed here, [E] estimate. Run: uv run --with numpy python3 amps_calc.py > output.txt
"""
import json, math
L10 = math.log10
def dbu2v(d): return 0.775 * 10 ** (d / 20)
def v2dbu(v): return 20 * L10(v / 0.775)
def hiss(S, n_dbu, pad=0.0, r=1.5): return S + 20 * L10(dbu2v(n_dbu) / 2.83) - pad - 20 * L10(r)
def psum(*d): return 10 * L10(sum(10 ** (x / 10) for x in d))

OUT = {}
# ------------------------------------------------------------------ 0. CONTROL (report 24 / README Addendum 4)
chain = psum(-90 + 32, -76)                     # DSP -90 dBu into 32 dB amp, amp self-noise -76 dBu
ctrl = dict(chain_out_dBu=round(chain, 1),
            DCX_MF_pad9=round(hiss(111.1, chain, 9), 1),      # recorded 29.4
            DCX_MF_chain76_pad9=round(hiss(111.1, -76, 9), 1))  # recorded 11.3
assert ctrl == dict(chain_out_dBu=-57.9, DCX_MF_pad9=29.4, DCX_MF_chain76_pad9=11.3), ctrl
OUT["control_reproduced"] = dict(ctrl, recorded="29.4 and 11.3 dB SPL (reports 24/25, README Addendum 4)", ok=True)

# ------------------------------------------------------------------ 1. drivers
# DCX464 sensitivities [D] bcspeakers.com product pages (condition not stated; treated as 1 W / 1 m as in reports 20-25)
SENS_W = {"8": dict(MF=111.1, HF=111.4), "16": dict(MF=112.7, HF=113.3)}
def sens_283(z, band):                           # dB at 2.83 V
    return SENS_W[z][band] + 10 * L10(8.0 / float(z))
NEED_VPK_8 = dict(MF=22.0, HF=10.0)              # report 23: peak volts at the driver, 2-point club target (8 ohm)
def need_vpk(z, band):                           # same SPL from the 16 ohm version
    return NEED_VPK_8[band] * 10 ** ((sens_283("8", band) - sens_283(z, band)) / 20)
PWR_NOM = dict(MF=110.0, HF=80.0)                # [D] nominal (AES) watts
LM_NEED_VPK, LM_LIMIT_VPK = 153.0, 179.0         # report 23: low-mid peak volts needed / driver limiter voltage (per 12", 8 ohm)
SUB_NEED_VRMS = 90.0
OUT["drivers"] = {f"DCX464-{z} {b}": dict(sens_1W=SENS_W[z][b], sens_2V83=round(sens_283(z, b), 1),
                                          need_Vpk_club=round(need_vpk(z, b), 1),
                                          nominal_Vrms=round(math.sqrt(PWR_NOM[b] * float(z)), 1))
                  for z in ("8", "16") for b in ("MF", "HF")}

# ------------------------------------------------------------------ 2. amplifiers (per channel)
# noise_dbu: output noise with the input we would use. How it was obtained is in noise_basis.
def from_snr(vpk, snr): return v2dbu(vpk / math.sqrt(2)) - snr
def dbv2dbu(x): return x + 2.21
A = {}
def amp(key, **k): A[key] = k
amp("Powersoft Quattrocanali 8804 DSP+D", ch=4, W8=1600, W4=2400, W2=1800, vpk=175, apk=55, gain="26-35 dB hardware selectable",
    noise_dbu=from_snr(175, 108), noise_basis="[E] S/N 108 dB(A) taken from T904 (same 175 Vpk platform); 8804 figure not found",
    dsp="ArmoniaPlus: IIR + custom FIR, peak/RMS-V/RMS-I/TruePower limiters, 100 ms out delay", net="Dante/AES67",
    fan="variable-speed fan, front-to-back", draw_1_8=dict(W115=1702, A115=15.6, W230=1676, A230=8.2), idleW=34, ru=1, kg=7.0,
    usd=(6220, 6692), verified="power, Vpk, draw, DSP: yes (maker page). noise: NO",
    src=["https://www.powersoft.com/en/products/install-amps/quattrocanali-8804-dspd",
         "https://www.sweetwater.com/store/detail/Quat8804DSPD--powersoft-quattrocanali-8804-dspd-9600-watt-4-channel-power-amplifier-with-dante",
         "https://www.economik.com/powersoft/quattrocanali-8804-dsp-plus-d/"])
amp("Powersoft T904", ch=4, W8=1600, W4=2000, W2=1800, vpk=175, apk=55, gain="32 dB (3.10 Vrms sens.)",
    noise_dbu=from_snr(175, 108), noise_basis="[S] from S/N 108 dB(A) re 175 Vpk (datasheet copy via search summary, not read directly)",
    dsp="ArmoniaPlus: FIR to 42.6 ms, raised-cosine EQ, TruePower/RMS/peak limiters", net="Dante, AES3, analog",
    fan="variable-speed fan", draw_1_8=dict(W115=1702, A115=15.0, W230=1676, A230=8.2), idleW=32, ru=1, kg=7.8,
    usd=(7159, 7159), verified="power, Vpk, draw: yes (maker page). S/N + gain: secondary",
    src=["https://www.powersoft.com/en/products/touring-amps/t-series/t904", "https://soundpro.com/products/powersoft-t904"])
amp("Powersoft Unica 8K8", ch=8, W8=1000, W4=1000, W2=1000, vpk=160, apk=48, gain="32 dB default (2.84 Vrms sens.)",
    noise_dbu=dbv2dbu(-76), noise_basis="[D] output noise floor -76 dBV(A) typical, Dante/AES67 input (-72 dBV(A) analog)",
    dsp="ArmoniaPlus: IIR + custom FIR, RMS-V/RMS-I/peak/TruePower limiters, dynamic EQ, 100 ms out delay, 50 snapshots, 2.6 ms latency",
    net="Dante/AES67 (8 in), 3 x GbE", fan="fan-cooled 1U (fan curve not found)",
    draw_1_8=dict(W115=1380, A115=12.0, W230=1360, A230=6.1), idleW=65, ru=1, kg=7.9,
    usd=(5208, 9350), verified="yes (datasheet text read); price conflicting between two listings",
    src=["https://www.audiovision.ro/static/files/ps-unicak8-ds-en.pdf", "https://www.powersoft.com/en/products/install-amps/unica-series/unica-4k8",
         "https://soundpro.com/collections/powersoft-unica"])
amp("Powersoft Unica 4K8", ch=8, W8=500, W4=500, W2=500, vpk=160, apk=40, gain="32 dB default",
    noise_dbu=dbv2dbu(-76), noise_basis="[D] same datasheet line as 8K8", dsp="as 8K8", net="Dante/AES67",
    fan="fan-cooled 1U", draw_1_8=dict(W115=729, A115=6.44, W230=724, A230=3.51), idleW=65, ru=1, kg=7.9,
    usd=(7743, 7743), verified="yes (datasheet); price single listing",
    src=["https://www.audiovision.ro/static/files/ps-unicak8-ds-en.pdf", "https://soundpro.com/collections/powersoft-unica"])
amp("Powersoft Mezzo 604 AD", ch=4, W8=150, W4=150, W2=150, vpk=142, apk=15.6, gain="auto (set by max-voltage mode)",
    noise_dbu=from_snr(141.4, 104), noise_basis="[S] S/N >102 dB(A) analog, Dante 2 dB better (datasheet copy via search summary) re 100 Vrms",
    dsp="ArmoniaPlus DSP", net="Dante/AES67", fan="fan: still <=1 W/ch, whisper <=30 dBA @1 m, regulated <=45 dBA",
    draw_1_8=dict(W115=130, A115=1.17, W230=129, A230=0.67), idleW=16, ru=0.5, kg=None, usd=(2163, 2163),
    verified="power, Vpk, draw, fan: yes. S/N: secondary",
    src=["https://www.powersoft.com/en/products/install-amps/mezzo-604-ad", "https://www.la-bs.com/objetsmultimedia/58294/FR/MEZZO324AD_POWERSOFT_me.pdf",
         "https://soundpro.com/products/powersoft-mezzo-604-ad"])
amp("Linea Research 44M10 (Dante)", ch=4, W8=1500, W4=2500, W2=2500, vpk=math.sqrt(1500 * 8 * 2), apk=None, gain="32 dB",
    noise_dbu=from_snr(math.sqrt(1500 * 8 * 2), 114), noise_basis="[S] dynamic range 114 dB(A) digital in, re the 8 ohm rated voltage (110 Vrms); peak voltage NOT published in the brochure -> [E]",
    dsp="LIR/FIR crossovers, VX multiband limiters, X-Max excursion limiter, 50 presets", net="Dante, AES3, analog",
    fan="dual vari-speed fans", draw_1_8=None, idleW=None, ru=2, kg=12.5, usd=(4630, 6260),
    verified="power, DR, gain, DSP: yes (brochure). Vpk: no. price GBP 3647-4933 converted at 1.27",
    src=["https://www.pacificav.co.nz/wp-content/uploads/2019/04/44M-Brochure.pdf", "https://stagesupply.co.uk/?p=43436"])
amp("Linea Research 48M10 (Dante)", ch=8, W8=1250, W4=1250, W2=1250, vpk=math.sqrt(1250 * 8 * 2), apk=None, gain="32 dB",
    noise_dbu=from_snr(math.sqrt(1250 * 8 * 2), 114), noise_basis="[E] 44M-series DR 114 dB(A) assumed to apply; re 100 Vrms",
    dsp="as 44M", net="Dante, AES3, analog", fan="vari-speed fans", draw_1_8=None, idleW=None, ru=2, kg=None, usd=(5690, 7540),
    verified="power: retailer/spec-sheet summary only. noise: NO. price GBP 4483-5936 converted at 1.27",
    src=["https://stagesupply.co.uk/?p=43412", "https://leisuretec.co.uk/products/48-m6-8-channel-dsp-power-amplifer-8x750w-4-100v-2u"])
amp("Dynacord L3600FD", ch=2, W8=950, W4=1800, W2=None, vpk=math.sqrt(1800 * 4 * 2), apk=None, gain="32 dB",
    noise_dbu=None, noise_basis="S/N not found", dsp="FIR-Drive, PEQ, crossover, delay, limiters; SONICUE over USB", net="none (USB only)",
    fan="fan-cooled 2U, 18.2 kg", draw_1_8=None, idleW=None, ru=2, kg=18.2, usd=(1699, 2009),
    verified="4 ohm power, gain, size: yes (retailers quoting maker). 8 ohm power: 950-1100 W conflicting. noise: NO",
    src=["https://products.dynacord.com/na/de/l3600fd", "https://www.musiciansfriend.com/pro-audio/dynacord-l3600fd-dsp-power-amplifier",
         "https://www.fullcompass.com/prod/537124-dynacord-l3600fd-us-dsp-power-amplifier-2-x-1800w"])
amp("Crown XTi 6002", ch=2, W8=1200, W4=2100, W2=3000, vpk=math.sqrt(1200 * 8 * 2), apk=None, gain="1.4 V sensitivity",
    noise_dbu=from_snr(math.sqrt(1200 * 8 * 2), 103), noise_basis="[S] 103 dB(A) (unconfirmed line in a manual listing) re 8 ohm rated",
    dsp="basic: crossover, 6 PEQ, delay, PeakX limiter (no FIR)", net="USB/HiQnet", fan="fan-cooled 2U", draw_1_8=None, idleW=None,
    ru=2, kg=None, usd=(3089, 3089), verified="power, price: yes (retailers). S/N: unconfirmed",
    src=["https://www.fullcompass.com/prod/183615-crown-xti-6002-2-channel-power-amplifier-2100w-at-4-ohms"])
amp("Hypex NCx500 stereo (Buckeye build, medium gain 19.2 dB)", ch=2, W8=380, W4=700, W2=700,
    vpk=2.0 * 10 ** (19.2 / 20) * math.sqrt(2), apk=27, gain="14.2 / 19.2 / 24.2 dB (builder) or 26.8 dB (Hypex buffer); module itself 11.5 dB unbuffered",
    noise_dbu=v2dbu(20e-6), noise_basis="[D] module: 7 uV unbuffered, 20 uV buffered (Hypex datasheet R2). 20 uV used for the builder's gain stage = [E]; vpk listed is with a 2 Vrms DSP in front",
    dsp="none (needs external DSP)", net="none", fan="fanless", draw_1_8=None, idleW=11, ru=2, kg=None, usd=(1095, 1095),
    verified="module specs: yes (datasheet read). builder gain options + price: secondary. multichannel NCx500 chassis: not found",
    src=["https://www.hypex.nl/media/48/42/e3/1723282260/NCX500 - Datasheet R2.pdf", "https://equipboard.com/items/buckeye-amps-hypex-ncx500-2-channel"])
amp("Hypex FusionAmp FA252 (plate amp, per top)", ch=2, W8=150, W4=250, W2=None, vpk=math.sqrt(150 * 8 * 2), apk=None, gain="DSP-set",
    noise_dbu=None, noise_basis="output noise not published on the product page -> unverified",
    dsp="on board: 15 biquads, FIR option, delay, 3 presets (Hypex Filter Design); clip + thermal protection only, no driver limiter listed",
    net="none; analog XLR/RCA, AES/EBU, S/PDIF, Toslink in", fan="fanless plate", draw_1_8=None, idleW=None, ru=0, kg=None, usd=(510, 620),
    verified="power, DSP, inputs: yes (maker page). noise: NO. price EUR 471-570 converted at 1.085",
    src=["https://www.hypex.nl/products/amplifier-families/fusion-amplifier-family/fusionamp-fa252", "https://www.soundimports.eu/en/hypex-fa252.html"])
DSPBOX = {"miniDSP Flex Eight": dict(outs=8, vmax=2.0, snr=125, noise_dbu=v2dbu(2.0) - 125,
          note="2 in (analog RCA/USB/SPDIF/Toslink) x 8 RCA out, 2 Vrms, SNR 125-128 dB(A) per retailers, 4 presets; FIR/limiter details not verified",
          usd=870, src=["https://www.soundimports.eu/en/minidsp-flex-eight.html",
                        "https://www.audiophonics.fr/en/dsp-av-processors/minidsp-flex-eight-digital-audio-processor-dsp-2x8-channels-sharc-adsp21489-xmos-bluetooth-50-aptx-hd-ldac-p-16775.html"])}
for k, a in A.items():
    if a["noise_dbu"] is not None: a["noise_dbu"] = round(a["noise_dbu"], 1)
    a["vpk"] = round(a["vpk"], 1)

# ------------------------------------------------------------------ 3. horn channels: hiss vs pad, and can the amp still reach club level?
TARGET = 11.0
def horn_rows(noise_dbu, vpk, label):
    rows = []
    for z in ("8", "16"):
        for pad in (0, 6, 9, 12, 15, 18):
            h = {b: hiss(sens_283(z, b), noise_dbu, pad) for b in ("MF", "HF")}
            margin = {b: 20 * L10(vpk / 10 ** (pad / 20) / need_vpk(z, b)) for b in ("MF", "HF")}
            rows.append(dict(chain=label, z=z, pad_dB=pad, hiss_MF=round(h["MF"], 1), hiss_HF=round(h["HF"], 1),
                             hiss_stack_MF_plus_HF=round(psum(h["MF"], h["HF"]), 1),
                             level_margin_MF_dB=round(margin["MF"], 1), level_margin_HF_dB=round(margin["HF"], 1),
                             meets_hiss=max(h.values()) <= TARGET, meets_level=min(margin.values()) >= 0))
    return rows
HORN = {}
for k in ("Powersoft Unica 8K8", "Powersoft T904", "Powersoft Mezzo 604 AD", "Linea Research 48M10 (Dante)", "Crown XTi 6002"):
    HORN[k] = horn_rows(A[k]["noise_dbu"], A[k]["vpk"], k)
# quiet chain: miniDSP Flex Eight (2 Vrms) -> NCx500 at the builder's gain steps (amp self-noise 20 uV assumed at every step = conservative)
d = DSPBOX["miniDSP Flex Eight"]
for g in (14.2, 19.2, 24.2, 26.8):
    n = psum(d["noise_dbu"] + g, v2dbu(20e-6))
    vpk = d["vmax"] * 10 ** (g / 20) * math.sqrt(2)
    HORN[f"Flex Eight + NCx500 @ {g} dB"] = [dict(r, chain_noise_dBu=round(n, 1), max_Vpk=round(vpk, 1),
                                                   max_W_8ohm=round((vpk / math.sqrt(2)) ** 2 / 8, 1))
                                              for r in horn_rows(n, vpk, f"Flex Eight + NCx500 @ {g} dB") if r["pad_dB"] in (0, 6)]
# best theoretical: 4 Vrms balanced DSP (125 dB) + unbuffered NCx500 (11.5 dB, 7 uV)
n = psum(v2dbu(4.0) - 125 + 11.5, v2dbu(7e-6)); vpk = 4.0 * 10 ** (11.5 / 20) * math.sqrt(2)
HORN["4 Vrms balanced DSP + NCx500 unbuffered 11.5 dB [E: no specific DSP verified]"] = [
    dict(r, chain_noise_dBu=round(n, 1), max_Vpk=round(vpk, 1)) for r in horn_rows(n, vpk, "bal DSP + unbuffered") if r["pad_dB"] == 0]
OUT["horn_hiss_tables"] = HORN
def best_pad(rows, z):
    ok = [r for r in rows if r["z"] == z and r["meets_level"]]
    return max(ok, key=lambda r: r["pad_dB"]) if ok else None
OUT["horn_best_pad"] = {k: {z: best_pad(v, z) for z in ("8", "16")} for k, v in HORN.items()}

# ------------------------------------------------------------------ 4. low-mid and sub voltage margins
LM = {}
for k in ("Powersoft Quattrocanali 8804 DSP+D", "Powersoft T904", "Powersoft Unica 8K8", "Linea Research 44M10 (Dante)",
          "Linea Research 48M10 (Dante)", "Dynacord L3600FD", "Crown XTi 6002"):
    a = A[k]
    v8 = min(a["vpk"], 1e9)
    sine8 = math.sqrt(a["W8"] * 8 * 2)
    sine4 = math.sqrt(a["W4"] * 4 * 2)
    LM[k] = dict(one_12_per_ch_8ohm=dict(Vpk_burst=a["vpk"], Vpk_sine_rated=round(sine8, 1),
                                         margin_vs_need_dB=round(20 * L10(max(a["vpk"], sine8) / LM_NEED_VPK), 1),
                                         margin_vs_limiter_dB=round(20 * L10(max(a["vpk"], sine8) / LM_LIMIT_VPK), 1)),
                 pair_parallel_4ohm=dict(Vpk_sine_rated=round(sine4, 1),
                                         margin_rated_vs_need_dB=round(20 * L10(sine4 / LM_NEED_VPK), 1),
                                         peak_current_at_need_A=round(LM_NEED_VPK / 3.2, 1), amp_Apk=a["apk"]),
                 sub_4ohm_Vrms=round(math.sqrt(a["W4"] * 4), 1),
                 sub_margin_vs_90V_dB=round(20 * L10(math.sqrt(a["W4"] * 4) / SUB_NEED_VRMS), 1))
OUT["lowmid_and_sub_voltage"] = LM
# hiss from the low-mid and sub channels (amp noise is wideband; a 12" radiates it up to ~3 kHz)  [S with E bandwidth]
lm_s_pair, lm_s_one = 95.4, 95.4 - 6.0
OUT["lowmid_hiss_1p5m"] = {k: dict(one_driver_per_ch=round(hiss(lm_s_one, A[k]["noise_dbu"]) + 10 * L10(3000 / 20000), 1),
                                   two_ch_per_top=round(hiss(lm_s_one, A[k]["noise_dbu"]) + 10 * L10(3000 / 20000) + 3, 1))
                           for k in ("Powersoft Quattrocanali 8804 DSP+D", "Powersoft Unica 8K8")}

# ------------------------------------------------------------------ 5. mains
def amps_at(W, V, pf=0.95): return W / V / pf
crest = 15.0
lm_vrms = LM_NEED_VPK / math.sqrt(2) / 10 ** ((crest - 3) / 20)    # music with 15 dB crest whose peaks hit 153 Vpk
lm_W = lm_vrms ** 2 / 8
tops_out = 4 * lm_W + 4 * 3                                        # 4 twelves + ~3 W per horn section
def tops_in(idle): return tops_out / 0.70 + idle
OUT["mains_expected_tops"] = dict(lowmid_Vrms_per_driver=round(lm_vrms, 1), lowmid_W_per_driver=round(lm_W),
                                  two_tops_output_W=round(tops_out), note="[S] 15 dB crest, peaks at 153 Vpk, 70 % efficiency [E]")
def mains(label, items):
    """items: list of (name, W at 1/8 rated (datasheet or rule), expected club W)"""
    w8 = sum(i[1] for i in items); wexp = sum(i[2] for i in items)
    return dict(package=label, items=[dict(name=i[0], W_eighth=round(i[1]), W_expected=round(i[2])) for i in items],
                eighth_power=dict(W=round(w8), A110=round(amps_at(w8, 110), 1), A220=round(amps_at(w8, 220), 1)),
                expected_club=dict(W=round(wexp), A110=round(amps_at(wexp, 110), 1), A220=round(amps_at(wexp, 220), 1)))
rule = lambda Wrated, idle=80: Wrated / 8 / 0.70 + idle            # report 06 rule when no datasheet figure exists
sub8804 = ("8804 DSP+D (4 subs)", 1690, 1690)
M = {
 "A": mains("A", [sub8804, ("Unica 8K8 (2 tops)", 1370, tops_in(65))]),
 "B": mains("B", [sub8804, ("8804 DSP+D (4 x 12in)", 1690, tops_in(34) - 12 / 0.7), ("2 x NCx500 stereo + Flex Eight", 60, 60)]),
 "C": mains("C", [("2 x L3600FD (4 subs)", 2 * rule(3600), 2 * rule(3600)), ("1 x L3600FD (4 x 12in, pairs in parallel)", rule(3600), tops_in(80)),
                  ("2 x FA252", 40, 40)]),
}
for k in M:
    sub = M[k]["items"][0]["W_eighth"]
    M[k]["sub_circuit_220V"] = dict(A_eighth=round(amps_at(sub, 220), 1), A_quarter_limiters_working=round(amps_at(2 * sub, 220), 1),
                                    breaker_A=20, continuous_limit_A=16)
    rest = sum(i["W_eighth"] for i in M[k]["items"][1:])
    M[k]["tops_circuit"] = dict(A110_eighth=round(amps_at(rest, 110), 1), A220_eighth=round(amps_at(rest, 220), 1),
                                A110_expected=round(amps_at(sum(i["W_expected"] for i in M[k]["items"][1:]), 110), 1))
OUT["mains"] = M

# ------------------------------------------------------------------ 6. gain structure / limiter voltages at the AMP terminals
def lim(z, band, pad):
    k = 10 ** (pad / 20)
    need = need_vpk(z, band); nom = math.sqrt(PWR_NOM[band] * float(z))
    return dict(driver=f"DCX464-{z} {band}", pad_dB=pad, need_Vpk_at_driver=round(need, 1),
                club_peak_limiter_Vpk_at_amp=round(need * 1.41 * k, 1),          # +3 dB over the computed need
                club_rms_limiter_Vrms_at_amp=round(nom / 2 * k, 1),              # -6 dB re nominal power voltage [E]
                ambient_peak_limiter_Vpk_at_amp=round(need * 1.41 * k / 3.16, 1),  # 10 dB lower
                nominal_Vrms_at_driver=round(nom, 1))
OUT["limiters"] = dict(horn=[lim(z, b, p) for z in ("8", "16") for b in ("MF", "HF") for p in (0, 12)],
                       lowmid_per_12in=dict(club_peak_Vpk=175, club_rms_Vrms=round(math.sqrt(1000 * 8) * 0.707, 1), ambient="10 dB lower",
                                            note="[E] 12NW100 1000 W nominal assumed; peak = amp ceiling (driver limiter 179 Vpk, report 23)"),
                       sub_per_driver=dict(club_peak_Vpk=127, club_rms_Vrms=63, ambient_rms_Vrms=32, hpf="BW4 ~27-29 Hz",
                                           note="[E] after report 06: 90 Vrms sine ceiling, RMS -3 dB, 2-5 s"))

# ------------------------------------------------------------------ 7. packages
def pkg_hiss(key, z, pad):
    r = [x for x in HORN[key] if x["z"] == z and x["pad_dB"] == pad][0]
    return r
PK = []
a_r8, a_r16 = pkg_hiss("Powersoft Unica 8K8", "8", 12), pkg_hiss("Powersoft Unica 8K8", "16", 12)
b_r8, b_r16 = pkg_hiss("Flex Eight + NCx500 @ 19.2 dB", "8", 0), pkg_hiss("Flex Eight + NCx500 @ 19.2 dB", "16", 0)
PK.append(dict(name="A - one brand, DSP on board (Powersoft)", models=["1 x Quattrocanali 8804 DSP+D", "1 x Unica 8K8", "4 x 12 dB autoformer (4:1) at the horn drivers"],
    channels=12, total_rated_W=4 * 2400 + 8 * 1000,
    hiss_MF_dBSPL_1p5m=a_r8["hiss_MF"], hiss_HF_dBSPL_1p5m=a_r8["hiss_HF"], hiss_per_stack=a_r8["hiss_stack_MF_plus_HF"], hiss_MF_16ohm_driver=a_r16["hiss_MF"],
    horn_level_margin_dB=min(a_r8["level_margin_MF_dB"], a_r8["level_margin_HF_dB"]),
    lowmid_margin_vs_need_dB=LM["Powersoft Unica 8K8"]["one_12_per_ch_8ohm"]["margin_vs_need_dB"],
    sub_margin_vs_90V_dB=LM["Powersoft Quattrocanali 8804 DSP+D"]["sub_margin_vs_90V_dB"],
    price_usd=(6220 + 5208 + 200, 6692 + 9350 + 300), rack_units=2, mains=M["A"], external_dsp="none",
    upgrade_to_4_tops="add 1 x Unica 8K8 (+4 autoformers): +1U, +USD 5.2-9.4k", fan="both units fan-cooled: rack must be outside the room"))
PK.append(dict(name="B - quietest for lying/seated sessions", models=["2 x Quattrocanali 8804 DSP+D (subs; 4 x 12in)", "1 x miniDSP Flex Eight (horn DSP)",
    "2 x Hypex NCx500 stereo amp, 19.2 dB gain (horns, no pad)"], channels=12, total_rated_W=8 * 2400 + 4 * 380,
    hiss_MF_dBSPL_1p5m=b_r8["hiss_MF"], hiss_HF_dBSPL_1p5m=b_r8["hiss_HF"], hiss_per_stack=b_r8["hiss_stack_MF_plus_HF"], hiss_MF_16ohm_driver=b_r16["hiss_MF"],
    horn_level_margin_dB=min(b_r8["level_margin_MF_dB"], b_r8["level_margin_HF_dB"]),
    lowmid_margin_vs_need_dB=LM["Powersoft Quattrocanali 8804 DSP+D"]["one_12_per_ch_8ohm"]["margin_vs_need_dB"],
    sub_margin_vs_90V_dB=LM["Powersoft Quattrocanali 8804 DSP+D"]["sub_margin_vs_90V_dB"],
    price_usd=(2 * 6220 + 870 + 2 * 1095, 2 * 6692 + 870 + 2 * 1095), rack_units=7, mains=M["B"], external_dsp="miniDSP Flex Eight for the 4 horn channels (4 outputs spare for rear tops)",
    upgrade_to_4_tops="add 1 x 8804 DSP+D + 2 x NCx500 stereo: +5U, +USD 8.4-8.9k (Flex Eight already has the outputs)", fan="8804s fan-cooled (outside the room); horn amps and DSP fanless"))
PK.append(dict(name="C - lowest cost that still works", models=["3 x Dynacord L3600FD (2 for subs, 1 for the 12in pairs in parallel)", "2 x Hypex FusionAmp FA252 (one in each horn box)"],
    channels=10, total_rated_W=3 * 3600 + 2 * 300, hiss_MF_dBSPL_1p5m=None, hiss_HF_dBSPL_1p5m=None, hiss_per_stack=None, hiss_MF_16ohm_driver=None,
    hiss_note="FA252 output noise is not published: NOT computed. If it matched the NCx500 buffered figure (20 uV) it would be about %.1f dB SPL [E]" % hiss(111.1, v2dbu(20e-6)),
    horn_level_margin_dB=round(20 * L10(A["Hypex FusionAmp FA252 (plate amp, per top)"]["vpk"] / 22.0), 1),
    lowmid_margin_vs_need_dB=LM["Dynacord L3600FD"]["pair_parallel_4ohm"]["margin_rated_vs_need_dB"],
    sub_margin_vs_90V_dB=LM["Dynacord L3600FD"]["sub_margin_vs_90V_dB"],
    price_usd=(3 * 1699 + 2 * 510, 3 * 2009 + 2 * 620), rack_units=6, mains=M["C"], external_dsp="none (FIR-Drive in the L3600FD, HFD in the FA252); no network, three separate preset recalls",
    upgrade_to_4_tops="add 1 x L3600FD + 2 x FA252: +2U, +USD 2.7-3.2k", fan="L3600FD fan-cooled (outside the room); FA252 fanless but needs mains at each top"))
OUT["packages"] = PK

# FB464 passive crossover: what it changes in channel count
OUT["fb464"] = dict(spec="[D] 2-way 3.6 kHz, 18 dB/oct low-pass + 12 dB/oct high-pass, 8 or 16 ohm, for DCX464 on ME464; FB464 has lamp protection, FB464V2 has none; retailer lists 250 W RMS",
                    channels_two_tops=dict(active=8, with_fb464=6), channels_four_tops=dict(active=16, with_fb464=12),
                    hiss_change_dB=-3.0, hiss_note="[S] one amp channel instead of two per horn: per-stack hiss falls by 10log(2) = 3 dB",
                    src=["https://bcspeakers.com/en/products/crossovers/0/8/FB464V2", "https://www.bcspeakers.com/en/print/crossovers/0/8/FB464",
                         "https://www.parts-express.com/B-C-FB464-8-2-Way-3-500-Hz-Passive-Crossover-For-DCX464-8-Coaxial-Compression-Driver-294-6061"])
OUT["amplifiers"] = A
OUT["dsp_boxes"] = DSPBOX

json.dump(OUT, open("results.json", "w"), indent=1)

# ------------------------------------------------------------------ chart data
chart = dict(
    meta=dict(date="2026-12-09", note="Nothing measured. hiss = dB SPL at 1.5 m from one horn channel, method of report 24. Prices are web retailer prices in USD (range), not quotes.",
              control="reproduced 29.4 / 11.3 dB SPL"),
    packages=[dict(name=p["name"], models=p["models"], channels=p["channels"], total_rated_W=p["total_rated_W"],
                   hiss_MF_dBSPL_1p5m=p["hiss_MF_dBSPL_1p5m"], hiss_HF_dBSPL_1p5m=p["hiss_HF_dBSPL_1p5m"], hiss_per_stack_dBSPL_1p5m=p["hiss_per_stack"],
                   hiss_note=p.get("hiss_note"), price_usd_low=p["price_usd"][0], price_usd_high=p["price_usd"][1], rack_units=p["rack_units"],
                   mains_A_220V_eighth_power=p["mains"]["eighth_power"]["A220"], mains_A_110V_eighth_power=p["mains"]["eighth_power"]["A110"],
                   sub_circuit_A_220V_worst=p["mains"]["sub_circuit_220V"]["A_quarter_limiters_working"],
                   tops_circuit_A_110V_expected=p["mains"]["tops_circuit"]["A110_expected"],
                   lowmid_margin_dB=p["lowmid_margin_vs_need_dB"], sub_margin_dB=p["sub_margin_vs_90V_dB"], horn_level_margin_dB=p["horn_level_margin_dB"],
                   upgrade_to_4_tops=p["upgrade_to_4_tops"]) for p in PK],
    hiss_bars=[dict(chain=lab, hiss_MF_dBSPL_1p5m=h) for lab, h in [
        ("Control: typical DSP + 32 dB amp, 9 dB pad (report 24)", ctrl["DCX_MF_pad9"]),
        ("Mezzo 604 AD, 12 dB pad", pkg_hiss("Powersoft Mezzo 604 AD", "8", 12)["hiss_MF"]),
        ("T904 / 8804, 12 dB pad", pkg_hiss("Powersoft T904", "8", 12)["hiss_MF"]),
        ("Linea 48M10, 12 dB pad (noise est.)", pkg_hiss("Linea Research 48M10 (Dante)", "8", 12)["hiss_MF"]),
        ("Unica 8K8 Dante, 9 dB pad", pkg_hiss("Powersoft Unica 8K8", "8", 9)["hiss_MF"]),
        ("Target (whole chain -76 dBu, 9 dB pad)", ctrl["DCX_MF_chain76_pad9"]),
        ("A: Unica 8K8 Dante, 12 dB pad", a_r8["hiss_MF"]),
        ("A with 16 ohm DCX464, 12 dB pad", a_r16["hiss_MF"]),
        ("B: Flex Eight + NCx500 19.2 dB, no pad", b_r8["hiss_MF"])]],
    amplifiers=[dict(model=k, channels=a["ch"], W_8ohm=a["W8"], W_4ohm=a["W4"], W_2ohm=a["W2"], peak_V=a["vpk"], gain=a["gain"],
                     output_noise_dBu=a["noise_dbu"], noise_basis=a["noise_basis"], dsp=a["dsp"], network=a["net"], cooling=a["fan"],
                     draw_eighth_power=a["draw_1_8"], rack_units=a["ru"], price_usd_low=a["usd"][0], price_usd_high=a["usd"][1],
                     verified=a["verified"], sources=a["src"]) for k, a in A.items()],
    channel_map_recommended=dict(package="A", rows=[
        dict(amp="Quattrocanali 8804 DSP+D", ch=1, load="Sub front-left (21SW152-4, 4 ohm)", processing="HPF 27-29 Hz, LP 100 Hz, 0 ms, 0 dB"),
        dict(amp="Quattrocanali 8804 DSP+D", ch=2, load="Sub front-right", processing="as ch 1"),
        dict(amp="Quattrocanali 8804 DSP+D", ch=3, load="Sub rear-left (canceller)", processing="polarity inverted, -2.5 dB, +17.5 ms"),
        dict(amp="Quattrocanali 8804 DSP+D", ch=4, load="Sub rear-right (canceller)", processing="as ch 3"),
        dict(amp="Unica 8K8", ch=1, load="Left top, 12in A (8 ohm)", processing="100-400 Hz"),
        dict(amp="Unica 8K8", ch=2, load="Left top, 12in B (8 ohm)", processing="100-400 Hz"),
        dict(amp="Unica 8K8", ch=3, load="Left top, DCX464 mid via 12 dB autoformer", processing="400 Hz-4 kHz"),
        dict(amp="Unica 8K8", ch=4, load="Left top, DCX464 high via 12 dB autoformer + series capacitor", processing="4 kHz up"),
        dict(amp="Unica 8K8", ch=5, load="Right top, 12in A", processing="100-400 Hz"),
        dict(amp="Unica 8K8", ch=6, load="Right top, 12in B", processing="100-400 Hz"),
        dict(amp="Unica 8K8", ch=7, load="Right top, DCX464 mid via autoformer", processing="400 Hz-4 kHz"),
        dict(amp="Unica 8K8", ch=8, load="Right top, DCX464 high via autoformer + capacitor", processing="4 kHz up"),
        dict(amp="(later) second Unica 8K8", ch="1-8", load="Rear tops, same pattern", processing="-6 dB, <= 5 ms (Addendum 4)")]))
json.dump(chart, open("chart_data.json", "w"), indent=1)

# ------------------------------------------------------------------ print
print("CONTROL", OUT["control_reproduced"])
print("\nDRIVERS"); [print(" ", k, v) for k, v in OUT["drivers"].items()]
print("\nAMP NOISE / VPK"); [print(f"  {k:58s} noise {a['noise_dbu']} dBu  Vpk {a['vpk']}") for k, a in A.items()]
print("\nHORN HISS (dB SPL @1.5 m), level margin (dB) at club need")
for k, rows in HORN.items():
    print(" ", k)
    for r in rows:
        print(f"    z{r['z']:>2} pad{r['pad_dB']:>2}  MF {r['hiss_MF']:5.1f} HF {r['hiss_HF']:5.1f} stack {r['hiss_stack_MF_plus_HF']:5.1f} | margin MF {r['level_margin_MF_dB']:5.1f} HF {r['level_margin_HF_dB']:5.1f} | hiss<=11:{r['meets_hiss']} level:{r['meets_level']}" + (f" | chain {r['chain_noise_dBu']} dBu, max {r['max_Vpk']} Vpk" if 'chain_noise_dBu' in r else ""))
print("\nLOW-MID / SUB VOLTAGE"); [print(" ", k, json.dumps(v)) for k, v in LM.items()]
print("\nLOW-MID HISS", OUT["lowmid_hiss_1p5m"])
print("\nMAINS EXPECTED TOPS", OUT["mains_expected_tops"]); [print(" ", k, json.dumps(v)) for k, v in M.items()]
print("\nLIMITERS"); [print(" ", r) for r in OUT["limiters"]["horn"]]; print(" ", OUT["limiters"]["lowmid_per_12in"]); print(" ", OUT["limiters"]["sub_per_driver"])
print("\nPACKAGES")
for p in PK: print(" ", json.dumps({k: v for k, v in p.items() if k != 'mains'}))
print("\nFB464", OUT["fb464"])
