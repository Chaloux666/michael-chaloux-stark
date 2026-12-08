"""Browser smoke qualification for the four public pages; no external links followed."""
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = {"index": "search", "gallery": "q", "expansion": "q", "playground": None}
def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    evidence = []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for width, height in [(390, 844), (1280, 800)]:
                for name, query in PAGES.items():
                    page = browser.new_page(viewport={"width": width, "height": height})
                    errors = []
                    page.on("pageerror", lambda e: errors.append(str(e)))
                    response = page.goto(f"http://127.0.0.1:{server.server_port}/docs/{name}.html", wait_until="load")
                    title = page.title()
                    if query:
                        field = page.locator("#" + query)
                        original_count = page.locator("#count").inner_text()
                        field.fill("zzzz-no-match-qualify-20261208")
                        if not page.locator("#count").inner_text().startswith("0 /"):
                            raise RuntimeError(f"{name}: impossible search did not yield zero results")
                        field.fill("")
                        if page.locator("#count").inner_text() != original_count:
                            raise RuntimeError(f"{name}: clearing search did not restore results")
                    page.keyboard.press("Tab")
                    state = page.evaluate("""() => ({width: document.documentElement.scrollWidth,
                       viewport: innerWidth, focus: document.activeElement.tagName,
                       title: document.title, headings: document.querySelectorAll('h1').length})""")
                    row = {"page": name, "viewport": width, "http": response.status if response else None,
                           "title": title, "errors": errors, **state}
                    row["ok"] = row["http"] == 200 and bool(title) and not errors and state["width"] <= width + 2 and state["focus"] != "BODY"
                    evidence.append(row)
                    page.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    out = {"cases": evidence, "pass": sum(r["ok"] for r in evidence), "total": len(evidence)}
    Path("browser-evidence.json").write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))
    if len(evidence) != 8 or not all(r["ok"] for r in evidence):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
