# Taiwan import rules for wall-facing textiles from mainland China — working notes

Date: 2026-12-23. Desk research by Claude (subagent). No browser control, no git.
Scope: CCC code, mainland-China import regulation (MW0 / MP1 / blank), duty, and the small-quantity exemption.

Legend: [P] = I read the page / file itself. [S] = search-result snippet only. [I] = my inference or arithmetic.

## 1. Sources actually reached

| What | URL | How read |
|---|---|---|
| Trade Administration live lookup 貨品輸出入規定查詢 | https://fbfh.trade.gov.tw/fh/ap/queryCCCRegFormf.do (POST, state=queryAll, q_goodCode1..5, q_ieType=1) | [P] result pages stamped 2026-12-23 23:02–23:03; extracts in `live-lookup-2026-12-23/` |
| Open data: 大陸物品不准許輸入項目 (MW0 list) | https://data.gov.tw/dataset/22674 -> https://www.trade.gov.tw/OpenData/getOpenData.aspx?oid=BBA6A9A8900F2C46 | [P] CSV, 2,515 rows, newest 實施日期 115-10-29 |
| Open data: 大陸物品有條件准許輸入項目 (MP1 list) | https://data.gov.tw/dataset/22675 -> ...oid=CF7F90DCBCD5718D | [P] CSV, 864 rows, newest 115-04-07 |
| Open data: 貨品輸出入規定資料 (統計參考用) | https://data.gov.tw/dataset/6338 -> ...oid=63377200539E3F94 | [P] CSV, newest 115-12-01 |
| Customs tariff file 海關進口稅則資料 | https://data.gov.tw/dataset/80871 -> https://opendata.customs.gov.tw/data/80871/csv.csv | live host refused TLS from this machine; read the **Wayback copy of 2024-11-18** https://web.archive.org/web/20241118023359/https://opendata.customs.gov.tw/data/80871/csv.csv [P] |
| 臺灣地區與大陸地區貿易許可辦法 (amended 113-02-19) | https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=Q0040002 | [P] via web-fetch (model-extracted text of arts. 7, 8, 9) |
| MOEA notice 111-08-19 經貿字第11104603570號 (current small-quantity rule) | https://www.trade.gov.tw/Pages/Detail.aspx?nodeid=39&pid=748498 | [P] via web-fetch (summary, not verbatim; PDF attachment not opened) |
| MOEA notice 101-03-06 經授貿字第10140004370號 (superseded) | https://www.trade.gov.tw/Pages/Detail.aspx?nodeID=39&pid=582058 | [P] via web-fetch |
| Press on 115-03-10 exclusion of e-bikes | https://udn.com/news/story/7243/9474525 | [P] |
| Customs Q&A: free-trade-zone goods may use the 111-08-19 notice | https://web.customs.gov.tw/singlehtml/1207?cntId=cus1_93383_1207 | [S] |
| Authority table for regulation codes (C01/C02 = BSMI; MP1/MW0 = Trade Administration) | https://fbfh.trade.gov.tw/fh/ap/listRegAuthf.do | [P] |

SHA-256 of the files read: `open-data-sha256.txt`. Scripts: `live.py` (runs the live lookup), `tbl.py` (extracts the result table). Merged table: `code-table.md`.

## 2. Import regulation and duty by product type

Import regulation = live lookup 2026-12-23 [P]; cross-checked against the MW0 open-data list and against the 2024-11-18 tariff file: **zero disagreements** on MW0 for every code looked up.
Duty = column 1 (the rate for WTO members, which is what mainland-origin goods pay) from the **2024-11-18 archived** official file [P]. Not re-confirmed for 2026: the live customs hosts (portal.sw.nat.gov.tw, opendata.customs.gov.tw) dropped the TLS handshake. Tariff amendments dated 114-06-04 and 115-01-28 exist (law.moj.gov.tw G0350051 attachment list [P]) and were not checked for these chapters.
No code below appears in the MP1 list.

