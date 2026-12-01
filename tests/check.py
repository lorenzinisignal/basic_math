"""Run from repo root with Python 3, Playwright and Chromium.
CHROMIUM_PATH optionally selects the browser executable.
"""
import json
import os
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from urllib.parse import urlsplit, unquote
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1] / "docs"
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=root))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"
entries = json.loads((root/"data/curriculum.json").read_text())
assert len({e["id"] for e in entries}) == len(entries) == 21
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"), args=["--no-sandbox","--disable-gpu"])
    context = browser.new_context(permissions=["clipboard-read","clipboard-write"])
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    links = []
    ids = {}
    for file in root.rglob("*.html"):
        route = file.relative_to(root).as_posix()
        page.goto(base+route)
        menu = page.locator('header nav[aria-label="주 메뉴"] a')
        assert menu.all_text_contents() == ["Math", "로드맵", "교육과정", "학습 안내"], route
        assert menu.evaluate_all("links => links.map(link => link.href)") == [
            base + path for path in ("index.html", "roadmap.html", "curriculum/index.html", "guide.html")
        ], route
        ids["/"+route] = set(page.locator("[id]").evaluate_all("els=>els.map(e=>e.id)"))
        links.extend(page.locator("a[href], [src], link[href]").evaluate_all("els=>els.map(e=>e.href||e.src)"))
    for link in links:
        if link.startswith(base):
            u = urlsplit(link)
            assert (root/unquote(u.path[1:])).exists(), link
            if u.fragment:
                assert unquote(u.fragment) in ids[u.path], link
    # Use the ordinary public URL when checking a Pages deployment.
    catalog_base = os.environ.get("CATALOG_BASE_URL", base).rstrip("/") + "/"
    page.goto(catalog_base)
    page.get_by_role("link", name="교육과정", exact=True).click()
    catalog_url = catalog_base + "curriculum/index.html"
    for entry in entries:
        assert page.url == catalog_url
        rows = page.locator(".catalog li")
        assert rows.count() == len(entries)
        link = page.locator(f'.catalog li[id="{entry["id"]}"] > a')
        assert link.is_visible(), entry["id"]
        action = link.get_by_text("교재 열기 →", exact=True)
        assert action.is_visible(), entry["id"]
        assert action.bounding_box()["height"] >= 44, entry["id"]
        action.click()
        assert page.url == catalog_base + entry["url"], entry["id"]
        assert page.locator("h1").inner_text() == entry["title"], entry["id"]
        page.get_by_role("link", name="교육과정", exact=True).click()
    assert page.url == catalog_url
    page.goto(base+entries[2]["url"])
    assert page.locator("math annotation").count()==2
    assert page.locator("math").first.bounding_box()["width"]>50
    assert page.locator("article.exercise").count()==10
    assert page.locator("details[open]").count()==0
    summary=page.locator("summary").first
    summary.focus()
    summary.press("Enter")
    assert page.locator("details[open]").count()==1
    page.locator("[data-copy]").first.click()
    assert page.evaluate("navigator.clipboard.readText()")==page.locator("#p1").inner_text()
    for width,height in [(360,800),(800,360),(768,1024),(1024,768),(1440,900)]:
        page.set_viewport_size({"width":width,"height":height})
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), width
    domain, left, operation, right = [page.locator(f'select[name="{k}"]') for k in ["domain","left","operation","right"]]
    for group,a,op,b,expected in [("integer","1","div","0","미정의"),("integer","1","div","2","집합 밖"),("even","4","mul","4","집합 안"),("odd","3","add","1","집합 밖"),("finite","1","mul","3","집합 안")]:
        domain.select_option(group)
        left.select_option(a)
        right.select_option(b)
        operation.select_option(op)
        assert expected in page.locator("output").inner_text()
    pdf=page.pdf(prefer_css_page_size=True)
    assert pdf.startswith(b"%PDF") and len(pdf)>10000
    if os.getenv("PRINT_PROOF"):
        Path(os.environ["PRINT_PROOF"]).write_bytes(pdf)
    page.goto(base)
    page.locator("#search").fill("S01-L002")
    assert page.locator(".catalog li:visible").count()==1
    assert not errors, errors
    browser.close()
server.shutdown()
print("21 IDs, internal links and fragments, math, search, controls, disclosures, clipboard, five viewports and PDF passed")
