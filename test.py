"""Uses the page from start to end, the way a person would: python test.py"""
import pathlib, sys
from playwright.sync_api import sync_playwright
URL = (pathlib.Path(__file__).resolve().parent / "index.html").as_uri(); bad = []
def want(name, got, exp):
    ok = exp(got) if callable(exp) else got == exp; print("PASS" if ok else "FAIL", name, "" if ok else repr(got)[:200]); ok or bad.append(name)
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={"width": 390, "height": 844}, accept_downloads=True); g = c.new_page(); net, err = [], []
    g.on("request", lambda r: net.append(r.url) if r.url.startswith("http") else None); g.on("pageerror", lambda e: err.append(str(e))); g.on("dialog", lambda d: d.accept()); g.goto(URL)
    g.fill("#n", "Lee"); g.fill("#v", "7"); g.fill("#a", "$250"); g.fill("#u", "2026-01-05"); g.click("#add"); want("total owed", g.inner_text("#owed"), lambda t: "$250" in t); m = g.inner_text("pre"); want("the email has the facts", m, lambda t: all(x in t for x in ("Lee", "Invoice 7", "$250", "Monday 5 January"))); want("no sorry", m, lambda t: "sorry" not in t.lower()); want("days late", g.inner_text(".late"), lambda t: "days late" in t)
    g.click("text=I sent it"); want("firm is next", g.inner_text(".steps button[aria-pressed=true]"), lambda t: "Firm" in t and "now" in t)
    with g.expect_download() as d: g.click("text=Put all 3 in my calendar")
    ics = pathlib.Path(d.value.path()).read_text(encoding="utf-8"); want("three calendar days", ics.count("BEGIN:VEVENT"), 3); g.fill("#d", "Sorry, just checking"); want("washes a draft", g.inner_text("#cnt"), "1 sorry, 2 soft words washed out")
    g.reload(); want("kept after closing", g.locator(".inv").count(), 1); g.click("[data-k=paid]"); want("paid", g.inner_text(".late"), "PAID")
    want("fits a phone", g.evaluate("document.documentElement.scrollWidth<=innerWidth"), True); want("no outside requests", net, []); want("no errors", err, []); b.close()
print("ALL PASS" if not bad else f"{len(bad)} failed"); sys.exit(bool(bad))
