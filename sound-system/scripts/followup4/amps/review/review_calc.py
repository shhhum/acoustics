"""Independent re-derivation for review 32 (amplifiers), 2026-12-09. Nothing measured.
[D] = datasheet value typed in (URL in the review), [S] = computed here, [E] = estimate.
Written from scratch; does not import the specialist's amps_calc.py.
Run: uv run --with numpy python3 review_calc.py > review_output.txt
"""
import math, json
lg = math.log10
dBu = lambda d: 0.7746 * 10 ** (d / 20)          # volts
dBV = lambda d: 10 ** (d / 20)
def spl(sens_283, v, r=1.5, pad=0.0): return sens_283 + 20 * lg(v / 2.83) - pad - 20 * lg(r)
def psum(*x): return 10 * lg(sum(10 ** (i / 10) for i in x))
R = {}

# 0. control (report 24 recorded 29.4 and 11.3)
chain = psum(-90 + 32, -76)
R["control"] = dict(pad9_typical=round(spl(111.1, dBu(chain), pad=9), 1), pad9_chain76=round(spl(111.1, dBu(-76), pad=9), 1))

# 1. Unica 8K8 horn hiss. [D] -76 dBV(A) typ, Dante in; -72 dBV(A) analog in; default gain 32 dB
vn = dBV(-76); R["unica_noise_uV"] = round(vn * 1e6, 1); R["unica_noise_dBu"] = round(20 * lg(vn / 0.7746), 1)
R["A_hiss_MF_pad12"] = round(spl(111.1, vn, pad=12), 1)
R["A_hiss_HF_pad12"] = round(spl(111.4, vn, pad=12), 1)
R["A_hiss_stack"] = round(psum(spl(111.1, vn, pad=12), spl(111.4, vn, pad=12)), 1)
R["A_hiss_MF_pad12_analog_in"] = round(spl(111.1, dBV(-72), pad=12), 1)
R["A_hiss_MF_pad12_typ_plus3dB_unit"] = round(spl(111.1, vn, pad=12) + 3, 1)
R["A_horn_level_left_MF_dB"] = round(20 * lg(160 / 4 / 22), 1)

# 2. 16 ohm DCX464: the "1 W" assumption vs the published minimum impedances
#    [D] 8 ohm: 111.1 dB, Zmin 6.4;  16 ohm: 112.7 dB, Zmin 8.6
R["dcx16_vs_8_hiss_change_if_1W_nominal"] = round((112.7 - 3.01) - 111.1, 1)
R["dcx16_vs_8_hiss_change_if_2V83"] = round(112.7 - 111.1, 1)
R["dcx16_vs_8_Zmin_ratio_dB"] = round(10 * lg(8.6 / 6.4), 1)

# 3. Low-mid voltage on the Unica 8K8. [D] 160 Vpk max unclipped; 8 ohm: 1000 W symmetric, 1500 W max power sharing;
#    4 ohm: 1000 W symmetric, 2000 W max power sharing. 12NW100 Zmin 6.2 ohm [D].
need, lim = 153.0, 179.0
v_rated = math.sqrt(2 * 1000 * 8); v_share = math.sqrt(2 * 1500 * 8); v_share_zmin = math.sqrt(2 * 1500 * 6.2)
R["lowmid_unica"] = dict(vs_need_at_160Vpk=round(20 * lg(160 / need), 1), vs_need_at_1500W_8ohm=round(20 * lg(v_share / need), 1),
                         vs_need_at_1500W_into_Zmin=round(20 * lg(v_share_zmin / need), 1), vs_need_at_1000W_rated=round(20 * lg(v_rated / need), 1),
                         vs_driver_limit_179V=round(20 * lg(160 / lim), 1), vs_2kW_spec=round(10 * lg(1500 / 2000), 1),
                         four_12in_at_1500W_total_W=6000, amp_total_W=8000)
