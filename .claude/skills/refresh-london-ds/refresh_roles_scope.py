"""Scope regexes shared by refresh_roles.py and build_sheet_rows.py (kept importable without running the refresh)."""
import re
EXCLUDE = re.compile(r"intern|graduate|apprentice|placement|industrial year|working student|fixed.?term|\bFTC\b|\bcontract\b|fractional|part.?time|^\s*20[2-3]\d\b", re.I)   # a leading intake year (\"2027 Junior Data Scientist\") is a graduate scheme
SENIOR = re.compile(r"senior|staff|lead|principal|head|director|manager|\bsr\b|distinguished|vice president|\bvp\b|\b[se]vp\b|\bavp\b|executive director", re.I)
BRIEF = re.compile(r"product|experiment|causal|measurement|growth|staff|principal|lead", re.I)   # senior + one of these = fits the brief
def via_of(u):
    """How a posting was verified, from its URL host (shown in the Sheet's Notes and on the board)."""
    for k, v in (("greenhouse.io", "Greenhouse API"), ("ocadogroup", "Greenhouse API"), ("coinbase.com", "Greenhouse API"), ("ashbyhq.com", "Ashby API"), ("lever.co", "Lever API"),
                 ("jobs.workable.com", "Workable feed"), ("workable.com", "Workable API"), ("smartrecruiters", "SmartRecruiters API"), ("pinpointhq", "Pinpoint API"),
                 ("myworkdayjobs", "Workday API"), ("teamtailor", "Teamtailor API"), ("amazon.jobs", "amazon.jobs API"), ("google.com", "google.com post (title verified)"),
                 ("linkedin.com", "LinkedIn (title verified)"), ("tiktok.com", "careers.tiktok.com (title verified)"), ("lifeatspotify", "lifeatspotify.com (title verified)")):
        if k in u: return v
    return "employer site (title verified)"
NOT_LONDON = re.compile(r"united kingdom\s*[-–]\s*(?!london)[a-z]|\b(sunbury|cambridge|manchester|leeds|edinburgh|bristol|birmingham|glasgow|cardiff|oxford|reading|luton|leicester|nottingham|sheffield|belfast|newcastle|welwyn|peterborough|brighton|milton keynes|hemel)\b", re.I)
CITY_TAIL = re.compile(r"[-–—(]\s*([A-Z][A-Za-z .'-]+?)\)?\s*$")   # "Product Data Scientist - Antwerp", "Data Scientist (New York)"
def london_ok(loc, title=""):
    """London or London-eligible: names London, or is UK-wide / remote-UK, but not a specific other UK city on its own.
    A per-city post (title ends in a city that is also its primary location, e.g. Conveo's "Product Data Scientist - Antwerp"
    with London only as a secondary location) is that city's post, not London's — the London sibling is listed on its own."""
    l = (loc or "").lower()
    m = CITY_TAIL.search(title or "")
    if m and "london" not in m.group(1).lower() and l.split(" (+")[0].split(",")[0].strip().startswith(m.group(1).lower().strip()): return False
    if "london" in l: return True
    if "remote" in l or "any location" in l or "hybrid" in l: return True
    return not NOT_LONDON.search(l)
def norm_loc(loc):
    l = (loc or "").strip()
    l = re.sub(r"\s*\(verify\)", "", l)
    return l or "London"
