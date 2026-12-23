#!/usr/bin/env python3
"""Published-spec anchors for acoustically transparent fabrics + derived figures.

Date: 2026-12-23. Role: products. Every input number below was read from a primary
datasheet / lab report whose extracted text is in ./pdf_text/ or from the product web
page named in SOURCES. Derived columns are calculations (formulas in the functions).

Run: python3 products_calc.py   -> writes products_table.csv, derived_il.csv, camira_delta_alpha.csv
"""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
Z0 = 413.0  # Pa s/m, rho*c of air at ~20 C

# name, fibre, mass g/m2, thickness mm, Rs Pa s/m (ISO 9053-1, None if not published), source key
RS = [
    ("Kvadrat/Kinnasand Twister", "100% polyester FR", 205, 0.84, 10, "<10 (below rig range)", "kvadrat_AF6698"),
    ("Kvadrat Twin Stripe (light stripe)", "61% PES FR / 39% PES", 174, 0.59, 11, "11", "kvadrat_AF5513"),
    ("Gerriets Sheer Muslin CO", "cotton", 90, None, 12.5, "12.5", "gerriets"),
    ("Gerriets Megastretch 450", "n/s", 95, None, 34.5, "34.5", "gerriets"),
    ("Kvadrat Valenna", "100% rec. Trevira CS", 165, 0.54, 47, "47", "kvadrat_AF600796"),
    ("Gerriets Banner Material CS", "Trevira CS", 150, None, 72, "72", "gerriets"),
    ("Gerriets Theatre linen Kandel", "n/s", 300, None, 79, "79", "gerriets"),
    ("Gerriets Tristan filled cloth", "100% cotton", 200, None, 107, "107", "gerriets"),
    ("Gabriel Focus Royal", "100% NZ wool", 464, 1.61, 166, "166", "gabriel_focus_royal"),
    ("Gabriel Cura Screen", "98% rec PES / 2% PES ES", 245, 0.91, 172, "172", "gabriel_cura_screen"),
    ("Gerriets Super Canvas CS", "Trevira CS", 300, None, 212.5, "212.5", "gerriets"),
    ("Kvadrat Rhythm", "Trevira CS (50% rec.)", 207, 1.20, 221, "221", "kvadrat_AF5517"),
    ("Gerriets Gerra CS", "Trevira CS", 285, None, 250, "250", "gerriets"),
    ("Kvadrat Fiord 2", "92% wool / 8% nylon", 353, 1.03, 484, "484", "kvadrat_AF1279"),
    ("Kvadrat Punkto", "100% Trevira CS", 337, 0.78, 631, "631 (592-660)", "kvadrat_AF8083"),
    ("Gabriel Crisp", "n/s in report", 327, 0.81, 720, "720 (696-740)", "gabriel_crisp"),
    ("Kvadrat Twin Stripe (dense stripe)", "61% PES FR / 39% PES", 247, 0.53, 957, "957 (827-1116)", "kvadrat_AF5513"),
    ("Kvadrat Relate", "100% Trevira CS", None, None, 2241, "2241", "kvadrat_AF1341"),
]


def il_resistive(rs, f=None, m=None):
    """Normal-incidence free-field insertion loss of a thin sheet between two half-spaces.
    Sheet impedance Z = Rs (rigid frame) or Rs || j*w*m (limp sheet that can move, mass m kg/m2).
    Pressure transmission t = 1/(1 + Z/(2*Z0));  IL = 20*log10|1 + Z/(2*Z0)|  [dB]."""
    if f is None or m is None:
        z = rs
    else:
        jwm = 1j * 2 * np.pi * f * m
        z = rs * jwm / (rs + jwm)
    return 20 * np.log10(abs(1 + z / (2 * Z0)))


def oz_lin_yd_to_gsm(oz, width_in):
    """g/m2 = oz*28.3495 / (0.9144 m * width_in*0.0254 m)."""
    return oz * 28.3495 / (0.9144 * width_in * 0.0254)


def perm_to_rs(l_m2_s, dp):
    """ISO 9237 air permeability (l/m2/s = mm/s) at test pressure dp [Pa] -> apparent Rs = dp / v.
    Flow at ~m/s is partly inertial, so this is an UPPER bound on the low-velocity (ISO 9053) Rs."""
    return dp / (l_m2_s / 1000.0)


