# Weekly deep sweep — 14 Dec 2026

Run: `RESOLVE_CAP=150 PROBE_CAP=150 python3 .claude/skills/refresh-london-ds/discover.py --bootstrap`
(≈23 min; LinkedIn paging hit 429 at page 9 of "Data Science"; Adzuna/Reed keys not set).

`323 raw -> 196 unique DS-family leads (24 agency, 148 Standard DS)` · registry-covered 85 · probed 67 · searched 55 (Brave) · 25 boards proposed · 13 Workable-feed posts · unresolved employers 39.

## Boards registered: 21 (every token reviewed against the ATS public API)
Kept from the run's 25 proposals (own board + ≥1 UK posting):
- greenhouse `butternutbox` (Butternut Box) — Principal Data Scientist, London.
- ashby `cint` (Cint) — Senior Data Scientist, US/Brazil/UK; `fleek` (Fleek) — Principal DS (ML & Data Platform), London; `flock` (Flock) — Lead DS Pricing, London; `mubi` (MUBI) — Senior DS, London; `hawk` (Hawk) — Data Scientist, London.
- smartrecruiters `entain` (Entain) — Data Scientist + Senior DS (MMM), London; `NBCUniversal3` (NBCUniversal) — Lead Data Scientist, Brentford; `sportradar` (Sportradar) — Senior DS, London.
- pinpoint `youlend` (YouLend) — Senior Decision Scientist, London.
- teamtailor `argusmedia` (Argus Media) — Senior DS (GenAI), London; `optimapartners` (Optima Partners) — Senior/Lead Health DS, London; `tailscom` (Tails.com) — Data Scientist, Richmond.
- workable `ripjar` (Ripjar) — Data Scientist Core Analytics, UK (9/9 postings UK); `prevail` (Prevail) — 4/4 postings London (Applied ML Scientist; board kept, title is Other DS-family).
- workday `Cisco` (Cisco_Careers) — Senior Economist / Data Scientist, Technology Markets, London; `Fractal` — Senior Decision Scientist, London; `Visa` — own tenant, London postings (the DS lead was Cambridge/Featurespace).

Added by hand from the unresolved list:
- workable `carnallfarrar` (Carnall Farrar) — Data Scientist, London (the Workable feed already carried it; the board is now enumerated directly). Alias `CF` → Carnall Farrar.
- workday `Depop` — `etsy.wd5.myworkdayjobs.com/…/Depop_Careers` — Senior Product Data Scientist, London (the 12-month-FTC Product DS is excluded by rule).
- oraclehcm `Compare the Market` — `ebet.fa.em3.oraclecloud.com` site `MK` — Staff Data Scientist, London (hybrid).

Display names fixed: Butternut Box, Tails.com, Prevail, NBCUniversal (the run had stored LinkedIn's "| B Corp" / "Partners Limited" forms).
Aliases added (organisations already enumerated): Amazon Science → Amazon; Cirium and LexisNexis Risk Solutions → RELX (its London DS posts — Senior DS I, DS III LeapSpace — are on the relx Workday tenant); McKinsey & Company and "QuantumBlack, AI by McKinsey" → QuantumBlack (McKinsey); VOIS → Vodafone.

## Boards dropped: 7 (all added to board_denylist.json)
- greenhouse `archer56` — Archer Aviation (US); UK posts are Hampshire engineering, no UK DS; not the "Archer" behind the London NSL lead.
- ashby `trustly` — Trustly (Stockholm/London, 0 DS) is not Trust Payments, which posted the Bromley Senior DS lead.
- smartrecruiters `BAESystems3` — BAE Systems Inc. US board, 9 postings all US.
- pinpoint `ipsos` — tenant exists, 0 postings.
- workday `aalto` — Aalto University (Finland), not AALTO HAPS (Farnborough); 0 London posts.
- workable `capgemini-insurance` — 435 jobs, 0 UK; the lead's post is gone.
- workable `friendmts` — board empty (0 jobs); the lead's post is gone.
- Also denied: greenhouse `zepzgroup` (empty; Zepz moved to Hibob).

## Manual posts added: 14 (data/manual_posts.json; all title-verified this run)
- Muzz — Senior Data Scientist (£80k–£90k + equity, posted) and Data Scientist (£55k–£75k + equity, posted), Aldgate hybrid, own site.
- Dunelm — Senior Data Scientist and Data Scientist, hybrid Leicester/London, permanent, own site (posted 7 Dec).
- MVF — Senior Data Scientist, Decision Science, London (careers.mvfglobal.com is a Teamtailor custom domain; its jobs.json works but the registry handler keys on the teamtailor.com subdomain, so it is a manual post).
- IBM — Data Scientist - AI | UK Public Sector (132034), AWS Data Scientist - Public Sector (132041), Senior AI & Data Scientist – GenAI, Agentic AI & Multi-Cloud (146727); London among the locations, hybrid, employment type Regular. (48969 is closed.)
- Meta — Data Scientist, Product Analytics ×2 (1144181248272927, 4502174973433397), Data Scientist, Analytics (Technical Leadership) (1407517847676303), Data Science Manager, Core Ads Growth (2079843306024512); all London, UK.
- Vodafone — Lead Data Scientist, London (563018698347975; the VOIS lead). The "Data Scientist - Experienced" post is Budapest.
- Slalom — Applied AI Data Scientist - Senior Consultant, London/Manchester hybrid (jobId 4274).

IBM, Meta, Vodafone (Eightfold) and Slalom (Avature) serve a generic `<title>` to plain GETs (Meta answers 400), so those posts carry `"js": true` and `manual_posts.py` now re-verifies them in headless Chromium by `<title>`, `og:title` or `<h1>`. A render failure is reported as unverified, never as live.

The 13 Workable-feed posts in `discovered_posts.json` need no manual entry: Carnall Farrar and Kroo are returned by boards/feed; the rest are ML-engineer/ML-scientist titles outside Standard DS.

## Recruiters
Added to the discover.py agency pattern so they are never resolved as employers: Anson McCade, Cpl Life Sciences, DataCareers, Dataworks, Eames Consulting, GamblingCareers.com, Saragossa, Star Actuarial Futures, "Game Companies" (aggregator).

## Still unresolved (checked, nothing registrable)
- BAE Systems Digital Intelligence — own site (jobsearch.baesystems.com, JS search); the only Data Scientist post found is Frimley (123053), the London "NSL- Data Scientist" lead was not found.
- easyJet — careers.easyjet.com lists no individual DS posting (only the IT & Data area page); aggregator copies only.
- SoftServe — career.softserveinc.com renders blank headless; Lead Data Scientist 89203 location unverifiable.
- UST — ust.com job search renders blank; no ATS board found.
- Aiimi — Senior Data Scientist is Milton Keynes (Hibob board), not London.
- Novuna — Senior Decision Scientist (jid-1129) is Leeds and now 404.
- Zepz — Senior Marketing Data Scientist is live only on the TCV portfolio board; the Hibob posting renders blank; Greenhouse `zepzgroup` is empty.
- Capgemini Invent, Cirium (covered via RELX alias), Depop intern (excluded), Avetix Bio (US), Centellic, CrossTech, Triad Group, Hadte Group, 3AI, DEFRA (Civil Service Jobs, SEO grade), Slalom (now manual), trg. — no London DS board or post found this run; aggregator-only listings (freehire, bebee, jobpilot) are not registrable.
