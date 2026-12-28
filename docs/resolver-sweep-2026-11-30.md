# Weekly deep sweep — 30 Nov 2026

Run: `RESOLVE_CAP=150 PROBE_CAP=150 python3 .claude/skills/refresh-london-ds/discover.py --bootstrap`
(foreground; ~16 min — the tool moved it to the background at the 10-minute limit but it ran to completion).

`365 raw -> 202 unique DS-family leads (25 agency, 152 Standard DS at employers)` · registry-covered 87 · probed 67 · searched 56 · unresolved employers 38 · 26 boards proposed · 14 Workable-feed employer-site posts (already returned by the feed; no manual action).

Note: Workday's public API returned HTTP 429 to every tenant for the whole session (three spaced retries, 75 s apart),
so no Workday tenant could be verified this week — see "Pending" below.

## Boards registered: 17 (14 run-proposed tokens + 3 found by search; each queried on the ATS public API; own board + ≥1 UK posting)
- greenhouse `butternutbox` (Butternut Box) — 40 posts, London ×4; "Principal Data Scientist", London.
- greenhouse `oodlefinance` (Oodle Car Finance) — 4 posts, London/Manchester; "Data Scientist", London.
- ashby `cint` (Cint) — 6 posts; "Senior Data Scientist" US/Brazil/United Kingdom.
- ashby `refractal` (Refractal) — 30 posts, London ×16; "Senior Data Scientist", London.
- ashby `edited` (EDITED) — 7 posts, London Office ×3; "Junior Data Scientist", London.
- teamtailor `argusmedia` (Argus Media) — 62 posts; "Senior Data Scientist (GenAI)" London (the other DS posts are São Paulo).
- teamtailor `tailscom` (Tails.com) — 4 posts; "Data Scientist", Richmond (London).
- teamtailor `volter-demo` (Volter) — slug contains "demo" but it is Volter's live board (6 real posts); "Data Scientist", London.
- smartrecruiters `entain` (Entain) — 318 posts, London ×15+; "Data Scientist", London.
- smartrecruiters `sportradar` (Sportradar) — 105 posts, London ×19; "Senior Data Scientist", London.
- workable `prevail` (Prevail Partners) — 10 posts, London ×6; "Applied Machine Learning Scientist", London (Other DS-family, but own UK board).
- workable `ripjar` (Ripjar) — 9 posts, UK/Cheltenham/London; "Data Scientist - Core Analytics", UK.
- pinpoint `transferroom` (TransferRoom) — 2 posts incl. London (no DS post live today; the LinkedIn "Senior Data Scientist" lead is not on the board).
- pinpoint `ravelin` (Ravelin) — 6 posts; "Junior Data Scientist", Remote/London.
- oraclehcm `Sainsbury's` (host `hdhe.fa.em3.oraclecloud.com`, site `CX`) — finder returns "Data Scientist" and "Senior Data Scientist", London (both posted 20 Nov).
- successfactors `Perrigo` (`https://careers.perrigo.com`) — "Senior Data Scientist, Integrated Business Planning" and "Data Science Lead, IBP", London SW11.
- successfactors `Capgemini` (`https://careers.capgemini.com`) — own site, UK postings; 170+ "data scientist" hits are all non-UK today, the London lead resolved to the German board (denied below). Registered so a future London post is caught (the enumerator reads page 1 only).

## Boards dropped: 8 (removed from boards.json, added to board_denylist.json)
- greenhouse `archer56` — Archer Aviation (San Jose; 2 Hampshire engineering posts), not Archer IRM whose "Senior Specialist, Data Scientist" London post was the lead.
- greenhouse `digitalfuturesacademy` — 0 jobs.
- greenhouse `capgeminideutschlandgmbh` — Capgemini Invent Germany (128 posts, all DE cities).
- greenhouse `orbisk` — Orbisk (Dutch food-waste startup), not Orbis Group London.
- ashby `atg` — ATG, a New York/San Francisco AI lab, not ATG Entertainment UK.
- smartrecruiters `BAESystems3` — BAE Systems Inc (US) stub, 9 US intel-analyst posts; UK roles live on cybercareers.baesystems.com.
- workable `friendmts` — 0 jobs.
- pinpoint `ipsos` — Ipsos UK board has 0 postings.

## Pending (proposed, not verifiable this week, NOT deny-listed — expect them to be re-proposed)
Workday answered 429 to every call: `cisco`/Cisco_Careers (Cisco — "Senior Economist / Data Scientist, Technology Markets", London lead),
`standard`/Search (Standard Chartered — "Director, OTCR, Data Scientist", London lead), `justeat`/justeat_careers (Just Eat Takeaway — "Data Scientist", London lead),
`icon`/broadbean_external (ICON — Reading lead, not London-eligible), and the Haleon tenant found by search (`gsknch`/GSKCareers — Principal and Senior Data Scientist, London Bankside).
Left out of boards.json rather than registering unverified; verify first thing next sweep (or by hand on myworkdayjobs.com) and register.
Haleon's two posts were not added as LinkedIn manual posts to avoid duplicating rows once the tenant is registered.

