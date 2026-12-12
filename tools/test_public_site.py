import pathlib,subprocess,sys,functools,threading,http.server,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/"tools/build_public_site.py")],check=True)
site=root/"_site"
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
with http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Quiet,directory=str(site))) as server:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f"http://127.0.0.1:{server.server_port}"
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        results=[]
        for width in (390,1280):
            p=browser.new_page(viewport={"width":width,"height":900});errors=[]
            p.on("pageerror",lambda err:errors.append(str(err)))
            for path in ("index.html","fr.html","demos.html","visibility.html","evidence.html","topology.html","start.html"):
                assert p.goto(base+"/"+path).status==200
                assert p.locator("h1").count()==1
                assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
                if path in ("index.html","fr.html"):
                    assert p.locator('a[href="start.html"]').count() == 1
                    assert p.locator(".entry").count()==80
                    p.locator("#search").fill("not-a-research-entry-666111")
                    assert p.locator("#count").inner_text()=="0 / 80"
                    p.locator("#search").fill("")
                    assert p.locator("#count").inner_text()=="80 / 80"
                if path=="evidence.html":
                    assert "NumPy 2.2.6" in p.locator("main").inner_text()
                    assert "NumPy 2.5.5" in p.locator("main").inner_text()
                    assert p.locator("table tbody tr").count() == 3
                if path=="topology.html":
                    assert p.locator(".route").count()==10
                    assert p.locator(".network-node").count()==80
                    assert p.locator(".domain").count()==18
                    assert len(set(p.locator('a[href^="projects/"]').evaluate_all("(els) => els.map(e => e.getAttribute('href'))")))==80
                if path=="demos.html":
                    p.locator("#pattern").fill("ABC")
                    assert "3 pattern bytes" in p.locator("#period").inner_text()
                results.append({"page":path,"width":width})
            assert not errors,errors
            p.close()
        p=browser.new_page()
        errors=[]
        p.on("pageerror",lambda err:errors.append(str(err)))
        for f in sorted((site/"projects").glob("*.html")):
            assert p.goto(base+"/projects/"+f.name).status==200
            assert p.locator("h1").count()==1
            assert p.locator('img').evaluate('(img) => img.complete && img.naturalWidth > 0')
            assert p.locator('meta[property="og:title"]').get_attribute('content')==p.title()
            assert p.locator('meta[property="og:description"]').get_attribute('content')
            assert p.locator('meta[name="twitter:card"]').get_attribute('content')=='summary'
        assert len(list((site/"projects").glob("*.html")))==80
        assert not errors, errors
        browser.close()
    server.shutdown()
print(json.dumps({"viewport_checks":results,"dossiers":80,"status":"PASS"},indent=2))
