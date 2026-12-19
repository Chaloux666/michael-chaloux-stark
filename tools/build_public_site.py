"""Build a standalone public site only from the already-public gallery catalog."""
import html,json,pathlib,shutil,re,hashlib
from research_topology import topology, render
ROOT=pathlib.Path(__file__).resolve().parents[1]
G=ROOT/"research/gallery"
OUT=ROOT/"_site"
def e(x):return html.escape(str(x),quote=True)
def page(title,description,body,lang="en",prefix=""):
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(description)}"><meta property="og:type" content="website"><meta property="og:site_name" content="CSU–Ω Research Lab"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(description)}"><link rel="stylesheet" href="{prefix}style.css"></head><body><main>{body}<footer>Research direction / Direction de recherche: Michael Chaloux Stark · AI assistance / Assistance IA: ChatGPT (OpenAI) · Experimental research · <a href="https://github.com/Chaloux666/michael-chaloux-stark">Public source</a></footer></main></body></html>'
def write(path,content):
    p=OUT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content,encoding="utf-8")
def build():
    if OUT.exists():shutil.rmtree(OUT)
    rows=json.loads((G/"catalog.json").read_text())
    expected={*(f"F{i:02}" for i in range(1,21)),*(f"Q{i:02}" for i in range(1,53)),*(f"N{i:02}" for i in range(1,9))}
    if len(rows)!=80 or {r["id"] for r in rows}!=expected:raise ValueError("catalog identity mismatch")
    write("style.css","*{box-sizing:border-box}body{margin:0;background:#0b1726;color:#eef5ff;font:16px/1.6 system-ui}main{max-width:1080px;margin:auto;padding:28px 20px}h1{font-size:clamp(2rem,5vw,3.6rem);line-height:1.1}a{color:#8fe8d4}a:focus-visible,input:focus-visible{outline:3px solid #f5c181}p{max-width:85ch}article{background:#15283a;border:1px solid #39566c;border-radius:12px;padding:16px;margin:12px 0}small{color:#b8cadc}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:12px}input{font:inherit;padding:10px;width:100%;max-width:560px}img,svg,canvas{max-width:100%;height:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere}footer{border-top:1px solid #39566c;margin-top:40px;padding:16px 0}table{border-collapse:collapse;width:100%}td,th{padding:8px;border-bottom:1px solid #39566c;text-align:left}nav{display:flex;flex-wrap:wrap;gap:12px}")
    nav='<nav><a href="index.html">Research / Recherche</a><a href="fr.html" lang="fr">Français</a><a href="demos.html">Demos / Démonstrations</a><a href="visibility.html">Visibility / Visibilité</a><a href="evidence.html">Evidence / Preuves</a><a href="topology.html">Topology / Topologie</a></nav>'
    intro = (
        nav + '<h1>Start here / Commencer ici</h1>'
        '<p>Start with a finite-grid result and record the source revision.</p>'
        '<p lang="fr">Commencez par un résultat sur grille finie et notez la révision des sources.</p>'
        '<ul><li><a href="https://github.com/Chaloux666/SIGMA-FRACTAL#reproduce">'
        'Reproduce the Sierpiński carpet / Reproduire le tapis de Sierpiński</a></li>'
        '<li><a href="evidence.html">Read the SIGMA benchmark / Lire le banc d’essai SIGMA</a></li>'
        '<li><a href="topology.html">Explore the research dossiers / Explorer les dossiers</a></li></ul>'
    )
    write("start.html", page("Start here / Commencer ici", "Choose a reproducible reference experiment.", intro))
    graph=topology(rows)
    write("topology.json",json.dumps(graph,ensure_ascii=False,indent=2)+"\n")
    write("topology.html",page("CSU–Ω | Research topology","Explore ten scientific reading routes and shared reference labels across 80 dossiers.",nav+render(graph)))
    cards=[]
    for r in rows:
        i=r["id"]; name=e(r["name"])
        cards.append(f'<article class="entry"><small>{e(i)} · {e(r["domain"])} · {e(r["status"])}</small><h2><a href="projects/{i}.html">{name}</a></h2><p>{e(r["scope"])}</p></article>')
        body=f'<nav><a href="../index.html">All 80 dossiers / Tous les dossiers</a><a href="../fr.html">Français</a></nav><h1>{name}</h1><p>{e(i)} · {e(r["status"])} · {e(r["domain"])}</p>'
        for key,label in [("question","Research question"),("scope","Scope"),("method","Method"),("experiment","Experiment / proposed test"),("limit","Limitations")]:
            body+=f'<h2>{label}</h2><p>{e(r.get(key,"Not specified"))}</p>'
        g=G/"graphics"/f"{i}.svg"
        (OUT/"graphics").mkdir(exist_ok=True)
        shutil.copyfile(g,OUT/"graphics"/f"{i}.svg")
        body+=f'<h2>Conceptual diagram / Schéma</h2><img src="../graphics/{i}.svg" alt="Conceptual research diagram for {name}">'
        body+=f'<h2>Reproduction command (when applicable)</h2><pre>{e(r.get("command","Not specified"))}</pre><p><a href="https://github.com/Chaloux666/michael-chaloux-stark/blob/main/research/gallery/projects/{i}.md">Full source dossier</a></p>'
        write(f"projects/{i}.html",page(r["name"],r["scope"],body,prefix="../"))
    search='<label for="search">Search dossiers / Rechercher</label><input id="search" type="search"><p id="count" aria-live="polite">80 / 80</p><div class="grid" id="entries">'+''.join(cards)+'</div><script src="search.js"></script>'
    write("search.js","const q=document.querySelector('#search');q.addEventListener('input',()=>{let n=0;for(const c of document.querySelectorAll('.entry')){const yes=c.textContent.toLowerCase().includes(q.value.toLowerCase());c.hidden=!yes;if(yes)n++;}document.querySelector('#count').textContent=n+' / 80';});")
    write("index.html",page("CSU–Ω | Research Lab","Independent research in geometry, reproducible computation and formal verification.",nav+"<h1>Geometry. Computation. Proof.</h1><p><a href='start.html'>Start with one reproducible experiment</a></p><p>Michael Chaloux Stark — independent research architect. 80 research dossiers, not 80 independently validated discoveries. Experimental results and limitations are distinguished.</p>"+search))
    write("fr.html",page("CSU–Ω | Laboratoire de recherche","Géométrie, calcul reproductible, vérification formelle et systèmes adaptatifs.",nav+"<h1>Géométrie. Calcul. Preuves.</h1><p><a href='start.html'>Commencer par une expérience reproductible</a></p><p>Michael Chaloux Stark — architecte de recherche indépendant. Les 80 dossiers rassemblent des prototypes, composants, archives et pistes exploratoires. La galerie détaillée est en anglais ; les synthèses et la navigation sont bilingues.</p><h2>Axes scientifiques</h2><p>Géométrie discrète et fractale ; calcul adaptatif sous contraintes ; vérification formelle et reproductibilité ; provenance des résultats.</p>"+search,lang="fr"))
    shutil.copyfile(ROOT/"publication/demos.html.in",OUT/"demos.html")
    data=json.loads((ROOT/"publication/visibility.json").read_text())
    body=nav+"<h1>Visibility / Visibilité</h1><p>Snapshot / instantané: "+e(data["date"])+"</p><table><thead><tr><th>Repository</th><th>Stars</th><th>Forks</th><th>Releases</th></tr></thead><tbody>"
    for r in data["repositories"]:body+=f'<tr><td>{e(r["name"])}</td><td>{r["stars"]}</td><td>{r["forks"]}</td><td>{r["releases"]}</td></tr>'
    body+="</tbody></table><p>Views, clones, external adoption: unavailable / non disponibles. No tracking code.</p>"
    write("visibility.html",page("Visibility / Visibilité","Dated GitHub public metrics.",body))
    data=json.loads((ROOT/"publication/sigma-evidence.json").read_text())
    body=nav+"<h1>Evidence / Preuves</h1><p>Historical benchmark on Python 3.12 and NumPy 2.2.6. One runner measured one million array-output steps seven times. Allocation tracing excludes some process memory.</p><p>The <a href='https://github.com/Chaloux666/SIGMA/blob/31332baa461716e58cb4cf365bf301613a5eea6d/requirements.txt'>December 11 SDK</a> uses NumPy 2.5.5. The timings below belong to the earlier environment.</p><table><thead><tr><th>Engine</th><th>Median ms</th><th>Traced bytes</th></tr></thead><tbody>"
    for r in data["rows"]:body+=f'<tr><td>{e(r["engine"])}</td><td>{r["ms"]}</td><td>{r["bytes"]}</td></tr>'
    body+='</tbody></table><p><a href="'+e(data["source"])+'">Exact CI source</a> · <a href="sigma-evidence.json">Raw table</a>. No universal performance claim.</p>'
    write("evidence.html",page("Evidence / Preuves","Reproducible public SIGMA benchmark results.",body))
    shutil.copyfile(ROOT/"publication/sigma-evidence.json",OUT/"sigma-evidence.json")
    write(".nojekyll","")
    write("SHA256SUMS","\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(OUT).as_posix()}" for p in sorted(OUT.rglob("*")) if p.is_file())+"\n")
def verify_credit(out=OUT):
    pages=sorted(out.rglob("*.html"))
    if not pages:
        raise ValueError("no generated HTML")
    for path in pages:
        rendered=path.read_text(encoding="utf-8")
        if ("Direction de recherche: Michael Chaloux Stark" not in rendered
            or "Assistance IA: ChatGPT (OpenAI)" not in rendered):
            raise ValueError(f"missing full attribution: {path.relative_to(out)}")

if __name__=="__main__":
    build()
    verify_credit()
