# China makers / sellers of wall-facing acoustic fabric — working notes

Date: 2026-12-23. Desk research by a Claude (Fable 5.2) sub-agent; WebSearch + WebFetch only (no browser control,
no git). Nothing measured. Target: Rs ~900 (window 600-1200) Pa.s/m, ~0.3 kg/m2, >=160 cm wide, ~65 m.
Legend: [P] = I read the page itself; [S] = search-result snippet/summary only; [I] = my inference/estimate.
Conversions are linear-flow estimates: Rs = dP / v ; v[mm/s at 100 Pa] = 100000/Rs. Always marked "converted".

## Bottom line
- No mainland-China seller or maker of wall / panel facing fabric was found that PUBLISHES air permeability
  (GB/T 5453), flow resistance (GB/T 25077 / ISO 9053) or absorption data for the cloth itself. Every acoustic
  claim seen is a word in a title ("透声", "吸音") or a panel-level NRC.
- The only China-made products with a published permeability number are industrial polyester needle FILTER felts
  (not decorative, no B1). One of them converts to about the target Rs, but the test pressure is not stated.
- 1688 has a visible cluster of Guangzhou/Foshan "声学透声布 / 阻燃麻布" sellers at single-digit to low-double-digit
  CNY per m2 with 1-unit minimums; specs beyond the title could not be read (detail pages and most index pages
  returned empty / CAPTCHA wall). These are the leads worth opening in a real browser.

