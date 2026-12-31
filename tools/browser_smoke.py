#!/usr/bin/env python3
from __future__ import annotations
import contextlib, http.server, os, pathlib, socketserver, threading
from playwright.sync_api import sync_playwright

ROOT=pathlib.Path(__file__).resolve().parents[1]
os.chdir(ROOT)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=socketserver.TCPServer(("127.0.0.1",0),Quiet)
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
base=f"http://127.0.0.1:{server.server_address[1]}"
fail=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page(viewport={"width":1440,"height":1000})
    page.on("pageerror",lambda e: fail.append("pageerror: "+str(e)))
    page.on("console",lambda m: fail.append("console error: "+m.text) if m.type=="error" else None)
    for rel in ("docs/gallery.html","docs/playground.html"):
        r=page.goto(f"{base}/{rel}",wait_until="networkidle")
        assert r and r.ok, (rel,r.status if r else None)
        assert page.locator("body").inner_text().strip(), rel
        assert page.evaluate("document.readyState")=="complete"
    page.goto(f"{base}/docs/gallery.html",wait_until="networkidle")
    assert page.locator("#cards article").count()==80, page.locator("#cards article").count()
    assert "80" in page.locator("#count").inner_text()
    page.locator("#q").fill("RIEMANN")
    page.locator("#q").dispatch_event("input")
    assert page.locator("#cards article").count()>=1
    page.goto(f"{base}/docs/playground.html",wait_until="networkidle")
    page.locator("#a").fill("4");page.locator("#a").dispatch_event("input")
    page.locator("#b").fill("5");page.locator("#b").dispatch_event("input")
    page.locator("#budget").fill("8");page.locator("#budget").dispatch_event("input")
    assert page.locator("#graphvalue").inner_text()=="81"
    assert "Contract accepted" in page.locator("#graphstatus").inner_text()
    browser.close()
server.shutdown();server.server_close()
if fail:raise AssertionError("\n".join(fail))
print("PASS: Chromium loaded gallery/playground, 80 cards rendered, search and interactive geometry exercised")
