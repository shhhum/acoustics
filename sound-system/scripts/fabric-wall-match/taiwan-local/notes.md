# Taiwan-local sourcing and test labs for a wall fabric matching Rs ~900 Pa.s/m — working notes

Date: 2026-12-23. Author: research sub-agent (Claude, Fable 5.2). Desk research only; nothing measured, no supplier
or lab contacted. Tools: WebSearch (US-based index) and WebFetch. No browser control was used.

Labels: [P] page or document itself read. [S] search-result summary only. [I] inference / my arithmetic.

## Target (given)

Wall facing matching the presented curves: Rs ~900 (window 600-1200) Pa.s/m, ~0.3 kg/m2, ~65 m at >=160 cm.
Converted, linear-flow assumption v = dP/Rs [I] (NOT published values):

| Rs Pa.s/m | mm/s at 100 Pa (ISO 9237 / CNS 5612) | mm/s at 125 Pa (ASTM D737) | cfm/ft2 at 125 Pa (= mm/s / 5.08) |
|---|---|---|---|
| 600 | 167 | 208 | 41.0 |
| 900 | 111 | 139 | 27.3 |
| 1200 | 83 | 104 | 20.5 |

## A. Result that matters most: a Taiwan lab with a published price list (TTRI)

Source: TTRI 委託試驗價目表 2026年10月公告版 (PDF, linked from
https://www.ttri.org.tw/Service/more?id=ca02dc700ebb4517be4ceb1b3b7c40c3 ; file
https://www.ttri.org.tw/ReadFileClick/?id=6226&p=Article&n=cd2593501ca242fa9a37acf40399bf07.pdf ). [P] — the
PDF was fetched by WebFetch and its text extracted with pdftotext; rows read directly.

- C1101C 透氣性 Air Permeability — sample 1 碼 (1 yd) — ASTM D737-2018; JIS L 1096:2010 8.26.1; CNS 5612
  L3081-2012; DIN 53887:1986; CNS 12915 6.27.1; ISO 9237:1995; JIS R 3420; FED-STD-191A-5450; BS 5636:1990 —
  NT$1,200 (<= 999 Pa); NT$2,000 (1000-1999 Pa); NT$3,000 (2000-2500 Pa).
- TAF-accredited item 47 / M062 透氣度: ASTM D737, CNS 5612, ISO 9237, range (0 to 850) cfm, (0 to 432)
  cm3/cm2/s. The target 20-41 cfm [I, converted] is well inside.
- C0401C 織物厚度 — 1 yd — ASTM D1777, CNS 12915, ISO 5084 etc. — NT$500.
- C0701C 布重 (現狀/標準回潮) — 1 yd — ASTM D3776, CNS 5610-1, CNS 12915 etc. — NT$500 (+200 with C.V.%).
- F0202C 消防署防焰窗簾、布幕 — 不須經水洗及乾洗者 — 2 yd — 防焰物品或其材料防焰性能試驗標準(內政部) —
  NT$3,000. F0203C (須經水洗者) 3 yd NT$8,080. F0206C 接焰次數 (as received) +NT$1,800 / 1 yd.
- K0414 防焰紡織品 FTTS-FA-015: "其他類-中華民國標準-布重 450 g/m2 以下-無水洗" 2 yd NT$3,000.
- C3504C Martindale abrasion (sandpaper) NT$2,500 base; C3503C (wool abradant) NT$700 base + per extra rubs.
- No row for sound absorption, airflow resistance, ISO 9053, ASTM C522 or 流阻 (grep of the whole text for
  聲 / 吸音 / sound / acoustic / 9053 / 流阻: none). "阻抗" hits are thermal/moisture/breathing resistance only.

Terms, from https://www.ttri.org.tw/Service/more?id=cbe1c9cb9b7b4dca8291766b828e0b9b [P]: prices NT$ per
sample incl. 5 % tax; standard job within 7 working days, urgent ~4 (x1.4), extra-urgent 2 (x1.8, some items),
one-day (x2.5); extra report copy NT$200; bilingual report +NT$150; mailing +45; sample return +60. Window:
檢測及驗證部, ext. 7028, 02-2267-0321 (土城, 新北市土城區承天路6號), service@ttri.org.tw.

TTRI is also a registered NFA flame-test body: news 2026-02-05, 防焰性能試驗機構登錄證書 dated 115.01.28,
"即日起可接受消防署防焰性能試驗作業服務" https://www.ttri.org.tw/News/news_more?id=f29b0e14ade149fc972271040f15e302 [P].
(This partly closes report 54's open point about which lab's result counts; a pass report is still not a flame
label — the label needs a certified business, per report 54.)

Cost estimate per candidate fabric [I]: 1,200 + 500 + 500 = NT$2,200 (permeability, thickness, weight);
with the NFA as-received flame test + 3,000 = NT$5,200. Five candidates ~ NT$11,000 / NT$26,000. Sample need
~1 yd per physical test, 2 yd for the flame test.

Caveat [I]: an ISO 9237 / D737 reading gives Rs only by conversion (Rs <= dP/v is the one rigorous statement,
report 60). At Rs ~900 the flow is slow (about 0.1 m/s at 100 Pa) so the linear conversion should be better than
for open speaker cloth, but that is an expectation, not a finding. Ask TTRI to report at 100 Pa AND a second
pressure (e.g. 50 or 200 Pa) to check linearity.

## B. Other labs

- SGS Taiwan (台灣檢驗科技) softlines lab: TAF-approved; address 31 Wu Chyuan Rd, New Taipei Industrial Park,
  Wugu [S, sgs.com.tw softlines page]. Air permeability not confirmed for the Taiwan lab; an SGS booking page
  lists "Air Permeability of Textile Fabrics" at HKD 1,280-5,040 (Hong Kong site, not Taiwan) [S]
  https://ticmall.sgs.com/tc/service_details/sl-windproof-apparel-test . No Taiwan fee or lead time found.
- Intertek Taiwan (全國公證檢驗), 8F, No. 423 Ruiguang Rd, Neihu, Taipei [S]. D737 not confirmed for Taipei.
  Intertek mainland promo: ASTM D737 / ISO 9237 / GB/T 5453, 0.5 x 0.5 m sample, CNY 398, 4 working days [S]
  https://www.intertek.com.cn/newslisten/11289.html — mainland price, not Taiwan.
- FTTS accredited-lab list names SGS Taiwan, BSMI 第六組, Intertek Taiwan, TTRI 檢驗部, FIRDI, ITRI, ETC
  https://www.ftts.org.tw/lab.aspx [P] (names only; scope per lab not shown).
- NTOU acoustics lab (Keelung): TAF scope = sound insulation, absorption (CNS 9056 / ISO 354 / ASTM C423), impact
  sound; airflow resistance / ISO 9053 / impedance tube NOT listed; closed to outside visits 2026-12-21 to
  2027-01-29; Line ntouslab, 0910-559-137, slab.ntou@gmail.com https://acousticslab.ntou.edu.tw/ [P].
- ISO 9053 / ASTM C522 airflow resistance: NO Taiwan lab found offering it (TTRI list has none; NTOU page has
  none; searches returned Fraunhofer IBP and Intertek York PA only). Same null as report 60.

## C. Fabrics / felts in Taiwan (part a) — essentially null

No Taiwan-sold heavy wall-covering fabric, upholstery cloth, stage velour or 3 mm felt was found with BOTH a
flame-label number and any air-permeability figure; none was found with a published air permeability at all.
Leads only:

- 富雅樂企業 (Tainan 善化), described as Taiwan's largest needle-punch nonwoven maker, founded 1973; car
  carpet, building/decoration materials incl. sound-absorbing/insulating, filtration; "高規格耐燃" claimed for
  automotive. No website, widths, weights, flame-label or permeability on the page.
  https://www.1111.com.tw/news/jobns/167931 [P, a job-bank article, not the maker's page].
- Exhibition needle-punch carpet (展覽地毯) is the obvious Taiwan product class that is ~2-3 mm, ~300 g/m2,
  2 m wide and normally flame-labelled [I, from general knowledge — NOT confirmed by any page read today;
  searches returned only regulations]. Note carpets carry the carpet label category, not curtain/布幕.
- Woven Image (EchoPanel / Mura PET felt): a catalogue is hosted on issuu under an account "chonpei"
  https://issuu.com/chonpei/docs/woven_image_catalog [S]; Taiwan agency not confirmed; EchoPanel lines are
  12 mm rigid panels 2800 x 1200 mm [S, architonic] = not a stretchable facing.
- ASTER No25 防焰系列 catalogue (issuu): polyester FR blackout curtain cloth ~150 cm [S]; page returned 404 on
  fetch. Blackout = too dense [I].
- 和友紡織 Ho Yu Textile (Taoyuan 觀音): industrial/medical/outdoor textiles; no FR interior line on the home page
  https://www.hoyu.com.tw/ [P]. Not a fit as far as shown.

## D. Mills for a made-to-permeability FR polyester (part b) — null on specifics

- No product page for inherently FR polyester woven cloth was found for 遠東新, 力麗, 南亞, 新纖, 宜進, 宏遠,
  福懋 or 聚紡. Nan Ya's fibre page shows no product list and its search returned "找不到相關資料"
  https://www.npc.com.tw/j2npc/zhtw/prod/Fiber [P]. Lealea: Changhua plant partly idled, textured-yarn lines
  kept (udn) [S].
- Taiwan FR specialists that surfaced are protective-apparel makers, not interior polyester: Nam Liong (Armortex;
  aramid / oxidised PAN / modacrylic; EN ISO 15025) [S], 久宏 Jiuh Wan [S], Taiwan K.K. (MAZIC modacrylic) [S],
  Fone Tai (acrylic/cotton FR yarn) [S].
- 台灣富綢 — polyester filament woven, press says flexible small-lot custom production; no FR mentioned [S].
- MOQ: no Taiwan mill page states a minimum. Directory listings for Taiwan polyester show 2,000-3,000 yd
  minimums [S, fibre2fashion]. Whether any mill sells 60-70 m: not established.
- FTTS-FA-015 防焰紡織品驗證規範 exists (dated 93.12.16) https://www.ftts.org.tw/standard [P]; the site shows
  no public list of certified products or companies [P].
- NFA's certified-business lookup site exists in regulation but its URL was not surfaced by search; Tainan
  publishes only yearly statistics of certified firms on data.gov.tw [S].
- MOEA factory directory (紡織業, 新北市, 調查年115) https://www.moea.gov.tw/mns/DOS/content/wHandMenuFile.ashx?file_id=40334
  returned HTTP 403 — not read.

## E. Queries used (no personal or project names)

紡織產業綜合研究所 透氣度 試驗 CNS 5612 ASTM D737 檢測費用 | TTRI 紡織所 檢測服務 收費標準 織物透氣性 |
Taiwan Textile Research Institute testing air permeability ASTM D737 ISO 9237 test fee lead time |
台灣 實驗室 流阻 氣流阻力 ISO 9053 吸音材料 測試 TAF 認可 | "流阻" 測試 服務 台灣 "ISO 9053" OR "ASTM C522" |
SGS 台灣 紡織品 測試 透氣性 ASTM D737 ISO 9237 | Intertek 全國公證 台灣 紡織品 透氣度 ASTM D737 |
防焰壁布 吸音 透氣 防焰標章 台灣 壁布 廠商 寬幅 | 防焰不織布 毛氈 3mm 防焰標章 台灣 針軋 聚酯 氈 |
台灣 毛氈 工廠 羊毛氈 聚酯氈 訂製 厚度 3mm | Taiwan polyester felt manufacturer needle punched felt 3mm flame retardant |
舞台布幕 防焰絨布 麥克絨 防焰標章 台灣 | 舞台絨布 防焰 每碼 布行 台灣 | 沙發布 防焰 台灣 麥克絨 防焰標章 傢飾布 |
吸音板 表布 防焰布 台灣 透聲布 每碼 | 布面吸音板 訂製 表布 防焰布 色卡 | 繃布 工程 台灣 壁面繃布 防焰布 |
吸音壁布 OR 透聲布 台灣 防焰 "透氣" 繃布牆 | 防焰展覽地毯 針軋 不織布地毯 防焰標章 厚度 g/m2 幅寬 |
台灣 防焰地毯 製造 針軋地毯 展覽毯 工廠 | 富雅樂企業 針軋不織布 地毯 展覽毯 防焰 |
台灣 永久防焰 聚酯 織物 布廠 防焰布 透氣度 訂製 小量 | 遠東新世紀 防焰聚酯 永久防焰 力麗 南亞 |
新光合成纖維 OR 遠東新世紀 OR 南亞塑膠 "難燃" 聚酯 | FENC flame retardant polyester filament |
Taiwan permanent flame retardant polyester yarn fabric (named mills) | Taiwan inherently flame retardant polyester fabric mill Trevira CS equivalent |
Trevira CS Taiwan weaver | site:taiwantrade.com flame retardant polyester fabric | Ho Yu Textile flame retardant |
久宏 / 開景 / 豐泰 flame retardant fabric interior | 南良 Nam Liong fire retardant fabrics |
Taiwan textile mill small order MOQ custom woven polyester | 防焰性能認證 合格廠商 名單 | 消防署 防焰資訊網 查詢 |
防焰性能試驗機構 登錄 名單 | 財團法人防焰安全中心基金會 | FTTS-FA-015 防焰紡織品 驗證 通過 廠商 |
Woven Image EchoPanel Mura 台灣 代理 | 隆美 防焰布 窗簾布 | textiles.org.tw 防燃布 難燃布.

## F. Limits

The search index is US-based and returned almost no Taiwan supplier pages (marketplaces, most .com.tw trade
sites and the NFA lookup did not surface). "Not found" = not found in this search, not "does not exist".
A phone/e-mail round to TTRI, 富雅樂 and two or three exhibition-carpet / stage-drape contractors would settle
most of section C and D in a day.