| Product type | CCC code(s) | Mainland import reg | Col 1 duty | Notes |
|---|---|---|---|---|
| Needle-punched felt / stitch-bonded | 5602.10.00.00-0 | **blank (permitted)** | 5% | unit KGM |
| Wool felt, not coated | 5602.21.00.00-7 | **blank** | 5% | |
| Other felt, not coated | 5602.29.00.00-9 | **blank** | 5% | |
| Felt, impregnated / coated / laminated | 5602.90.90.00-4 | **blank** | 5% | |
| Nonwoven, man-made filament, 70–150 g/m2 | 5603.13.90.00-7 (.10 = insulation only) | **blank** | 5% (.10: 0%) | col 2 shows 0% for CN (ECFA) in the 2024 file |
| Nonwoven, man-made filament, > 150 g/m2 | 5603.14.90.00-6 | **blank** | 5% | |
| Nonwoven, other, 70–150 g/m2 | 5603.93.90.00-0 | **blank** | 5% | |
| Nonwoven, other, > 150 g/m2 | 5603.94.90.00-9 | **blank** | 5% | col 2 shows 0% for CN (ECFA) in the 2024 file |
| Woven, >= 85% textured polyester filament, grey / bleached | 5407.51.10 / 5407.51.20 | **blank** | 7.5% / 10% | |
| same, **dyed** (piece-dyed, one colour) | 5407.52.00.00-6 | **blank** | 10% | |
| same, **yarn-dyed** (different-coloured yarns) | 5407.53.00.00-5 | **MW0 (banned)** | 10% | |
| same, **printed** | 5407.54.00.00-4 | **MW0** | 10% | |
| Woven, >= 85% non-textured polyester filament | 5407.61.10 / 5407.61.90 | **blank** | 7.5% / 10% | no split by dyeing: yarn-dyed and printed also permitted |
| Woven, >= 85% polyester filament, other | 5407.69.10 / 5407.69.90 | **blank** | 7.5% / 10% | same |
| Woven, >= 85% polyester staple | 5512.11.10 / 5512.11.20 / 5512.19.00.00-0 | **blank** | 7.5% / 10% / 10% | 5512.19 covers dyed, yarn-dyed and printed |
| Woven polyester staple blends (< 85%) | 5515.11 / .12 / .13 / .19 (all 8 lines) | **MW0** | 7.5–10% | also 5513 and 5514 (polyester-cotton): all MW0 |
| Warp knit, synthetic, grey / bleached | 6005.36.10 / 6005.36.20 | **blank** | 5% / 10% | |
| Warp knit, synthetic, **dyed** | 6005.37.00.00-0 | **blank** | 10% | spacer mesh / tricot in one colour would normally sit here [I] |
| Warp knit, synthetic, **yarn-dyed** | 6005.38.00.00-9 | **MW0** | 10% | |
| Warp knit, synthetic, **printed** | 6005.39.00.00-8 | **MW0** | 10% | |
| Warp knit, artificial (regenerated) fibre | 6005.41–6005.44 | **MW0** (all) | — | |
| Weft / circular knit, synthetic | 6006.31.10, 6006.31.20, 6006.32, 6006.33, 6006.34 | **MW0** (all five) | 10% | |
| Knit with >= 5% elastane, > 30 cm wide, not silk | 6004.10.90.00-3 | **MW0** | — | stretch cloth |
| Textile wall coverings | 5905.00.10.00-4 (silk), 5905.00.90.00-7 (other) | **no MW0; C02** | 10% | C02 = BSMI commodity inspection. A Taipei regulation attachment says for 5905 it is limited to flame-retardant wall cloth (限檢驗防焰壁布) [S] — not read in full |
| Coated / laminated fabric, PVC on man-made fibre | 5903.10.30.00-0 | **blank** | 8% | |
| Coated / laminated, PU on man-made fibre | 5903.20.30.00-8 | **blank** | 10% | |
| Coated / laminated, other plastics on man-made fibre | 5903.90.30.00-3 | **blank** | 10% | all 12 lines of 5903 are blank |

Also looked up (context): wool woven 5111 / 5112 — all MW0 except 5111.11; quilted textile in the piece 5811 — MW0 except 5811.00.90; 6001.22 and 6001.92 (man-made pile knits) blank.

Pattern [I]: for synthetic wovens and warp knits the ban follows **how the colour got there** — piece-dyed is permitted, yarn-dyed and printed are banned — and for knits it follows **the knitting method** — warp knit permitted, weft knit banned. Felts and nonwovens are fully open.

