# Weekly deep sweep — 28 Dec 2026

Run: `RESOLVE_CAP=150 PROBE_CAP=150 python3 .claude/skills/refresh-london-ds/discover.py --bootstrap`
(foreground; passed the 10-minute tool limit and finished in the background, ~18 min).
Brave Search answered 200 through the session proxy, so tier-2 searches ran against Brave, not DuckDuckGo.

`433 raw -> 220 unique DS-family leads (19 agency, 165 Standard DS at employers)` · registry-covered 93 · probed 82 · searched 67 · unresolved employers 52 · 27 boards proposed · 11 employer-site posts (all from the Workable feed).

## Boards proposed by the run: 27 — kept 17, dropped 10
Each token was queried on the ATS's public API (Greenhouse boards-api, Ashby posting-api, SmartRecruiters
/postings, Pinpoint /postings.json, Teamtailor /jobs.json, Workable widget, Workday CXS POST).

Kept (own board, at least one UK posting):
- teamtailor `argusmedia` (Argus Media) — London WC1X "Senior Data Scientist (GenAI)" (the other DS post is São Paulo).
- teamtailor `optimapartners` (Optima Partners) — London EC4A "Senior/Lead Health Data Scientist – Statistical Genetics".
- teamtailor `boltinsight` (Bolt Insight) — London SE1 "Product Scientist".
- teamtailor `tailscom` (Tails.com) — Richmond TW9 "Data Scientist".
- workday `cisco` (Cisco) — London "Senior Economist / Data Scientist, Technology Markets".
- workday `fractal` (Fractal) — London "Senior Decision Scientist" + 7 other London posts.
- workday `statestreet` (State Street) — London "Data Scientist & Automation Lead".
- greenhouse `cloudbeds` (Cloudbeds) — 4 UK/Remote-UK postings, no DS today.
- smartrecruiters `entain` (Entain) — 87 UK postings (retail-heavy), no DS today.
- smartrecruiters `NBCUniversal3` (NBCUniversal) — 17 UK postings, no DS today.
- ashby `fleek` (Fleek) — London "Principal Data Scientist (ML & Data Platform)".
- ashby `flock` (Flock) — London "Lead Data Scientist, Pricing".
- ashby `mubi` (MUBI) — London "Senior Data Scientist".
- ashby `hawk` (Hawk) — London "Data Scientist".
- ashby `hopper` (Hopper) — 3 Remote-UK postings (ML Engineer titles), no Standard DS today.
- ashby `sensor-tower` (Sensor Tower) — London "Data Scientist".
- pinpoint `energyaspects` (Energy Aspects) — London hybrid "Data Scientist".

Dropped and added to `board_denylist.json`:
- greenhouse `archer56` — Archer Aviation, 68 US postings; not a London Archer.
- smartrecruiters `Intuitive` — Intuitive Surgical (2 Reading sales/BA posts); the lead was Intuit.
- smartrecruiters `BAESystems3` — BAE Systems Inc US intel-analyst stub (9 US jobs), not BAE Systems Digital Intelligence.
- ashby `trustly` — Trustly (Swedish payments); the lead was Trust Payments.
- ashby `atg` — US AI lab (NYC/SF); the lead was ATG Entertainment UK.
- ashby `ntt-data-aivista` — NTT DATA AI lab, US-only postings.
- ashby `alan` — Alan (French health insurer); the lead was The Alan Turing Institute.
- workable `friendmts` — board reachable (after a 429) but 0 postings.
- pinpoint `ipsos` — account exists, 0 postings; Ipsos UK does not hire through it.
- workday `bentley` — tenant answered 422/500 to every CXS query, so no UK posting could be confirmed; the only lead was an Applied AI Scientist (Other DS-family).

Deny-list re-hits suppressed correctly this run: Melotech (ashby `melotech`).

## Boards registered from the manual site-scoped searches: 3 (+3 aliases)
Brave queries `"<employer>" "data scientist" London (site:… all eleven ATS hosts)` for the 33 non-agency unresolved employers.
- greenhouse `financialtimes33` (Financial Times, EU host) — London "Data Scientist" live; 41 London postings.
- workday `crick` → "The Francis Crick Institute" (`crick.wd3…/External`) — London "Senior Data Scientist/Biostatistician - Matthews Lab".
- oraclehcm "Sainsbury's" (`hdhe.fa.em3.oraclecloud.com`, site `CX`) — the finder returns both Nectar360 posts ("Data Scientist – Nectar360", "Senior Data Scientist – Nectar360"), London.
- aliases: "LexisNexis Risk Solutions" → RELX and "Cirium" → RELX (both hire through the `relx` Workday site already registered; the RiskSolutions sub-site is a subset of it); "Amazon Science" → Amazon (amazon.jobs handler).
- Centellic resolves to `lbresearch.pinpointhq.com`, which currently lists 0 postings — not registered; its Senior DS post was added as a manual post instead.

## Manual posts: +29 added, 2 removed (data/manual_posts.json, 47 total)
Every URL was fetched and its `<title>` names the role and a London location (Croydon for the Home Office post). Employers with no public ATS board:
AXA Group Operations (Data Scientist Expert) · BAE Systems Digital Intelligence (Data Scientist; NSL- Data Scientist) · Compare the Market (Senior DS) · Defra (SEO Spatial DS) · Dunelm (DS; Senior DS Pricing) · Goldman Sachs (Real Estate Data Science, VP) · IBM ×3 (eDV DS; Senior DS GDS & Multi-Cloud; Senior DS GenAI & AWS) · Infact (DS – Credit Risk) · QuantumBlack/McKinsey (DS – Scientific AI; DS – QuantumBlack, both new LinkedIn IDs) · Meta (DS Product Analytics; DS Analytics Technical Leadership) · Midland Credit Management (DS) · PEI Group (Principal DS) · Perrigo (Senior DS, IBP) · Slalom (Applied AI DS – Senior Consultant) · Triad Group (DS) · UK Home Office (Senior DS, Croydon) · UST (Decision Scientist) · VOIS/Vodafone (Lead DS) · Valcon (DS) · Zepz (Senior DS) · Clariti AI (DS) · CrossTech (DS) · Centellic (Senior DS).
Removed: the two QuantumBlack/McKinsey LinkedIn posts from October (IDs 4417348103, 4318542313) now return 404; replaced by the live reposts above.
Not added: Novuna "Senior Decision Scientist" is Staines-upon-Thames (not London-eligible). The 11 `discovered_posts.json` entries all come from the Workable feed (Carnall Farrar ×2, Winnow, Kroo already in manual posts; the rest are ML-engineer titles) — nothing to hand-add.

## Recruiters / out of scope (not registered, not added)
Added to the discover.py agency pattern so they stop surfacing as employers: Anson McCade, Data Idols, DataCareers, Eames Consulting, Morela Solutions, Saragossa, Star Actuarial Futures, twentyAI, Thurn Partners, Women in Data, Bodhi (Bodhi Resourcing), Hadte Group. Also skipped: trg. (likely agency, left as-is to avoid clashing with TRG Screen), CHEManager International (trade publication), Other-DS-family leads at Cantor Fitzgerald, Smartodds, Viator, CRU, Amazon Science (Applied Scientist), Qenexus.

## Still unresolved
- TDL (London "Data Scientist", LinkedIn 4500719370) — could not identify the employer behind the name; verify by hand before adding.
- Melotech — deny-listed board, Berlin-only.
- Bentley Systems — own Workday tenant unreachable from here (422/500); re-check by hand if a Standard-DS London post appears.
- Everything else from `discovered_unresolved_employers.json` is now either registered, a manual post, or classified as a recruiter above.
