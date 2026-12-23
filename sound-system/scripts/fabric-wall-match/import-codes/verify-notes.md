# Verification notes: Taiwan import rules for mainland-China wall textiles

Date: 2026-12-23. Adversarial re-check by Claude (verifier subagent). Web fetch (curl / WebFetch) and WebSearch only; no browser control, no git.

## What was re-fetched independently

| Source | Result |
|---|---|
| MW0 open-data list, https://www.trade.gov.tw/OpenData/getOpenData.aspx?oid=BBA6A9A8900F2C46 | Downloaded. SHA-256 d33e3e9b...26fa matches the researcher's `open-data-sha256.txt`. 2,515 data rows. |
| MP1 open-data list, ...oid=CF7F90DCBCD5718D | Downloaded. SHA-256 9d665e52...9f05 matches. 864 data rows, newest 1150407. |
| Live lookup https://fbfh.trade.gov.tw/fh/ap/queryCCCRegFormf.do (import, q_ieType=1) | Re-run by me; result pages stamped 2026-12-23 23:10:56 and 23:11:02. Headings 5602, 5603, 5903, 5905, 6006, 5407, 5512, 5515, 6005, 6004. |
| Small-quantity notice https://www.trade.gov.tw/Pages/Detail.aspx?nodeid=39&pid=748498 | Page HTML fetched with curl; full notice text read verbatim (not a summary). PDF attachment still not opened. |
| 臺灣地區與大陸地區貿易許可辦法 https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=Q0040002 | WebFetch; arts. 7(1) opening, 7(1)(13), 9(1) and proviso items quoted; amended 113-02-19. |
| Archived tariff CSV (Wayback 2024-11-18) | Downloaded; SHA-256 ca9eade9...2a62 matches. Duty and unit columns re-extracted. |
| Live customs hosts opendata.customs.gov.tw, portal.sw.nat.gov.tw | Connection failed for me too (HTTP 000). 2026 duty rates remain unread. |
| Authority table https://fbfh.trade.gov.tw/fh/ap/listRegAuthf.do | Fetched; C01/C02 listed under 經濟部標準檢驗局, MP1/MW0 under 經濟部國際貿易署. |

## Verdicts

Confirmed (my own live lookup plus MW0 list agree on every line):
- 5602.10 / .21 / .29 / .90.xx: blank. 5603 all lines (.11 to .94): blank. 5903 all 12 lines: blank.
- 5407.51.10, .51.20, .52: blank. 5407.53, 5407.54: MW0. 5407.61.10/.90, 5407.69.10/.90: blank.
- 5512.11.10, .11.20, .19: blank. 5515.11 / .12 / .13 / .19 (8 lines): MW0. 5513 and 5514: 40 of 40 lines MW0 (tariff file and researcher's lookup extract).
- 6005.36.10, .36.20, .37: blank. 6005.38, .39: MW0. 6005.41.10, .41.20, .42, .43, .44: MW0.
- 6006.31.10, .31.20, .32, .33, .34: MW0. 6004.10.90.00-3: MW0.
- 5905.00.10 and 5905.00.90: C02, no MW0.
- Small-quantity notice: 經濟部公告 111-08-19 經貿字第11104603570號; basis 貿易許可辦法第7條第1項第13款及第9條第1項但書第1款; chapters 25-97 industrial goods outside the 限制輸入貨品表; CIF within NT$32,000 on the whole declaration (全份進口報單); single product within 24 pieces, or within 40 kg where not countable by pieces; single product identified by model number, no splitting by size or colour; replaces 101-03-06 經授貿字第10140004370號. All read verbatim.
- Legal basis text: art. 7(1) "大陸地區物品，除下列各款規定外，不得輸入臺灣地區"; item 13 "其他經主管機關專案核准之物品"; art. 9(1) proviso item 1 "經主管機關另予公告免辦簽證之項目"; amended 113-02-19.
- Duty column 1 values match the 2024-11-18 archived file exactly (5% felt and 5603 .90 lines, 0% 5603 .10 lines, 7.5% grey wovens, 10% dyed wovens and knits, 5% grey warp knit, 8% 5903.10.30, 10% 5903.20.30 and 5903.90.30, 10% 5905). CN appears in column 2 at 0% for 5603.13.90 and 5603.94.90 in that file.
- Arithmetic: 65 x 1.6 x 0.3 = 31.2 kg; at 0.4 kg/m2 41.6 kg; 32,000 / 65 = NT$492.3 per metre.

Corrected:
- "MP1 list has zero rows under 5407" is wrong by one row: 5407.20.00.00-5EX (synthetic strip woven mats) is on the conditional list. It does not touch any subheading in scope (5407.5x / 5407.6x), so the practical conclusion stands. Zero rows under 5512, 5515, 5602, 5603, 5903, 5905, 6005, 6006 is confirmed.

Unverified (could not reach an authoritative current source):
- 2026 duty rates. Only the 2024-11-18 file was readable; amendments of 114-06-04 and 115-01-28 not checked.
- Whether the ECFA 0% rate for CN on 5603.13.90 / 5603.94.90 still applies in 2026.
- Scope of the C02 inspection for 5905 (search snippet of a Taipei regulation attachment says 限檢驗防焰壁布; no BSMI primary text read).
- Whether customs treats fabric on the roll as "不能以件數論計" (so the 40 kg limb applies) or counts rolls as pieces. The notice does not say; the tariff file's statistical units for wovens and knits are MTK and KGM, for felt and nonwovens KGM only. Net versus gross weight not stated.
- Textile exclusions from the small-quantity rule: only the 115-03-10 e-bike exclusion was found (ltn and udn press reports quoting Keelung Customs); the ministry's own exclusion notices were not located.
- The 65 m x 1.6 m x 0.3 kg/m2 job inputs are the researcher's assumptions, not checked here.

Refuted: none.

## Points the report should carry

- Paragraph 3 of the notice: goods entering under the exemption must still meet 中華民國輸出入貨品分類表, the 限制輸入貨品、海關協助查核輸入貨品彙總表 and the trade permit regulation. The exemption lifts the MW0 / MXX condition only; a C02 inspection, where it applies, is not waived by it.
- The NT$32,000 cap is the CIF total that customs assesses for the mainland goods on the whole declaration, so freight and insurance count against it.
- 6006 is "other knitted or crocheted fabrics" (in practice weft and circular knits); 6006.90.10 is blank but is not synthetic.

## Queries used

- 輸入少量大陸物品准許免辦輸入許可證之規定 修正 公告 排除適用 2026
- 輸入規定 C02 "5905" 紡織壁布 防焰 標準檢驗局 應施檢驗 壁紙 壁布