## Manual posts added: 18 (data/manual_posts.json; each page fetched, <title> names the role, not marked closed)
Own career sites (no ATS API / enumerator cannot parse):
- Institute for Government — Data Scientist, London, £45–50k, closes 6 Dec (own site).
- Muzz — Senior Data Scientist (£80–90k + equity) and Data Scientist (£55–75k + equity), Aldgate London hybrid (own site; the "Marketing Data Scientist" lead is the page titled "Data Scientist").
- MVF — Senior Data Scientist, Decision Science, London (Teamtailor on the custom domain careers.mvfglobal.com; the `<token>.teamtailor.com` enumerator cannot reach it — `jobs.json` works on the custom domain if the enumerator is extended).
- BAE Systems Digital Intelligence — NSL- Data Scientist (Req 123525) and Senior Data Scientist, London (SuccessFactors template differs from Fitch/Perrigo so the `successfactors` regex returns 0 rows; manual until the parser is generalised).
LinkedIn posting pages (employer site blocked to scripts or JS-only; verified live on LinkedIn, "Full-time"):
- Meta — Data Scientist, Product Analytics; Data Scientist, Analytics (Technical Leadership) (metacareers.com returns HTTP 400 to fetches).
- IBM — Data Scientist (AI) | National Security - eSC/eDV Required; AWS Data Scientist - Public Sector (IBM's Avature site answers 202 challenge pages).
- QuantumBlack (McKinsey) — Data Scientist - QuantumBlack, AI by McKinsey (McKinsey site known blocked).
- SoftServe — Lead Data Scientist (career site behind Incapsula).
- Zepz — Senior Data Scientist (the Greenhouse `zepzgroup` board is gone — API and board page 404).
- Compare the Market — Staff Data Scientist (comparethemarket.com/careers 403; Workable `comparethemarket` account exists but is empty).
- Gamingtec — Senior Data Scientist (Recommendation Systems & GenAI), Harrow (own-site job page has a generic <title>, so it cannot be verified there).
- Slalom — Applied AI Data Scientist - Senior Consultant (Avature search page is JS-only).
- Atana Elements — Senior Geoscience Data Scientist, London on-site (company careers page links only to LinkedIn).
- Ceto — Data Scientist / ML Engineer, London (Welcome to the Jungle, no public API).

## Looked at, not added
- Canopius Group — LinkedIn "Data Scientist, Underwriting (AI Engineer)" is live, but the employer's own Oracle HCM site (`fa-exnr-saasfaprod1.fa.ocs.oraclecloud.com`, site CX_1, 30 requisitions) has no data-science post; treated as stale — re-check next week.
- Welltower — LinkedIn "Data Scientist - onsite London - PhD required" is live, but Welltower's UKG/UltiPro board search for "data scientist" returns 0 of 96; treated as stale — re-check.
- Ford Motor Company — "Manufacturing Data Scientist" is Dunton, Essex (Oracle HCM `efds.fa.em5`), not London-eligible.
- Novuna — "Senior Decision Scientist" is Staines-upon-Thames; Aiimi — Milton Keynes; ICON — Reading: out of scope.
- Capgemini Invent — "Data Science & AI Senior Consultant" page now has a generic title (dead); the frog "Consultant/Senior Consultant - Data Science" post classifies as Other DS-family.
- Workable-feed posts in discovered_posts.json (Carmoola Head of Data Science, Carnall Farrar Data Scientist, Nexus Marine Data Scientist, Winnow Head of ML & DS, Kroo) are already rows via the feed; the rest are ML-engineer titles.
- CEERISK Arabia (Saudi), i3 ("Applied Scientist", Other DS-family): skipped.
- Recruiters in the unresolved list (not employers): Cognify Search, DataCareers, Franklin Bates, GamblingCareers.com, Hadte Group, Infused Solutions, McGregor Boyall, NLB Services, Sanderson, Stanton House, Women in Data, trg. (TRG Screen is already registered as greenhouse `trgscreen`), CF (= Carnall Farrar, covered by the Workable feed).

## Still unresolved
Canopius Group, Welltower (both LinkedIn-only, employer site shows no post), Haleon / Cisco / Standard Chartered / Just Eat (Workday 429 — pending verification),
plus the out-of-scope and recruiter entries above. Next sweep: verify the five Workday tenants first; consider extending the
`teamtailor` enumerator to custom domains (MVF) and the `successfactors` parser to the BAE template.