R["lowmid_8804_vs_need"] = round(20 * lg(175 / need), 1)
# parallel pair / sub on the Unica using the asymmetric 4 ohm figure (2000 W)
v4 = math.sqrt(2000 * 4)
R["unica_asym_4ohm"] = dict(Vrms=round(v4, 1), pair_vs_need_dB=round(20 * lg(v4 * math.sqrt(2) / need), 1), sub_vs_90V_dB=round(20 * lg(v4 / 90), 2),
                            note="specialist used the symmetric 1000 W figure: -4.7 dB and -3.1 dB")
R["sub_8804_vs_90V"] = round(20 * lg(math.sqrt(2400 * 4) / 90), 1)

# 4. Package B / fallback horn chain. [D] NCx500: 7 uV unbuffered (11.5 dB), 20 uV buffered (26.8 dB). Builder 19.2 dB step: noise unpublished [E].
dsp = dBu(20 * lg(2 / 0.7746) - 125)              # Flex Eight 2 Vrms, 125 dB(A) retailer figure (another retailer says 128)
for amp_uV in (7, 20):
    n = math.hypot(dsp * 10 ** (19.2 / 20), amp_uV * 1e-6)
    R[f"B_hiss_MF_nopad_amp{amp_uV}uV"] = round(spl(111.1, n), 1)
nB = math.hypot(dsp * 10 ** (19.2 / 20), 20e-6)
R["B_hiss_stack"] = round(psum(spl(111.1, nB), spl(111.4, nB)), 1)
R["B_max_Vpk"] = round(2 * 10 ** (19.2 / 20) * math.sqrt(2), 1); R["B_max_W_8ohm"] = round((2 * 10 ** (19.2 / 20)) ** 2 / 8, 1)
R["B_level_left_dB"] = round(20 * lg(R["B_max_Vpk"] / 22), 1)
R["B_max_cont_SPL_1m_MF"] = round(111.1 + 20 * lg(2 * 10 ** (19.2 / 20) / 2.83), 1)
# analog feed into the Flex Eight from a typical -90 dBu source (the report-24 warning case), unity through the DSP
n_an = math.hypot(dBu(-90) * 10 ** (19.2 / 20), 20e-6)
R["B_hiss_MF_if_analog_feed_minus90dBu"] = round(spl(111.1, n_an), 1)

# 5. Hiss from the 12-inch channels. Specialist used 89.4 dB/2.83 V (100-400 Hz free-field sim figure).
#    Amp noise is wideband; above the baffle step the cone is at datasheet sensitivity: 96 dB [D]. Band 20 Hz-3 kHz of 20 kHz white noise [E].
bw = 10 * lg(3000 / 20000)
n8804 = dBu(20 * lg(175 / math.sqrt(2) / 0.7746) - 108)   # [E] T904 S/N borrowed
R["n8804_dBu"] = round(20 * lg(n8804 / 0.7746), 1)
for name, v in (("unica", vn), ("8804", n8804)):
    one89 = spl(89.4, v) + bw; one96 = spl(96.0, v) + bw
    R[f"lm_hiss_{name}"] = dict(per_ch_sens89p4=round(one89, 1), per_ch_sens96=round(one96, 1), two_ch_sens96=round(one96 + 3, 1))
A_stack = psum(R["A_hiss_stack"], R["lm_hiss_unica"]["two_ch_sens96"])
B_stack = psum(R["B_hiss_stack"], R["lm_hiss_8804"]["two_ch_sens96"])
F_stack = psum(R["B_hiss_stack"], R["lm_hiss_unica"]["two_ch_sens96"])
R["whole_stack_hiss_1p5m"] = dict(A=round(A_stack, 1), B_as_specified_12in_on_8804=round(B_stack, 1), fallback_horns_NCx_12in_on_Unica=round(F_stack, 1))

