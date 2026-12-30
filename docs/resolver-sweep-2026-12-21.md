# Weekly deep sweep — 21 Dec 2026

Run: `RESOLVE_CAP=150 PROBE_CAP=150 python3 .claude/skills/refresh-london-ds/discover.py --bootstrap`
(the foreground attempt hit the 10-minute tool limit during the resolve phase, as on 19 Oct; the run was
re-launched detached in the same session and completed in ~22 minutes. Brave Search answered every
tier-2 query — no DuckDuckGo fallback.)

`310 raw -> 183 unique DS-family leads (18 agency, 150 Standard DS)` · registry-covered 80 · probed 64 ·
searched 51 · 24 boards proposed · 9 employer-site posts (all Workable feed) · unresolved employers 37.

## Boards registered: 20

Proposed by the run and kept after checking the ATS public API (own board + at least one UK posting):
- greenhouse `butternutbox` (Butternut Box) — 47 jobs, 8 London; Principal Data Scientist, London.
- greenhouse `cloudbeds` (Cloudbeds) — remote-first; UK in several multi-country postings; Senior Data Scientist / ML Engineer (Europe).
- ashby `conveo` (Conveo) — 18 London postings; Product Data Scientist – London.
- ashby `fleek` (Fleek) — 8 London postings; Principal Data Scientist (ML & Data Platform).
- ashby `flock` (Flock) — 8 London postings; Lead Data Scientist, Pricing.
- ashby `hawk` (Hawk) — 7 London postings; Data Scientist, London.
- ashby `mubi` (MUBI) — Senior Data Scientist, London.
- ashby `zable` (Zable) — 42 UK postings; Data Scientist – UK Cards, London.
- smartrecruiters `entain` (Entain) — 82 UK postings in the first 100 (Senior Data Scientist – MMM lead).
- smartrecruiters `NBCUniversal3` (NBCUniversal) — own board, 13 UK postings; Lead Data Scientist (Brentford) lead.
- teamtailor `argusmedia` (Argus Media) — Senior Data Scientist (GenAI), London WC1X.
- teamtailor `optimapartners` (Optima Partners) — Senior/Lead Health Data Scientist, London Holborn.
- teamtailor `tailscom` (Tails.com) — Data Scientist, Richmond (London).
- workable `ripjar` (Ripjar) — 10 UK postings; Data Scientist – Core Analytics (UK).
- workday `justeat` / `justeat_careers` (Just Eat Takeaway.com) and workday `statestreet` / `Global` (State Street) —
  own tenants, London leads on the tenant itself (Senior Data Analyst R0003813; GCS Data Scientist AVP R-794433).
  **Flag:** Workday answered 429/422 to every listing call from this session (five attempts over ~15 minutes,
  WebFetch included), so the UK-posting check could not be completed here; the refresh run enumerates both and
  will confirm or empty them. Drop them if the next refresh shows no UK postings.

Added by hand from the unresolved-employer searches (step 3):
- oraclehcm **Compare the Market** — `ebet.fa.em3.oraclecloud.com`, site `CX_1` (jobs.comparethemarketcareers.com).
  Live: Senior Data Scientist (London/Peterborough, 14 Dec) and Staff Data Scientist (London, 18 Nov).
  Unresolved since 10 Oct; the public site is an Oracle HCM tenant behind a WordPress front page.
- oraclehcm **Goldman Sachs** — `hdpc.fa.us2.oraclecloud.com`, site `CX_3002` (the active "Lateral" site behind
  higher.gs.com). Keyword finder returns 30 London/UK requisitions; see manual posts for why one role is listed separately.
- successfactors **Perrigo** — `https://careers.perrigo.com`; the handler regex parses 39 results, London SW11 includes
  "Senior Data Scientist, Integrated Business Planning".
- teamtailor `centellic` (Centellic) — own board, 9 London postings, 0 DS today (the Senior Data Scientist lead has closed); kept so the next one is caught.
- aliases: "CTM Data & Electrical" → Compare the Market; "LexisNexis Risk Solutions" and "Cirium" → RELX (their
  R-number requisitions sit on the registered RELX Workday tenant); "Goldman Sachs Group" → Goldman Sachs.

## Boards dropped: 8 (all added to `board_denylist.json`)
- greenhouse `archer56` — Archer Aviation (San Jose); its only UK posts are Hampshire engineering roles, the London "Archer" DS lead is another company.
- smartrecruiters `BAESystems3` — BAE Systems Inc. (US), 9 US posts, 0 UK; not BAE Systems Digital Intelligence.
- smartrecruiters `Intuitive` — Intuitive Surgical, matched an Intuit lead; 0 UK.
- ashby `trustly` — Trustly (Sweden), matched a Trust Payments (Bromley) lead; no DS post.
- workable `capgemini-insurance` — Capgemini FS unit board, 441 jobs, 0 UK; the London Data Scientist lead has closed.
- workable `friendmts` — Workable 429 on every attempt; the lead post now shows the generic board title (closed).
- pinpoint `ipsos` — `postings.json` returns no data; the site is a register-your-interest talent pool.
- workday `bentley` — `bentley.wd503/staff` is Bentley University (MA), not Bentley Systems.