## Candidates (what was actually read)
1. 广州音谷声学建材有限公司 (Guangzhou; "Sound Valley") — 1688 listings
   "音谷声学透声吸音布阻燃布影音室墙面装饰布软包硬包隔音麻布厂家" https://detail.1688.com/offer/601510448998.html
   "吸音装饰布国标英标B1阻燃布透声软包布料涤纶丙纶亚麻布厂家批发" https://detail.1688.com/offer/601252024856.html
   Index page showed CNY 7.82 / m2 [P, 1688 index https://www.1688.com/chanpin/-D7E8C8BCC2E9B2BC.html, page 1 of 34].
   Title claims: B1 (国标 + 英标), polyester / polypropylene / linen-look. No gsm, width, permeability, report visible.
   Detail page: empty to fetch (not read). An English mirror (sourcing.ship4wd.com "sound valley acoustic sound
   absorbing cloth ...") gave HTTP 403; its snippet says origin Guangzhou [S].
2. 广州中孚建材有限公司 (Guangzhou) — 5 listings on the same index, e.g.
   "B1阻燃吸音板声学硬包布录音棚影院亚麻布扪布透声布吸音布软包布" https://detail.1688.com/offer/1090743349271.html
   "声学硬包布录音棚影剧院亚麻布扪布透声布吸音布软包布可阻燃装饰" https://detail.1688.com/offer/1052680990515.html
   "录音室隔音透声布料加厚棉麻布影院吸音布可阻燃扪布硬包软包布料" https://detail.1688.com/offer/1055934038053.html
   Price shown as "¥7" + "1件起订" (decimal part not legible in the fetched text) [P index]. "可阻燃" = FR optional.
   Cotton-linen ("棉麻") versions would fall under blends — check Taiwan import code (report 54, MW0).
3. 佛山市点赞声学科技有限公司 (Foshan) — "声学专用透声布 布艺吸音家庭影院KTV录音棚软硬包B1A1级防火阻燃"
   https://detail.1688.com/offer/723760843439.html ; CNY 12, 1 m2 minimum [P index]. "B1A1" in title only
   (A1 would imply glass fibre; unverified).
4. 深圳市坪山区星微儿食品商行 — "录音棚吸音布加厚影音室透声细麻布..." CNY 22.87, 1 unit
   https://detail.1688.com/offer/1070177607594.html [P index]. A reseller (trading name is a food shop).
5. Begoodtex (already in report 54): BG-297 350 g/m2 150+2 cm IFR polyester "acoustic" but also "blackout" [P];
   BG-169 "Qualitat 96110" 100 % woven glass 315 g/m2, widths 100/150/300/400 cm, EN 13501-1 A2-s1,d0 claimed,
   MOQ 1,000 m, "acoustic measurement data available" on request, none shown
   https://begoodtex.com/product/woven-fiberglass-acoustic-fabric-en13501-a2-s1d0-315gsm/ [P].
   Soundproof filter page (95 products; first 16 read) is curtains/velvets/blackouts; no permeability anywhere
   https://begoodtex.com/filter/function/soundproof-fabric/page/1/ [P].
6. Fumao Fabric (Keqiao, Shaoxing; +86 13795308071) — blog only. Mentions "Acoustic Micro: 100 % microfiber PET,
   320 gsm, NRC 0.85 on 25 mm panel", a target table "Airflow Resistivity Pa.s/m2 200-800" (unit is resistivity,
   not Rs, and not tied to a product), no width/MOQ/price https://fumaofabric.com/?p=12987 [P];
   https://fumaofabric.com/?p=2131 [P] says its lab tests ISO 9237 but gives no numbers.
7. Shanghai Sffiltech Co., Ltd. (Songjiang, Shanghai) — polyester needle-punched filter felt SFF-005:
   500 g/m2, 2.0 mm, polyester scrim, singed + calendered + heat-set, air permeability 12-16 m3/m2/min
   (test pressure NOT stated), USD 1.20-25 / m2, MOQ 100 m2
   https://sffiltech2022.en.made-in-china.com/product/KZpayqYThSrQ/China-Polyester-Needle-Punched-Felt-SFF-005-.html [P]
   Converted [I]: 12-16 m3/m2/min = 200-267 mm/s. If measured at 200 Pa -> Rs 750-1000 Pa.s/m; if 127 Pa ->
   476-635; if 100 Pa -> 375-500. Same page has a second, conflicting block (350 g/m2, 0.47 mm, 32 L/m2/s).
   No fire rating, industrial appearance, 0.5 kg/m2 not 0.3. Use: hidden resistive layer behind an open cloth, or
   a pointer that calendered felt (not plain 3 mm felt) is what reaches Rs ~900.
8. Riqi (Hangzhou) Filter Technology — polyester needle felt 400-650 g/m2, 1.7-2.05 mm, width 2150 mm,
   USD 5/m (1-499 m) to 2/m (1,000+); no permeability on page
   https://riqifilter.en.made-in-china.com/product/xsRJoOWrZhkv/China-Industrial-Filter-Cloth-Nonwoven-Needle-Felt-for-Dust.html [P]
9. Stretch / track systems: Alibaba PVC stretch-edge track profile, USD 0.30-1.50 / m, MOQ 2,000 m, track only,
   no cloth specified https://www.alibaba.com/product-introduction/Acoustic-Solution-Soundproof-Pvc-Stretch-Edge_62036664753.html [P].
   Shanghai Kingkus (factory Changshu, Jiangsu) "Cinema Sound Absorption Acoustic Panel PVC Track": fabric-wrapped
   panel, B1 (SGS claimed), USD 15-40 / m2, MOQ 100 m2, exports N. America/Europe/SE Asia; facing cloth unspecified
   https://kingkus.en.made-in-china.com/product/qsZmNWcbeXVO/China-Cinema-Sound-Absorption-Acoustic-Panel-PVC-Track.html [P]
   TianGe (Foshan brand) Alibaba page: fabric-wrapped glass-fibre panels USD 10.70-16.80 / m2, MOQ 100 m2; cloth
   unspecified; page text is third-party generated and self-inconsistent [P].

## Negative results
- 1688: only one keyword index (阻燃麻布) returned content; 吸音布, 透声布, 吸音板面料, 声学布, 影院吸音布,
  阻燃吸音布, 透声阻燃布, 涤纶针刺毡 indexes and the offer detail page returned empty bodies; a direct request
  showed a CAPTCHA ("punish") page. Not bypassed. => 1688 specs/price tiers are NOT verified.
- made-in-china search page 403; alibaba showroom page 410; ship4wd mirror 403; b2b.baidu.com timed out;
  china.org.ru TLS failure; leeyin.com is a parked domain; tiange-acoustics.com does not resolve.
- Searches (EN / 简体) for 吸音布/透声布/软包阻燃布 + 透气率/透气量/流阻/GB/T 5453/GB/T 25077: no Chinese
  product page with a number. 屏风布 (office-panel fabric) mills in 吴江/绍兴/海宁: nothing found.
- Chinese stretch-fabric acoustic wall systems (Clipso/Fabritrak/Texaa-type) with a named, specified cloth: none
  found; only track profiles and finished panels. Shanghai Foxygen "acoustic stretch ceiling film" is PVC [S].
- Automotive high-flow-resistance scrims (流阻 无纺布) from Chinese makers with published Rs: nothing found.
- Bing zh-CN scraping returned no results / irrelevant results.
- Search tool is US-only; Chinese-web coverage was poor. "Not found" = not found by this tool, not "does not exist".

## Queries used (no personal or project names)
吸音板面料 阻燃布 透气率 mm/s GB/T 5453 软包 透声布 厂家 | acoustic panel fabric China manufacturer polyester
"air permeability" mm/s flame retardant B1 | 布艺吸音板 饰面布 流阻 透气量 阻燃 B1 | 阻燃麻布 吸音板 软包 面料 |
透声布 影院 透声率 流阻 Pa·s/m | 布艺软包吸音墙面 卡条 龙骨 系统 透声阻燃布 | China stretch fabric acoustic wall system
track "airflow resistance" rayl | 涤纶针刺毡 3mm 300g 透气量 流阻 | made-in-china acoustic fabric roll |
无缝吸音 透声膜 玻纤 透声布 | 1688 吸音布 阻燃 影音室 | 屏风布 办公屏风面料 | China office partition panel fabric |
Leeyin/Tiange/Vinco acoustic fabric | 吸音布 "透气量" "mm/s" | 广州音谷声学建材 | 佛山市点赞声学科技 |
alibaba acoustic cloth product-detail | 透声布 克重 幅宽 品牌 | polyester needle punched filter felt air permeability |
涤纶针刺毡 滤料 透气量 规格表 | 汽车吸音棉 面层 无纺布 流阻 | China acoustic stretch ceiling fabric.

## Suggested next step (for the browser agent / owner)
Open the four 1688 offers above logged-in and read: 成分, 克重, 幅宽, 厚度, test-report images. Ask each seller for
a GB/T 5453 report (state pressure, 100 Pa) — target 83-167 mm/s at 100 Pa (converted from Rs 600-1200) — and the
GB 8624 / GB/T 20286 report with matching article name. Buy 1 m samples and measure before ordering 65 m.
