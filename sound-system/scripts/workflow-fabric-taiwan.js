export const meta = {
  name: 'taiwan-acoustic-fabric',
  description: 'Research acoustically transparent fabric (Duvaltex / Guilford of Maine alternatives) obtainable in Taiwan, then verify claims',
  phases: [{ title: 'Search' }, { title: 'Verify' }],
}
const COMMON = `Context: a small private sound room / listening venue being built in Taiwan needs an acoustically transparent fabric "skin" - for stretching over rockwool wall absorbers and possibly over loudspeaker fronts. The reference product is Duvaltex (formerly Guilford of Maine) FR701 / Anchorage acoustic panel fabric. We want the best alternatives a buyer IN TAIWAN can actually obtain, in modest quantity (roughly 30-150 m).
Use web search (load WebSearch via ToolSearch if it is deferred; use the web-fetch ability if you have it) in both English and Traditional Chinese. Do NOT include any personal or project names in queries. Report only what you found on a page: for every product or supplier give the URL you saw it on. Mark anything you could not confirm as unconfirmed. Do not invent prices, specs or distributors. Prefer primary sources (manufacturer / distributor pages) over forums.
For each candidate capture where available: maker, product name, fibre, weight (g/m2), width, acoustic data (airflow resistance / NRC of fabric / stated acoustic transparency), fire rating (Taiwan 防焰標章 / CNS, ASTM E84, EN 13501, BS 5867), price, minimum order, how to buy in Taiwan, URL.`
const ANGLES = [
  { key: 'tw-local', prompt: `Find Taiwan-made or Taiwan-stocked acoustic panel fabrics sold by Taiwanese acoustic material suppliers. Search terms such as 吸音布, 透聲布, 吸音板布料, 吸音棉包布, 防焰吸音布, 聲學布, 音響室 布料, 吸音板 表布. Identify named suppliers, the fabric they sell, and whether it has the Taiwan fire-retardant mark (防焰標章).` },
  { key: 'intl-distributors', prompt: `Find which international acoustic / contract fabric brands have a distributor or showroom in Taiwan and which of their fabrics are acoustically transparent: Camira (Lucia, Cara, Blazer Lite), Kvadrat, Gabriel, Création Baumann, Vescom, Carnegie (Xorel), Maharam, Guilford of Maine / Duvaltex itself, Acoustical Solutions, Texaa, Svensson. For each, find the Taiwan agent (name and URL) or state that none was found.` },
  { key: 'speaker-cloth', prompt: `Find acoustically transparent loudspeaker grille cloth obtainable in Taiwan: local sellers (喇叭網布, 音箱網布, 喇叭布, 透聲網布 on Taiwanese shops and marketplaces such as Ruten, Shopee Taiwan, PChome, local hi-fi parts stores), and imports that ship to Taiwan (Acoustone, Akustikstoff.com, Mellotone, Parts Express). Note which publish measured transmission loss or frequency response data, and their widths and prices.` },
  { key: 'projection-and-mills', prompt: `Two things. (a) Acoustically transparent woven fabrics from cinema / AV suppliers available in Taiwan (透聲幕 fabric, acoustically transparent screen or wall fabric, home-theatre stretch wall systems such as 軟包 / fabric track systems 布藝軟膜 / 吸音軟包 installers in Taiwan) and what fabric they use. (b) Taiwanese textile mills or fabric markets (e.g. Yongle Fabric Market 永樂布市, mills making flame-retardant polyester such as Trevira CS equivalents, 防焰布 manufacturers) where a plain open-weave flame-retardant polyester could be bought by the metre, with product names.` },
  { key: 'criteria', prompt: `Establish the selection criteria with sources: what makes a fabric acoustically transparent (published specs of Guilford of Maine / Duvaltex FR701 and Anchorage: fibre, weight, width, fire rating, any airflow resistance or NRC data), the practical "blow-through" test and its limits, recommended airflow resistance range for facing an absorber versus covering a loudspeaker, and Taiwan fire regulations for interior fabric finishes in assembly / commercial spaces (防焰性能認證, 防焰標章, CNS standards, which spaces require it). Cite URLs.` },
]
const SCHEMA = { type: 'object', properties: {
  candidates: { type: 'array', items: { type: 'object', properties: {
    maker: { type: 'string' }, product: { type: 'string' }, type: { type: 'string' },
    fibre_weight_width: { type: 'string' }, acoustic_data: { type: 'string' }, fire_rating: { type: 'string' },
    price_moq: { type: 'string' }, how_to_buy_in_taiwan: { type: 'string' }, url: { type: 'string' },
    confirmed: { type: 'boolean' }, notes: { type: 'string' } }, required: ['maker', 'product', 'url', 'confirmed'] } },
  other_findings: { type: 'array', items: { type: 'object', properties: { claim: { type: 'string' }, url: { type: 'string' } }, required: ['claim'] } },
  not_found: { type: 'array', items: { type: 'string' } },
}, required: ['candidates'] }
const VSCHEMA = { type: 'object', properties: {
  verdicts: { type: 'array', items: { type: 'object', properties: {
    maker: { type: 'string' }, product: { type: 'string' }, verdict: { type: 'string', enum: ['confirmed', 'partly', 'refuted', 'unverifiable'] },
    what_checked: { type: 'string' }, corrections: { type: 'string' }, url: { type: 'string' } }, required: ['product', 'verdict', 'what_checked'] } },
}, required: ['verdicts'] }
const results = await pipeline(
  ANGLES,
  a => agent(`${COMMON}\n\nYour angle: ${a.prompt}`, { label: `search:${a.key}`, phase: 'Search', schema: SCHEMA }),
  (r, a) => (r && r.candidates && r.candidates.length)
    ? agent(`You are an adversarial fact-checker. Another researcher reported these acoustic-fabric candidates and findings for a buyer in Taiwan. For each candidate, open the cited URL (and search independently if it fails) and check: does the product exist as described, are the quoted specs / fire rating / price actually on a page, and is the stated way of buying it in Taiwan real (a named Taiwan seller or shipping to Taiwan)? Default to "unverifiable" when you cannot see the evidence. Give corrections. Do not put personal or project names in queries.\n\n${JSON.stringify(r)}`,
        { label: `verify:${a.key}`, phase: 'Verify', schema: VSCHEMA })
        .then(v => ({ angle: a.key, found: r, verdicts: v }), e => ({ angle: a.key, found: r, error: e.message }))
    : { angle: a.key, found: r, verdicts: null }
)
return results.filter(Boolean)