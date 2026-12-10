# Weekly deep sweep — 7 Dec 2026

Run: `RESOLVE_CAP=150 PROBE_CAP=150 python3 .claude/skills/refresh-london-ds/discover.py --bootstrap`
(first foreground attempt hit the 10-minute tool limit during the resolve phase; re-run to completion detached, as on 12 and 19 Oct).
First sweep since 23 Oct, so the past-month window was the right one.

`215 raw -> 174 unique DS-family leads (20 agency, 132 Standard DS)` · registry-covered 78 · probed 58 · searched 48 · unresolved employers 34.
LinkedIn 429'd on page 18 (Data Scientist) and page 17 (Data Science), so the run is slightly incomplete, not empty.
The run auto-registered 22 tokens; every one was reviewed against the ATS public API (own board? UK posting?) before keeping it.

## Boards kept from the run: 13
- greenhouse `oodlefinance` (Oodle Car Finance) — own board; Data Scientist, London.
- ashby `cint` (Cint) — own board; Senior Data Scientist with London as a secondary location.
- ashby `mubi` (MUBI) — own board, London postings; Senior Data Scientist.
- ashby `refractal` (Refractal, AI security) — own board, all-London; Senior Data Scientist + Senior Data Engineer.
- ashby `arrive` (Arrive / EasyPark–RingGo group) — own board with a London posting; the "Data Scientist, Pricing" lead itself is not on the public board yet.
- ashby `hawk` (Hawk, AML/fraud AI) — own board, one London posting; its Data Scientist is Munich-based.
- smartrecruiters `entain` (Entain) — own board (284 postings, 7+ London); the two DS leads (Senior DS – MMM, Data Scientist) are LinkedIn-side, API shows no DS title yet.
- smartrecruiters `sportradar` (Sportradar) — own board, 13 London postings incl. Senior Data Scientist.
- smartrecruiters `NBCUniversal3` (NBCUniversal) — the company's main board (463 postings, London + Bedford UK); lead = Lead Data Scientist, Brentford (Sky campus).
- workable `ripjar` (Ripjar) — own board; "Data Scientist - Core Analytics", location "United Kingdom" (Cheltenham HQ; LinkedIn says Greater London).
- pinpoint `ravelin` (Ravelin) — own board, "Remote (London, UK)"; Junior Data Scientist.
- teamtailor `argusmedia` (Argus Media) — own board, 18 UK postings; Senior Data Scientist (GenAI) and Data Scientist – Generative AI, London.
- teamtailor `tailscom` (Tails.com) — own board; Data Scientist in Richmond TW9 (Greater London). NB the feed's locality is just "Richmond", which the refresh's London regex will not match — worth a location alias in `refresh_roles.py` next time.

## Boards dropped from the run: 9 (all added to `board_denylist.json`)
- greenhouse `archer56` — Archer Aviation (San Jose eVTOL), not the London "Archer" Senior Specialist DS employer.
- greenhouse `digitalfuturesacademy` — empty board; Digital Futures is a graduate hire-train-deploy academy.
- greenhouse `capgeminideutschlandgmbh` — Capgemini Germany regional board, all German cities (the lead was Capgemini UK).
- teamtailor `volter-demo` — demo-suffixed tenant; getvolter.com has no careers page to confirm it as Volter's own board.
- ashby `trustly` — Trustly (US/Swedish open banking) matched a Trust Payments lead; different company.
- workable `friendmts` — Friend MTS account exists but lists 0 jobs; nothing UK to verify.
- pinpoint `ipsos` — `ipsos.pinpointhq.com` answers but publishes no postings (`{"data": []}`).
- workday `justeat` — every CXS site slug tried returns HTTP 422 (unverifiable); the matched lead was a Senior Data *Analyst* post.
- workday `standard` — `standard.wd1` is The Standard (US insurer; 29 postings, all US), not Standard Chartered.
Deny-list re-hit this run: smartrecruiters `GoldmanSachs2` (correctly suppressed).

## Boards registered by hand (site-scoped searches): 6
- oraclehcm **Compare the Market** (`ebet.fa.em3.oraclecloud.com`, site `MK`) — Staff Data Scientist, London, posted 18 Nov 2026 (plus ML Engineer / ML Eng Manager / 2 ML Graduate posts). Resolves the lead unresolved since 10 Oct.
- workday **Betway (Super Group)** (`myhcm.wd3`, site `Betway`) — Junior Data Scientist, North London (JR13862). Resolves "Betway Global".
- workday **LexisNexis Risk Solutions** (`relx.wd3`, site `RiskSolutions`) — Senior Data Scientist II, London Wall (R114861). Also covers Cirium (alias added).
- workday **Lloyds Banking Group** (`lbg.wd3`, site `LBG_Careers`) — Lead Data Scientist currently "4 Locations" from Bristol; registered so London posts get caught.
- successfactors **Perrigo** (`careers.perrigo.com`) — parser verified: Senior Data Scientist, Integrated Business Planning + Data Science Lead, IBP, both London SW11.
- pinpoint `uktv` (UKTV, BBC Studios) — own London board; the Lead Data Scientist post that produced the "BBC Studios" lead has closed, board kept (0 DS today). Alias "BBC Studios" → UKTV.

