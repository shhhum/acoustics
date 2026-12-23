export const meta = {
  name: 'china-acoustic-fabric-import',
  description: 'Research China-made acoustically transparent fabric importable to Taiwan and the fire-certification issues, then verify claims',
  phases: [{ title: 'Search' }, { title: 'Verify' }],
}
const COMMON = `Context: a small private sound room / listening venue being built in Taiwan needs an acoustically transparent fabric "skin" - stretched over rockwool wall absorbers and possibly over loudspeaker fronts - in modest quantity (roughly 30-150 m). The reference product is Duvaltex (formerly Guilford of Maine) FR701 / Anchorage. The buyer is open to importing from mainland China but is worried about fire-safety testing and certification.
Use web search (load WebSearch via ToolSearch if it is deferred; use the web-fetch ability if you have it) in English, Simplified and Traditional Chinese. Do NOT include any personal or project names in queries. Report only what you found on a page, with the URL. Mark anything unconfirmed as unconfirmed. Do not invent prices, specs, certificates or suppliers. Prefer primary sources (manufacturer pages, government / regulator pages) over forums and marketplaces' auto-generated text.`
const ANGLES = [
  { key: 'cn-makers', prompt: `Find named mainland-China manufacturers of acoustically transparent panel fabric / acoustic wall fabric (吸音板面料, 声学面料, 透声布, 阻燃吸音布, 软包面料 阻燃, 影院透声布, "acoustic fabric" FR polyester, Guilford of Maine FR701 equivalents / copies). For each: company, product name, fibre, weight, width, any acoustic data, which fire standards they claim (GB 8624 B1, GB 20286, ASTM E84 Class A, EN 13501-1, BS 5867, NFPA 701) and whether a test report from a named lab (SGS, Intertek, TUV, CNAS lab) is shown, price, minimum order, whether they export small quantities, URL.` },
  { key: 'cn-marketplaces', prompt: `Find what is realistically purchasable in small quantity from China and shippable to Taiwan: acoustic fabric and speaker grille cloth listings on Alibaba, 1688, Taobao (and Taobao direct shipping to Taiwan / 淘寶集運), Made-in-China. Give typical price per metre, widths, minimum order, and how sellers document flame retardancy. Also note well-known named China speaker-grille-cloth or cinema acoustically-transparent fabric makers. State clearly what could not be confirmed from a page you saw.` },
  { key: 'tw-fire-import', prompt: `Establish, from official or authoritative Taiwan sources (內政部消防署 National Fire Agency, 消防法 Fire Services Act article 11, 防焰性能認證實施要點, 防焰標示, 財團法人消防安全中心基金會, 中華民國防焰協會 / TFRA, CNS 10285), exactly: (1) which premises must use flame-retardant-certified curtains / drapes / wall fabric (布幕, 窗簾, 展示用廣告板 etc.) and whether fabric stretched over a wall absorber or used as a wall covering counts as a 防焰物品 or instead falls under building interior finish rules (建築技術規則 耐燃材料 耐燃一級/二級/三級, CNS 14705); (2) whether an imported fabric with only a foreign test report (GB 8624, ASTM E84, NFPA 701, EN 13501) is accepted, or whether it must be tested in Taiwan and carry the 防焰標章 via a registered importer / 防焰性能認證 holder; (3) the process, cost and time for testing an imported fabric in Taiwan (which labs, sample size), if published; (4) whether a private, non-public residential-type room is exempt. Quote the rule text briefly and cite URLs.` },
  { key: 'tw-import-practical', prompt: `Find the practical side of importing fabric from mainland China into Taiwan in small quantity: whether polyester woven fabric from China is permitted to import (Taiwan restricts some mainland-China goods - check the 大陸物品 import permission lists / Bureau of Foreign Trade 國際貿易署 for woven polyester fabric HS 5407 / 5512 etc.), import duty and VAT rates, low-value parcel rules, and any labelling requirement. Also find whether any Taiwan-based reseller already imports China-made flame-retardant acoustic fabric with a Taiwan 防焰標章 (so the buyer need not self-certify). Cite URLs; say plainly what you could not confirm.` },
]
const SCHEMA = { type: 'object', properties: {
  candidates: { type: 'array', items: { type: 'object', properties: {
    maker: { type: 'string' }, product: { type: 'string' }, specs: { type: 'string' }, acoustic_data: { type: 'string' },
    fire_claims: { type: 'string' }, test_report_shown: { type: 'string' }, price_moq: { type: 'string' },
    ships_to_taiwan: { type: 'string' }, url: { type: 'string' }, confirmed: { type: 'boolean' }, notes: { type: 'string' } },
    required: ['maker', 'product', 'url', 'confirmed'] } },
  findings: { type: 'array', items: { type: 'object', properties: { claim: { type: 'string' }, evidence_quote: { type: 'string' }, url: { type: 'string' }, confidence: { type: 'string' } }, required: ['claim'] } },
  not_found: { type: 'array', items: { type: 'string' } },
}, required: ['findings'] }
const VSCHEMA = { type: 'object', properties: {
  verdicts: { type: 'array', items: { type: 'object', properties: {
    item: { type: 'string' }, verdict: { type: 'string', enum: ['confirmed', 'partly', 'refuted', 'unverifiable'] },
    what_checked: { type: 'string' }, corrections: { type: 'string' }, url: { type: 'string' } }, required: ['item', 'verdict', 'what_checked'] } },
}, required: ['verdicts'] }
const results = await pipeline(
  ANGLES,
  a => agent(`${COMMON}\n\nYour angle: ${a.prompt}`, { label: `search:${a.key}`, phase: 'Search', schema: SCHEMA }),
  (r, a) => r
    ? agent(`You are an adversarial fact-checker. Another researcher reported the candidates and findings below about China-made acoustic fabric and Taiwan fire / import rules. For each candidate and each finding, open the cited URL (search independently if it fails) and check whether the page really says that. Be strictest on regulatory claims: check them against the official rule text and say when a claim is an inference rather than stated. Default to "unverifiable" when you cannot see the evidence. Give corrections. Do not put personal or project names in queries.\n\n${JSON.stringify(r)}`,
        { label: `verify:${a.key}`, phase: 'Verify', schema: VSCHEMA })
        .then(v => ({ angle: a.key, found: r, verdicts: v }), e => ({ angle: a.key, found: r, error: e.message }))
    : null
)
return results.filter(Boolean)