"""Hiss at close range, physical fit and output check of commercial reference tops.
All arithmetic is computed here; input numbers are labelled with their source.
"""
import json, math

# ---- hiss: noise voltage at the speaker terminals -> SPL ---------------------------
# SPL_noise(r) = Sens_1W1m + 20log10(Vn/2.83V) - 20log10(r)
def hiss(sens, vn_uV, r):
    return sens + 20 * math.log10(vn_uV * 1e-6 / 2.83) - 20 * math.log10(r)

DSP_NOISE_uV = 24.5   # assumption: DSP output noise -90 dBu A-wtd (typical class, not a datasheet)
cases = {
    # name: (total noise voltage at amp output, uV)
    "pro amp 32 dB gain, DSP -90 dBu in front": math.hypot(300, DSP_NOISE_uV * 40),
    "pro amp alone, 300 uV output noise": 300.0,
    "low-gain amp (14 dB, 50 uV self) + DSP": math.hypot(50, DSP_NOISE_uV * 5),
    "low-gain amp + 10 dB passive pad on HF": math.hypot(50, DSP_NOISE_uV * 5) / 10 ** 0.5,
}
drivers = {"DE250 1in on horn, 108.5 dB/1W (datasheet)": 108.5,
           "cone mid 10MD26, 100 dB/1W (datasheet)": 100.0,
           "2in-exit driver on big 500 Hz horn, ~110 dB (assumed)": 110.0}
hiss_tab = []
for dn, s in drivers.items():
    for cn, vn in cases.items():
        hiss_tab.append(dict(driver=dn, chain=cn, vn_uV=round(vn),
                             spl_1m=round(hiss(s, vn, 1.0), 1),
                             spl_1p5m=round(hiss(s, vn, 1.5), 1)))

# ---- fit of commercial tops against the 2.0 m stack rule ----------------------------
# allowed top: H <= 0.80 m on 1.2 m sub, <= 1.00 m on 1.0 m sub; W <= ~0.70, D <= ~0.72
refs = [
    # name, W, H, D (m), kg, max/peak SPL claim 1 m, source label
    ("Danley SH50", 0.711, 0.711, 0.648, 60.3, 133, "datasheet danleysoundlabs.com (28x28x25.5 in, 133 lb, 133 dB peak)"),
    ("Funktion-One Res 2 (2022 drawing 484x975)", 0.484, 0.975, None, 48, None, "datasheet F1 (dims conflict 564x1100 in 2015 sheet)"),
    ("JBL 4344", 0.635, 1.051, 0.435, 96, None, "audio-database.com (93 dB/W)"),
    ("ATC SCM150ASL Pro", 0.498, 0.884, 0.568, 75, 117, "ATC sheet via retailers (117 dB max continuous)"),
    ("KV2 ESD15", 0.450, 0.700, 0.450, 35, 129, "KV2 tech sheet dims; 129 dB from 3rd-party price list"),
    ("Klipschorn AK6", 0.794, 1.346, 0.718, 100, 121, "Klipsch spec via retailers (121 dB continuous)"),
]
fit = []
for n, w, h, d, kg, spl, src in refs:
    fit.append(dict(name=n, W=w, H=h, D=d, kg=kg, spl_claim=spl, src=src,
                    fits_0p78_top=h <= 0.80 and w <= 0.72,
                    fits_1p0_top=h <= 1.00 and w <= 0.72))

# ---- per-stack output from sensitivity + power (computed) ---------------------------
def cont_spl(sens, watts):
    return sens + 10 * math.log10(watts)
spl_calc = {
    "La Scala AL5: 105 dB/2.83V + 100 W cont / 400 W peak": [round(cont_spl(105, 100), 1), round(cont_spl(105, 400), 1)],
    "Res 2 mid band: 106 dB + 200 W": round(cont_spl(106, 200), 1),
    "Res 2 bass band: 102 dB + 400 W": round(cont_spl(102, 400), 1),
    "JBL 4344: 93 dB + 300 W (assumed amp)": round(cont_spl(93, 300), 1),
    "15NW100 vented: 97 dB + 1000 W nominal": round(cont_spl(97, 1000), 1),
    "10MD26: 100 dB + 350 W nominal": round(cont_spl(100, 350), 1),
    "12PE32: 101 dB + 250 W": round(cont_spl(101, 250), 1),
    "DE250: 108.5 dB + 60 W nominal": round(cont_spl(108.5, 60), 1),
    "12CXN76 LF: 99 dB + 350 W": round(cont_spl(99, 350), 1),
    "12CXN76 HF: 105 dB + 80 W": round(cont_spl(105, 80), 1),
}

# ---- bass-horn mouth size for the low-mid band (computed) ---------------------------
# mouth circumference ~ wavelength at cutoff (Keele rule) -> area for full space;
# /2 half space, /4 quarter space (only if the boundaries are reflective!)
mouth = {}
for fc in (80, 100, 150, 250):
    lam = 343 / fc
    a_full = lam ** 2 / (4 * math.pi)
    mouth[fc] = dict(full=round(a_full, 3), half=round(a_full / 2, 3), quarter=round(a_full / 4, 3))

res = dict(hiss=hiss_tab, fit=fit, spl_calc=spl_calc, horn_mouth_m2=mouth,
           top_face_area_m2={"0.64x0.78": round(0.64 * 0.78, 3), "0.70x1.00": 0.70})
print(json.dumps(res, indent=1))
json.dump(res, open("/private/tmp/claude-501/s/233873943112/scratchpad/tops/historian/hiss_fit_budget.json", "w"), indent=1)