The code customs assigns is decided by customs at declaration, not by the seller's label. Heading 5905 applies to wall coverings put up in rolls with a backing or treated on the back for pasting; plain fabric on the roll is normally classified by its construction (ch. 54, 55, 56, 60) [I, from the HS heading text; not confirmed with customs or a broker].

## 3. Small-quantity exemption — CONFIRMED from the official notice

- Legal basis [P]: 臺灣地區與大陸地區貿易許可辦法 art. 7 para. 1 item 13 (other goods specially approved by the authority) and art. 9 para. 1 proviso item 1 (items announced as exempt from licensing).
- Instrument [P]: MOEA notice of 111-08-19 (2022-08-19), 經貿字第11104603570號, 「輸入少量大陸物品准許免辦輸入許可證之規定」, effective the same day; it replaced the 101-03-06 notice 經授貿字第10140004370號.
- Content [P, web-fetch summary of the notice page]:
  - applies to mainland **industrial products, tariff chapters 25–97**, that are not on the restricted-import list and are either not opened for import (MW0) or carry a special-condition code;
  - whole import declaration CIF value **<= NT$32,000**;
  - each single product **<= 24 pieces; where pieces cannot be counted, <= 40 kg**;
  - stone (6802) and tiles (6907, 6908) must meet both limits;
  - "single product" is identified by model number; without one, by declaration line; splitting by size or colour is not allowed;
  - specific items can be excluded by separate notice. The only exclusion found: three e-bike codes from 115-03-10 [P, udn]. No textile exclusion found [S, one search].
  - no importer-qualification or frequency limit is stated on the page.
- Not read: the PDF attachment (部公告70關防版.pdf). Whether 40 kg is net or gross weight is not stated in what I read.
- Fabric is counted in MTK / KGM in the tariff file, so the 40 kg limb is the one that applies [I].

Arithmetic for this job [I]: 65 m x 1.6 m x 0.3 kg/m2 = 31.2 kg (fits under 40 kg in one declaration; at 0.35 kg/m2 it is 36.4 kg; at 0.4 kg/m2 it is 41.6 kg and does not fit). Value ceiling: NT$32,000 / 65 m = NT$492 per metre CIF including freight and insurance.

The exemption only matters for an MW0 fabric. A fabric under a blank code needs no exemption and has no quantity cap.

## 4. Negative results

- portal.sw.nat.gov.tw/APGQO/GC411 and opendata.customs.gov.tw: TLS handshake dropped (curl, Python and web-fetch all failed). Current-year duty rates therefore not read from the live official source.
- hscode.customs.gov.tw: no response.
- Web search for Taiwan duty rates by code (three queries, Chinese and English) returned only Japan / US / Mexico tariff pages.
- law.moj.gov.tw G0350051 carries only amendment PDFs, not a consolidated schedule.
- Open-data regulation file uses a code "123" on every row (import and export); its meaning was not established and it does not appear in the live lookup. Ignored.
- BSMI inspection scope for 5905 (C02): official list not found; only a snippet.
- Import VAT and customs handling fees: not researched.

## 5. Queries used

- 大陸物品 小額 輸入 免辦輸入許可證 美金 公告 臺灣地區與大陸地區貿易許可辦法 第7條 未開放 少量
- "輸入少量大陸物品准許免辦輸入許可證" 規定 經濟部 公告 3萬2000元 24件 40公斤
- 輸入少量大陸物品准許免辦輸入許可證之規定 trade.gov.tw 公告 全文 (restricted to gov domains)
- 臺灣地區與大陸地區貿易許可辦法 law.moj.gov.tw pcode 第七條
- fbfh.trade.gov.tw 貨品分類及輸出入規定查詢 大陸物品 MW0
- 海關進口稅則 5602.10.00.00 針軋不織布 國定稅率 第一欄 (and two variants for 5407.52 / 5603.94)
- 輸入規定 C02 標準檢驗局 應施檢驗 紡織壁布 5905
- 標準檢驗局 壁紙 壁布 應施檢驗 5905.00 紡織壁布
- 經濟部 公告 排除適用 "輸入少量大陸物品准許免辦輸入許可證之規定" 貨品 清單