## Manual posts added: 7 (`data/manual_posts.json`, all title-verified by GET)
- Daintta — Data Scientist, London (Breezy; 5+ yrs). Also Data Scientist Analyst, London (their analyst grade; not labelled graduate).
- Haven — Senior Data Scientist, remote-first UK (HQ Hemel Hempstead), posted 2 Sep 2026, full-time.
- Muzz — Senior Data Scientist, Aldgate London hybrid, £80k–£90k + equity (own careers page).
- Goldman Sachs — Real Estate Data Science, Vice President, London (`higher.gs.com/roles/185227`).
- Sainsbury's — Senior Data Scientist, Holborn hybrid, permanent; closing date is 7 Dec 2026, so expect the next refresh to report it closed.
- BAE Systems Digital Intelligence — NSL - Data Scientist, London (`cybercareers.baesystems.com`; SuccessFactors but a tile layout the parser does not read, so a manual post rather than a board).

Not added (live but not verifiable by GET + title): **Meta** — "Data Scientist, Analytics (Technical Leadership)" (job 1407517847676303) and "Data Scientist, Product Analytics" (1144181248272927), both London, UK, confirmed live in a headless browser; `metacareers.com` returns HTTP 400 to plain fetches and a generic `<title>`, so the manual-post verifier would never confirm them. Needs a browser-based verifier before they can be data.

## Resolved as closed / not London (no action)
- Bibby Financial Services Lead DS — closed 18 Nov (Talos360 site lists no DS). Qogita Data Scientist (LLM) — closed 22 Sep. PEI Group Principal DS — 410 Gone. PureGym Senior DS — closed 21 Oct (Dayforce portal shows no DS today).
- MarketCast (Reading), Earnix (Insurance Data Science Consultant is Boston), Keit Industrial Analytics (Harwell/Didcot), Ford (only UK DS is Dunton, Essex; Oracle board `efds.fa.em5` not registered to avoid US "Remote" false positives), Novuna (Decision Scientist is Leeds; Senior DS Newbury/Leeds/Telford), SoftServe (UK role is Principal AI Consultant), Acuity Analytics (JazzHR board has no DS), Haleon's Perrigo-like "Senior Data Scientist" lead is actually Haleon (see unresolved).
- Viator → alias to the registered `tripadvisor` Greenhouse board. "CF" = Carnall Farrar, already returned by the Workable feed (`discovered_posts.json`). QuantumBlack lead = the existing manual post (alias added).
- Recruiters mis-read as employers: Anson McCade, DataCareers, Dataworks, McGregor Boyall, Orbis Group, Saragossa, Stanton House, Women in Data (job board), MPower Plus, trg. (Tenth Revolution Group) — added to `recruiters_exclude` and to the `AGENCY` regex in `discover.py` so they stop appearing as leads.

## Still unresolved (employer's own posting not found or not fetchable)
- **Haleon** — Principal Data Scientist, Bank London (BuiltIn, ends 15 Dec 2026); Workday tenant `haleon.wd3` exists but every site slug tried returns 422.
- **TP ICAP / Parameta Solutions** — Data Scientist, London (R2234) on `tp.wd3.myworkdayjobs.com/TP-ICAP`; CXS returns 422/429.
- **IBM** — two Senior DS London leads; `careers.ibm.com` (Avature) renders only in a browser, no post URL confirmed.
- **BBC** — careers.bbc.co.uk search ignores the keyword and job pages are a JS shell; the Senior DS London URLs found in search engines look stale (redirect to new IDs, no DS in the live list).
- **Goldman Sachs** Asset & Wealth Management DS Associate (176638) — page now generic, likely closed.
- **CEERISK Consulting** (Data Scientist, Kingston upon Thames, on-site) — company site times out from the container; only aggregator copies.
- **DatacenterDynamics** (Senior DS – Forecasting & Modelling) — "Work for us" page lists no vacancies.
- **Hadte Group** (Sports Data Scientist, £43k) — reads like a sports-data recruiter; no own posting.
- **MVF**, **Muzz "Marketing Data Scientist"** (only the Senior DS above is live), **Zepz** (Greenhouse `zepzgroup` now 404), **Magic Memories** (stale LinkedIn post), **Trust Payments** (Bromley Senior DS; no board found), **Costa Coffee** (costacareers.co.uk times out), **SBS**, **Capgemini UK** (only the German Greenhouse board surfaced), **Systematic**, **McKinsey/QuantumBlack** (Akamai block, unchanged).

A `--resolve-only` pass over the same 174 leads with the updated registry and deny list: registry-covered 78 → 105, unresolved employers 34 → 33 (the 33 still include the ten recruiters above, whose `agency` flag is only recomputed on a full collection run, and the nine denied tokens' employers, which is the intended outcome). Aliases added so tier 1 matches next time: Viator, Cirium, BBC Studios, Betway Global, "QuantumBlack, AI by McKinsey", "Tails.com | B Corp", Ravelin Technology, Ipsos in the UK, "Perrigo Company plc", "Our Future Health UK".

## Notes for the next sweep
- `refresh_roles.py` SuccessFactors regex is `<a class="jobTitle-link" href=…>`; BAE's site adds extra classes and puts the country in a `section-field country` div, so it needs its own branch (or stays a manual post).
- Workday tenants that 422 on `/wday/cxs/<tenant>/<site>/jobs` (Just Eat Takeaway, Haleon, TP ICAP) need the real site slug from a browser render of the careers page.
- The Playwright bundle in this container needs `executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"`; the default launch looks for a headless-shell build that is not installed.
