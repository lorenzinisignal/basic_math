"""Check the complete curriculum. Run with Python 3, Playwright and Chromium."""
import json
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1] / "docs"
entries = json.loads((root / "data/curriculum.json").read_text())
assert [e["id"] for e in entries] == ["S00-D001"] + [f"S01-L{i:03}" for i in range(1, 21)]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=root))
Thread(target=server.serve_forever, daemon=True).start()
base = os.getenv("STAGE_URL", f"http://127.0.0.1:{server.server_port}/")
probes = [(2,1,'거짓'),(3,2,'거짓'),None,(1,2,'1'),(0,1,'거짓'),(1,1,'참'),
          (1,2,'거짓'),(2,0,'참'),(2,3,'7 홀'),(2,2,'참'),(3,1,'9'),
          (0,0,'4'),(1,2,'1'),(0,1,'5'),(0,2,'참'),(1,2,'거짓'),
          (0,1,'(-4,3)'),(1,2,'6'),(3,2,'R'),(1,1,'-1'),(4,1,'1')]
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"), args=["--no-sandbox","--disable-gpu"])
    ctx = browser.new_context(permissions=["clipboard-read","clipboard-write"])
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    for i, e in enumerate(entries):
        assert page.goto(base+e["url"]).status == 200
        assert page.locator("h1").inner_text() == e["title"]
        assert page.locator("math annotation").count() >= 1
        assert page.locator("math").first.bounding_box()["width"] > 10
        assert page.locator("figure svg[role=img]").count() >= 1
        assert page.locator("details[open]").count() == 0
        assert set(e["prerequisites"]) <= {x["id"] for x in entries[:i]}
        links = page.locator("nav.neighbors a").evaluate_all("els=>els.map(a=>a.href)")
        for j in (i-1,i+1):
            if 0 <= j < len(entries):
                assert base+entries[j]["url"] in links
        problems = page.locator("article.exercise")
        assert problems.count() >= (4 if i>=19 else 8)
        for problem in problems.all():
            assert problem.locator("summary").count() >= 2
            assert problem.get_by_text("상세 풀이",exact=True).count() == 1
        hint = problems.first.locator("summary").first
        hint.focus()
        hint.press("Enter")
        assert problems.first.locator("details[open]").count() == 1
        copy = page.locator("[data-copy]").first
        copy.click()
        assert page.evaluate("navigator.clipboard.readText()") == page.locator("#"+copy.get_attribute("data-copy")).inner_text()
        if probes[i]:
            row,col,expected = probes[i]
            selects = page.locator(".matrix select")
            selects.nth(0).select_option(index=row)
            selects.nth(1).select_option(index=col)
            assert page.locator("output").inner_text().endswith("→ "+expected), e["id"]
        for w,h in [(360,800),(800,360),(768,1024),(1024,768),(1440,900)]:
            page.set_viewport_size({"width":w,"height":h})
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (e["id"],w)
        pdf = page.pdf(prefer_css_page_size=True)
        assert pdf.startswith(b"%PDF")
        if folder := os.getenv("STAGE_PRINT_PROOFS"):
            (Path(folder)/(e["id"]+".pdf")).write_bytes(pdf)
    assert not errors, errors
    browser.close()
server.shutdown()
print("21 textbook pages passed.")