Deny-list re-hit suppressed correctly: ashby `melotech`.

## Manual posts added: 2 (`data/manual_posts.json`)
- **Goldman Sachs — Real Estate Data Science, Vice President** (London) —
  `hdpc.fa.us2.oraclecloud.com/.../sites/CX_3002/job/185227` (vanity: higher.gs.com/roles/185227). Live by
  requisition-detail API and page; it is not returned by the Oracle "data scientist" keyword finder the handler
  uses, so it is listed here. Five other higher.gs.com DS requisitions from search (176638, 147522, 160562,
  169292 …) are closed.
- **Daintta — Data Scientist** (London, hybrid London/Cheltenham) — `daintta-ltd.breezy.hr/p/691025d4e0be01-data-scientist`,
  published 17 Dec; Breezy HR has no refresh handler. Government-sector consultancy employer, not an agency.

Not added: the 9 `discovered_posts.json` entries are Workable-feed posts (Kroo already a manual post; the rest are
ML-engineer / research titles outside Standard DS). PEI Group Principal Data Scientist (£150–200k, London) —
`careers.pei.group/vacancies/415` now returns "Vacancy Not Found". Sainsbury's Nectar360 Senior Data Scientist —
all twelve `sainsburys.jobs/jobs/description/<id>` URLs from search return 404 and the site search ignores the
query, so no verifiable URL.

## Code changes made for this sweep
- `role_taxonomy.py`: bank-grade Data Science titles ("Real Estate Data Science, Vice President",
  "Risk Data Science – Associate") now classify Standard DS (grade after the discipline); tests 45/45.
- `manual_posts.py`: falls back to `og:title` when `<title>` is a generic site name (Oracle HCM pages), otherwise
  the Goldman post would be reported closed on every refresh.
- `discover.py`: eight more agencies in the AGENCY regex (Anson McCade, Cpl Life Sciences, DataCareers, Eames
  Consulting, Morela Solutions, Saragossa, Star Actuarial Futures, Women in Data).

## Searches run (step 3) — outcomes
Resolved: Compare the Market (Oracle HCM), Goldman Sachs (Oracle HCM + manual post), Perrigo (SuccessFactors),
Daintta (Breezy, manual post), Cirium / LexisNexis Risk (alias → RELX Workday).
No live London DS post: Earnix (only PS consultant roles), Bibby Financial Services (analyst/engineer only),
Ford (data scientists are Dearborn/India; Dunton has engineer/analyst), Costa Coffee (Associate Data Science
Analyst, St Albans), BBC Studios (careers.bbc.co.uk RSS for "data scientist London" returns no DS role), CEERISK
(no listings), DatacenterDynamics (Learning Architect only), Acuity Analytics / Ascent (JazzHR board lists no DS role
today), UST (no London post found), Qogita (Data Scientist LLM/Economics posts closed; no public ATS — site is
Cloudflare-gated), Betway (Junior Data Scientist lead; Workday `myhcm`/`Betway` site answers but 0 "data scientist"
and the listing call 429s — re-check next sweep before registering), PureGym (Dayforce portal, no readable
API; posting 66593 is "Data Engineering Manager"), MarketCast (Reading-based, no own ATS found).
Blocked from this session: Meta (metacareers job IDs all 404 to scripts), IBM (SPA), McKinsey/QuantumBlack (known),
Haven (`careers.haven.com` does not resolve through the session proxy), SBS/74Software (`careers-sbs.icims.com`
does not resolve), Vodafone/VOIS (`opportunities.vodafone.com` 403; Lead Data Scientist is Newbury/Paddington).

## Still unresolved (for next sweep)
Amazon Science (amazon.jobs has a JSON search API — a candidate enumerator, not added), BAE Systems Digital
Intelligence (UK board not on SmartRecruiters' public API), Betway, CRU, Dunelm (Senior Data Scientist Pricing,
Leicester/London — no ATS found), Hadteg, IBM, Infact, Meta, Midland Credit Management, PureGym, QuantumBlack,
Sainsbury's / Nectar360, SBS, Slalom, TDL, Triad Group, UST, VOIS, Zepz, DEFRA (Civil Service Jobs, no API),
The Alan Turing Institute (Research Scientist — Other DS-family). Recruiter leads (Anson McCade, Cpl, DataCareers,
Eames, Morela, Saragossa, Star Actuarial, Women in Data, CrossTech, trg.) are now filtered by the AGENCY regex.
