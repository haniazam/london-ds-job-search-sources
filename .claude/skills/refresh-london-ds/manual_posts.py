#!/usr/bin/env python3
"""Verify the hand-added postings in data/manual_posts.json by GET + <title> and return CSV rows.

Why this exists: some live postings sit on sites with no API (LinkedIn, employer career sites,
Teamtailor). They used to be merged into the Sheet by hand, which is how roles got lost. Now
they are data: refresh_roles.py imports verified_rows() and includes them like any other
source, and a post that stops verifying is reported, not silently kept.
Usage (standalone, to append to an existing run): python3 manual_posts.py /tmp/ldn_ds_active.csv  (then re-run pay_enrich.py)
"""
import csv, json, os, re, sys, time, html, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from role_taxonomy import classify
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))); PATH = os.path.join(ROOT, "data", "manual_posts.json")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36", "Accept-Language": "en-GB,en;q=0.9"}
SEN = re.compile(r"senior|staff|lead|principal|head|director|manager|\bsr\.?\b|distinguished|vice president|\bvp\b|\bavp\b|executive director", re.I)
DEAD = re.compile(r"no longer|not found|not available|closed|expired|jobs search|\d,\d{3}\+ |\bjobs in (the )?united states", re.I)
# a page whose <title> still names the role but whose body marks it expired (inploi/Haven: "status","EXPIRED" + an Expired badge)
PAGE_DEAD = re.compile(r'"status"\s*,\s*"EXPIRED"|>\s*Expired\s*<|This (job|position|vacancy) (has expired|is no longer (available|open|accepting))|job is not available anymore', re.I)
def rendered_title(url):
    """Title of a JavaScript-rendered posting (IBM, Meta, Vodafone/Eightfold, Slalom/Avature): the served HTML carries a
    generic <title>, so load it in headless Chromium and take <title>, og:title and the first <h1> — whichever names the role.
    Returns ("", "") when Playwright is missing or the page fails, which the caller reports as CLOSED/generic, never as live."""
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        return "", ""
    try:
        with sync_playwright() as pw:
            try:
                b = pw.chromium.launch(headless=True, args=["--ignore-certificate-errors"])
            except Exception:                                                  # pip's playwright wants a newer Chromium than the pre-installed one
                import glob
                exe = (glob.glob("/opt/pw-browsers/chromium-*/chrome-linux/chrome") or ["/opt/pw-browsers/chromium"])[0]
                b = pw.chromium.launch(headless=True, executable_path=exe, args=["--ignore-certificate-errors"])
            pg = b.new_page(user_agent=UA["User-Agent"], locale="en-GB", ignore_https_errors=True)
            pg.goto(url, wait_until="domcontentloaded", timeout=40000); pg.wait_for_timeout(6000)
            og = pg.locator('meta[property="og:title"]').first.get_attribute("content") if pg.locator('meta[property="og:title"]').count() else ""
            h1 = pg.locator("h1").first.inner_text() if pg.locator("h1").count() else ""
            title = " | ".join(x.strip() for x in (pg.title(), og or "", h1) if x and x.strip()); body = pg.content(); b.close()
            return title, body
    except Exception as e:
        print(f"[manual] {url}: {type(e).__name__} rendering", file=sys.stderr); return "", ""
