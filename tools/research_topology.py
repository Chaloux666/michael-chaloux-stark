"""Public research topology. Editorial relationships, NOT verified dependencies."""
from collections import defaultdict
from itertools import combinations
from html import escape
import json

PATHS = (
    ("P01", "Exact bounds / Bornes exactes", ("Q01","Q02","Q03","N01","Q04","Q05","Q06","F02","F01")),
    ("P02", "Adaptive economy / Économie adaptative", ("Q11","Q10","F05","F06","Q17","Q18","F07","F17")),
    ("P03", "Semantic compilation / Compilation sémantique", ("Q20","Q22","Q23","N03","Q07","Q08","Q09","F04")),
    ("P04", "Geometry / Géométrie", ("Q42","F08","F09","Q43","F10","F11","Q12")),
    ("P05", "Reconstructible memory / Mémoire reconstructible", ("Q29","Q30","Q32","Q33","F14","F12","F13","Q31")),
    ("P06", "Evidence and recovery / Preuves et reprise", ("Q25","Q26","Q27","F19","F20","F03","F15","N06","N07")),
    ("P07", "Learning and representation / Apprentissage", ("Q13","Q14","Q15","Q16","Q17","Q19","N05")),
    ("P08", "Evolution and prediction / Évolution et prévision", ("Q21","Q24","F16","F17","Q28","N04","Q45","Q48")),
    ("P09", "Signals and simulations / Signaux et simulations", ("Q34","Q35","Q36","Q37","Q38","Q39","Q40","Q41","Q44","F18")),
    ("P10", "Knowledge interfaces / Interfaces de connaissance", ("N02","Q49","Q50","Q51","Q52","N08","Q47","Q46")),
)

def topology(rows):
    nodes={r["id"]:{"id":r["id"],"name":r["name"],"domain":r["domain"],
                     "status":r["status"],"demo":r.get("demo")} for r in rows}
    if len(rows)!=80 or len(nodes)!=80:
        raise ValueError("expected 80 unique public dossiers")
    shared=defaultdict(list)
    domains=defaultdict(list)
    for i,r in sorted(nodes.items()):
        domains[r["domain"]].append(i)
        if r["demo"]:
            shared[r["demo"]].append(i)
    edges=[]
    for demo,ids in sorted(shared.items()):
        for a,b in combinations(ids,2):
            edges.append({"a":a,"b":b,"kind":"shared_demo_label","basis":demo})
    paths=[]
    for i,title,ids in PATHS:
        if len(set(ids))!=len(ids) or any(x not in nodes for x in ids):
            raise ValueError("invalid editorial route")
        paths.append({"id":i,"title":title,"nodes":list(ids),"kind":"editorial_reading_order"})
        for a,b in zip(ids,ids[1:]):
            edges.append({"a":a,"b":b,"kind":"editorial_reading_order","basis":i})
    if {i for p in paths for i in p["nodes"]}!=set(nodes):
        raise ValueError("reading routes do not cover catalog")
    return {"schema":"csu-public-topology/1","scope":"Shared catalog demo labels and editorial reading routes; not runtime dependencies or proof implications.",
            "nodes":list(nodes.values()),"domains":dict(sorted(domains.items())),
            "paths":paths,"edges":edges,
            "counts":{"dossiers":len(nodes),"catalog_domain_labels":len(domains),
                      "distinct_demo_labels":len(shared),
                      "shared_demo_edges":sum(e["kind"]=="shared_demo_label" for e in edges),
                      "editorial_route_steps":sum(e["kind"]=="editorial_reading_order" for e in edges),
                      "reading_routes":len(paths)}}


def graph_svg(data):
    import math
    nodes={n["id"]:n for n in data["nodes"]}
    order=[i for ids in data["domains"].values() for i in ids]
    pos={i:(450+340*math.cos(2*math.pi*k/len(order)-math.pi/2),
            450+340*math.sin(2*math.pi*k/len(order)-math.pi/2))
         for k,i in enumerate(order)}
    svg=['<svg viewBox="0 0 900 900" role="group" aria-label="Research network; links represent shared demo labels or reading order, not runtime dependencies" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:auto">']
    svg.append('<circle cx="450" cy="450" r="340" fill="none" stroke="#39566c"/>')
    for edge in data["edges"]:
        x,y=pos[edge["a"]]; u,v=pos[edge["b"]]
        shared=edge["kind"]=="shared_demo_label"
        color="#8fe8d4" if shared else "#f5c181"
        dash=' stroke-dasharray="5 4"' if shared else ''
        svg.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{u:.2f}" y2="{v:.2f}" stroke="{color}" stroke-opacity=".40"{dash}/>')
    for i in order:
        x,y=pos[i]
        tx=450+(x-450)*1.10;ty=450+(y-450)*1.10
        svg.append(f'<a class="network-node" href="projects/{escape(i)}.html" aria-label="{escape(nodes[i]["name"],quote=True)}"><title>{escape(nodes[i]["name"])}</title><circle cx="{x:.2f}" cy="{y:.2f}" r="9" fill="#15283a" stroke="#8fe8d4" stroke-width="2"/><text x="{tx:.2f}" y="{ty:.2f}" text-anchor="middle" dominant-baseline="middle" fill="#eef5ff" font-size="12">{escape(i)}</text></a>')
    svg.append('</svg>')
    return ''.join(svg)

def render(data):
    e=escape
    nodes={n["id"]:n for n in data["nodes"]}
    def link(i):
        return f'<a href="projects/{e(i)}.html">{e(nodes[i]["name"])}</a>'
    c=data["counts"]
    body='<h1>Research topology / Topologie du corpus</h1>'
    body+='<p>Explore the structure behind 80 public research dossiers. The routes are editorial reading paths, not verified implementation dependencies. Shared demo labels are not independent experiments.</p>'
    body+='<div class="grid">'+''.join(f'<article><strong>{v}</strong><p>{e(k.replace("_"," "))}</p></article>' for k,v in c.items())+'</div>'
    body+='<h2>Corpus network / Réseau du corpus</h2><p>Amber solid lines: editorial reading order. Mint dashed lines: exact shared demo labels. Select a node or use the text routes below.</p>'+graph_svg(data)
    body+='<h2>Ten scientific reading routes / Dix parcours scientifiques</h2>'
    for p in data["paths"]:
        body+=f'<article class="route"><h3>{e(p["title"])}</h3><ol>'+''.join(f'<li>{link(i)}</li>' for i in p["nodes"])+'</ol></article>'
    body+='<h2>Catalog domains / Domaines</h2><div class="grid">'
    for name,ids in data["domains"].items():
        body+=f'<article class="domain"><h3>{e(name)} · {len(ids)}</h3><ul>'+''.join(f'<li>{link(i)}</li>' for i in ids)+'</ul></article>'
    body+='</div><h2>Shared reference labels / Références communes</h2>'
    shared=defaultdict(set)
    for edge in data["edges"]:
        if edge["kind"]=="shared_demo_label":
            shared[edge["basis"]].update((edge["a"],edge["b"]))
    for demo,ids in sorted(shared.items()):
        body+=f'<details><summary>{e(demo)} · {len(ids)} dossiers</summary><ul>'+''.join(f'<li>{link(i)}</li>' for i in sorted(ids))+'</ul></details>'
    return body+'<p><a href="topology.json">Machine-readable topology / Cartographie JSON</a></p>'
