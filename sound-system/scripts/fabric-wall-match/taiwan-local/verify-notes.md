# Verification of taiwan-local/notes.md — adversarial re-check

Date: 2026-12-23. Author: verifier sub-agent (Claude, Fable 5.2). WebFetch / WebSearch only (US index); no browser
control; nobody contacted; nothing measured. Method: re-fetched each cited source; the TTRI price-list PDF was
re-fetched by WebFetch and its text re-extracted with pdftotext (5,821 lines), rows grepped.

## Confirmed (source re-read today)

- TTRI price list, 2026-10 edition (linked from the Service page, updated 2026-10-16). Row C1101C 透氣性, 1 碼,
  ASTM D737-2018 / JIS L 1096 / CNS 5612 / DIN 53887 / CNS 12915 / ISO 9237:1995 / JIS R 3420 / FED-STD-191A-5450 /
  BS 5636: NT$1,200 (<= 999 Pa), 2,000 (1000-1999 Pa), 3,000 (2000-2500 Pa). Exact match.
- TAF item 47 M062 透氣度: ASTM D737, CNS 5612, ISO 9237; (0 to 850) cfm, (0 to 432) cm3/cm2/s. Exact match
  (850 x 0.508 = 431.8, internally consistent).
- C0401C thickness NT$500 (non-standard conditions +500); C0701C weight NT$500 (+200 with C.V.%); F0202C NT$3,000
  2 yd; F0203C NT$8,080 3 yd; F0206C +1,800 1 yd; C3504C NT$2,500 base (+500 per 1,000 rubs over 2,000);
  K0414-3 NT$3,000 2 yd. All exact.
- No row containing 吸音 / sound / acoustic / 9053 / 流阻 / C522 / 聲 in the PDF text (grep: zero hits).
- TTRI terms page: 7 working days standard; 4 days x1.4; 2 days x1.8 (some items); 1 day x2.5; prices include
  5 % tax; extra copy NT$200; bilingual +150; ext. 7028; service@ttri.org.tw; 新北市土城區承天路6號; 02-2267-0321.
- TTRI news 2026-02-05: 防焰性能試驗機構登錄證書 dated 115.01.28; NFA flame tests accepted.
- NTOU acoustics lab: insulation / absorption (CNS 9056, ISO 354, ASTM C423) / impact only; no airflow resistance;
  closed to outside visitors 2026-12-21 to 2027-01-29; Line ntouslab, 0910-559-137, slab.ntou@gmail.com.
- FTTS lab list: seven labs incl. SGS Taiwan, 全國公證, TTRI — names only.
- FTTS-FA-015 防焰紡織品驗證規範, 93.12.16 — listed.
- 富雅樂: job-bank article says largest needle-punch nonwoven maker in Taiwan, founded 1973, products incl.
  building sound-insulating/acoustic materials; "高規格耐燃" for automotive only; no specs. A re-search still found
  no maker website (a findbiz factory-register entry surfaced but was not read).
- 和友紡織: name, Guanyin Taoyuan address, +886 3 4902506, industrial/medical/outdoor, no FR line. Match.

## Arithmetic (recomputed)

Rs 600 / 900 / 1200 -> 166.7 / 111.1 / 83.3 mm/s at 100 Pa; 208.3 / 138.9 / 104.2 mm/s at 125 Pa;
41.0 / 27.3 / 20.5 cfm/ft2. All correct. NT$1,200 + 500 + 500 = 2,200; + 3,000 = 5,200. Correct.
The conversion remains a linear-flow assumption, not a published or measured value.

## Additions / corrections

1. Omitted row: F0201C 消防署防焰地毯, 1.5 碼, NT$3,000 (and TAF item 83 T001 地毯或纖維製品). If the candidate is a
   needle-punch felt / exhibition carpet, this is the applicable NFA test row, not F0202C. Cost stays NT$5,200.
2. The terms page names two TTRI sites (Tucheng and Douliu) and does not say which handles ext. 7028; the pairing
   of ext. 7028 with 02-2267-0321 is the researcher's reading, plausible but not stated.
3. "TTRI accepts NFA flame tests" is confirmed, but which NFA category a stretched wall facing falls in (布幕 vs
   other) was not checked by either pass.

## Not verified (source not reached or search-snippet only)

- SGS HK price (HKD 1,280-5,040) and Intertek mainland promo (CNY 398, 4 days): not re-fetched; non-Taiwan anyway.
- Nan Ya fibre page, fibre2fashion MOQ 2,000-3,000 yd, Nam Liong / Jiuh Wan / Taiwan K.K. / Fone Tai: not re-fetched.
- Woven Image and ASTER entries: snippet-only in the original; not re-fetched. Both are non-fits regardless.
- Exhibition-carpet class figures (~300 g/m2, 2-3 mm, 2 m): general knowledge in the original, no page; unverified.
- "No Taiwan lab offers ISO 9053": one further search (Chinese terms) again returned only Fraunhofer and standards
  bodies. Still an absence in a US index, not proof.

## Verdict

Part (c) TTRI findings are solid and reproducible from the primary document. Parts (a) and (b) are honest nulls
with correctly labelled weak leads; nothing in them was contradicted. No published Rs or permeability number for
any fabric exists in the result to check.