UNVERIFIED_URLS = []   # posts whose page could not be fetched this run (network/429/5xx): unverified, not closed
def verified_rows(pause=3.0):
    rows = []; UNVERIFIED_URLS.clear()
    if not os.path.exists(PATH): return rows
    for p in json.load(open(PATH))["posts"]:
        try:
            with urllib.request.urlopen(urllib.request.Request(p["url"], headers=UA), timeout=35) as f: page = f.read().decode("utf-8", "replace")
        except Exception as e:
            # LinkedIn answers 404 and 429 interchangeably while throttling (seen 3 Dec 2026), so only a non-LinkedIn
            # 404/410 is a closure; a dead LinkedIn post is detected by its 200 generic-listing <title> below.
            gone = isinstance(e, urllib.error.HTTPError) and e.code in (404, 410) and "linkedin.com" not in p["url"]
            if p.get("js") and isinstance(e, urllib.error.HTTPError) and not gone:   # Meta answers 400 to plain GETs: render it instead
                page = ""
            else:
                print(f"[manual] {p['company']} — {p['title']}: {type(e).__name__}{' ' + str(e.code) if isinstance(e, urllib.error.HTTPError) else ''} ({'closed' if gone else 'unverified this run'})", file=sys.stderr)
                if not gone: UNVERIFIED_URLS.append(p["url"].split("?")[0])
                continue
        m = re.search(r"<title[^>]*>(.*?)</title>", page, re.S); title = re.sub(r"<!--.*?-->", "", html.unescape(m.group(1))) if m else ""
        if p.get("js") and not re.search(r"data scien", title, re.I):   # JS-rendered site: the served HTML has a generic title
            title, page = rendered_title(p["url"])
        elif not re.search(r"data scien", title, re.I):                     # Oracle HCM pages keep a generic <title> and name the role in og:title
            og = re.search(r'<meta[^>]+property="og:title"[^>]+content="([^"]*)"', page, re.I) or re.search(r'<meta[^>]+content="([^"]*)"[^>]+property="og:title"', page, re.I)
            if og and re.search(r"data scien", og.group(1), re.I): title = html.unescape(og.group(1))
        if re.search(r"data scien", title, re.I) and not DEAD.search(title) and not PAGE_DEAD.search(page):
            rows.append({"Company": p["company"], "Role": p["title"], "Role Type": classify(p["title"]), "Level": "Senior+" if SEN.search(p["title"]) else "Regular/Mid",
                         "Location": p.get("location", "London"), "Apply URL (unique active post)": p["url"], "Status": "Active", "Notes": "manual post, title-verified", "Approx London TC": p.get("comp", "")})
        elif not title and not PAGE_DEAD.search(page):
            # a JS-rendered page (e.g. higher.gs.com, Next.js) ships an empty <title>: no verdict, so unverified — never closed
            print(f"[manual] {p['company']} — {p['title']}: page has no <title> (JS-rendered) — unverified this run", file=sys.stderr)
            UNVERIFIED_URLS.append(p["url"].split("?")[0])
        else:
            print(f"[manual] {p['company']} — {p['title']}: CLOSED or generic title {title[:60]!r}", file=sys.stderr)
        time.sleep(pause)
    print(f"[manual] {len(rows)} hand-added posts verified live", file=sys.stderr)
    return rows
if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ldn_ds_active.csv"
    rows = verified_rows()
    with open(target, newline="", encoding="utf-8") as f: rd = csv.DictReader(f); cols = rd.fieldnames; existing = list(rd)
    have = {r.get("Apply URL (unique active post)", "").split("?")[0] for r in existing}
    add = [r for r in rows if r["Apply URL (unique active post)"].split("?")[0] not in have]
    # comp is NOT invented here: append to the pre-pay CSV (/tmp/ldn_ds_active.csv) and re-run pay_enrich.py, which reads the
    # posting text for a posted range before falling back to a sourced or market figure (a flat market band here once
    # overwrote Ceto's posted "up to £140k" — 7 Dec 2026)
    if "_pay" in target: print(f"[manual] WARNING: {target} is the enriched CSV — append to /tmp/ldn_ds_active.csv and re-run pay_enrich.py instead", file=sys.stderr)
    # insert before the divider row so the active block stays contiguous
    div = next((i for i, r in enumerate(existing) if (r.get("Company") or "").startswith("— COMPANIES")), len(existing))
    out = existing[:div] + [{c: r.get(c, "") for c in cols} for r in add] + existing[div:]
    with open(target, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)
    print(f"appended {len(add)} manual posts to {target}")