def main():
    rows = []
    for name, fibre, mass, thk, rs, rs_txt, src in RS:
        il_inf = il_resistive(rs)
        m = (mass or 250) / 1000.0
        rows.append([name, fibre, mass, thk, rs_txt, round(rs / Z0, 3), round(il_inf, 2),
                     round(il_resistive(rs, 100, m), 2), round(il_resistive(rs, 1000, m), 2),
                     round(il_resistive(rs, 10000, m), 2), src])
    with open(os.path.join(HERE, "derived_il.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["fabric", "fibre", "mass_gsm", "thickness_mm", "Rs_Pa_s_m_published", "Rs_over_rho_c",
                    "IL_dB_rigid_sheet_upper_bound", "IL_dB_limp_100Hz", "IL_dB_limp_1kHz", "IL_dB_limp_10kHz",
                    "source_key"])
        w.writerows(rows)
    print(f"{'fabric':38s} {'Rs':>14s} {'Rs/rc':>6s} {'ILmax':>6s} {'IL100':>6s} {'IL1k':>6s} {'IL10k':>6s}")
    for r in rows:
        print(f"{r[0]:38s} {r[4]:>14s} {r[5]:6.3f} {r[6]:6.2f} {r[7]:6.2f} {r[8]:6.2f} {r[9]:6.2f}")

    print("\nRs that gives a given upper-bound IL:  Rs = 2*Z0*(10^(IL/20)-1)")
    for il in (0.25, 0.5, 1.0, 2.0, 3.0):
        print(f"  IL {il:4.2f} dB -> Rs {2 * Z0 * (10 ** (il / 20) - 1):6.0f} Pa s/m")

    print("\noz/lin yd -> g/m2 check (66 in usable width)")
    for nm, oz in (("FR701 2100", 16.0), ("Anchorage 2335", 15.2)):
        print(f"  {nm}: {oz} oz/lin yd -> {oz_lin_yd_to_gsm(oz, 66):.0f} g/m2")

    print("\nTexaa Aeria ISO 9237 permeability -> apparent Rs (test pressure NOT stated on sheet)")
    for nm, perm in (("Aeria MR", 2096), ("Aeria GMR", 6596)):
        print(f"  {nm}: {perm} l/m2/s -> Rs <= {perm_to_rs(perm, 100):.0f} (if 100 Pa) / {perm_to_rs(perm, 200):.0f} (if 200 Pa) Pa s/m")

    print("\nParticle velocity at level vs ISO 9053-1 test velocity (0.5 mm/s): u_peak = p_peak / Z0")
    for spl in (94, 110, 120, 130):
        p = 20e-6 * 10 ** (spl / 20)
        print(f"  {spl} dB peak: p = {p:6.1f} Pa, u = {1000 * p / Z0:7.1f} mm/s  ({(p / Z0) / 0.0005:5.0f} x test velocity)")

    # Camira impedance-tube reports: alpha(fabric on 100 mm melamine) - alpha(bare melamine)
    f = [125, 250, 500, 1000, 2000, 4000]
    foam_cara = dict(zip(f, [0.274, 0.642, 0.891, 0.973, 0.987, 0.996]))
    cara = dict(zip(f, [0.347, 0.696, 0.915, 0.964, 0.996, 0.978]))
    foam_carlow = dict(zip(f, [0.286, 0.638, 0.897, 0.957, 0.992, 0.996]))
    carlow = dict(zip(f, [0.326, 0.704, 0.923, 0.928, 0.981, 0.956]))
    luciacs = dict(zip(f, [0.35, 0.73, 0.93, 0.92, 0.98, 0.95]))
    with open(os.path.join(HERE, "camira_delta_alpha.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["f_Hz", "foam_cara_run", "cara_on_foam", "delta_cara", "foam_carlow_run", "carlow_on_foam",
                    "delta_carlow", "lucia_cs_on_foam(foam appendix not extracted)"])
        print("\nCamira ISO 10534-2: alpha with fabric minus bare 100 mm melamine")
        for k in f:
            dc, dl = cara[k] - foam_cara[k], carlow[k] - foam_carlow[k]
            w.writerow([k, foam_cara[k], cara[k], round(dc, 3), foam_carlow[k], carlow[k], round(dl, 3), luciacs[k]])
            print(f"  {k:5d} Hz  Cara {dc:+.3f}   Carlow {dl:+.3f}   (Lucia CS on foam = {luciacs[k]:.2f})")


if __name__ == "__main__":
    main()