# 6. Mains. [D] 8804: 1676 W / 8.2 A at 230 V at 1/8 power (1200 W out), idle 34 W. Unica: 1380 W / 12 A at 115 V at 1/8 power.
slope = (1676 - 34) / 1200.0                       # mains W per output W
def amps8804(p_out, V=220, pf=0.95): return (34 + slope * p_out) / V / pf
R["mains_8804_220V"] = dict(eighth=round(amps8804(1200), 1), quarter=round(amps8804(2400), 1),
                            at_rms_limiters_63V_all4=round(amps8804(4 * 63 ** 2 / 4), 1),
                            at_rms_limiters_63V_front_rear_minus2p5=round(amps8804(2 * 63 ** 2 / 4 * (1 + 10 ** (-0.25))), 1))
p16 = (16 * 220 * 0.95 - 34) / slope               # output W that keeps the circuit at 16 A
R["mains_8804_220V"]["Vrms_per_sub_for_16A_all_equal"] = round(math.sqrt(p16 / 4 * 4), 1)
R["mains_8804_220V"]["Vrms_front_for_16A_rear_minus2p5"] = round(math.sqrt(p16 / (2 * (1 + 10 ** (-0.25))) * 4), 1)
R["mains_unica_110V_eighth_A"] = round(12 * 115 / 110, 1)
lm_vrms = need / 10 ** (15 / 20); R["tops_expected_W_in"] = round((4 * lm_vrms ** 2 / 8 + 12) / 0.7 + 65)
R["tops_expected_A_110V"] = round(R["tops_expected_W_in"] / 110 / 0.95, 1)

# 7. Limiter table sanity (package A, 8 ohm driver, 12 dB pad = x4 volts)
R["limiters"] = dict(
    HF_peak_limiter_as_sine_Vrms_at_amp=round(56 / math.sqrt(2), 1), HF_rms_limiter_Vrms_at_amp=50,
    HF_rms_limiter_can_act=bool(50 < 56 / math.sqrt(2)),
    MF_rms_limiter_W_at_driver=round(15 ** 2 / 8, 1), MF_rms_limiter_cont_SPL_1m=round(111.1 + 20 * lg(15 / 2.83), 1),
    MF_rms_limiter_cont_SPL_1p5m=round(spl(111.1, 15), 1), MF_peak_need_as_sine_Vrms=round(22 / math.sqrt(2), 1),
    MF_rms_for_club_average_12dB_crest_Vrms_driver=round(22 / math.sqrt(2) / 10 ** (12 / 20) * math.sqrt(2), 1),
    unica_max_Vrms_at_driver_pad12=round(160 / 4 / math.sqrt(2), 1), unica_max_W_into_HF_8ohm=round((160 / 4 / math.sqrt(2)) ** 2 / 8),
    max_cont_SPL_1m_MF_through_pad=round(111.1 + 20 * lg(160 / 4 / math.sqrt(2) / 2.83), 1))

# 8. Resistor pad instead of autoformer (12 dB, 8 ohm): series 6.0, shunt 2.67 ohm
R["resistor_pad_12dB"] = dict(R_series=round(8 * (1 - 0.25), 2), R_shunt=round(8 * 0.25 / (1 - 0.25), 2), source_Z_seen_by_driver=round(1 / (1 / 6 + 1 / 2.667), 2),
                              W_in_pad_at_MF_rms_limiter_59V=round(59 ** 2 / 8 * (1 - 1 / 16)), W_in_pad_at_club_average=round((22 * 4 / math.sqrt(2) / 10 ** (12 / 20) * math.sqrt(2)) ** 2 / 8 * (15 / 16), 1))

# 9. Prices
R["price_A_usd"] = dict(specialist=(6220 + 5208 + 200, 6692 + 9350 + 300), with_8K8_listings_found_in_review=(6220 + 7957 + 200, 6692 + 9350 + 300))
print(json.dumps(R, indent=1)); json.dump(R, open("review_results.json", "w"), indent=1)
