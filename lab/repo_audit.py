"""Audit every tracked path. Checks format and local link existence, not semantic proof."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from urllib.parse import unquote,urlsplit
from xml.etree import ElementTree
from html.parser import HTMLParser
import ast,json,re,subprocess,tempfile,shutil
ROOT=Path(__file__).resolve().parents[1]
class HTML(HTMLParser):
    def __init__(self):
        super().__init__();self.links=[];self.scripts=[];self.inside=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        for key in ("href","src"):
            if key in a:self.links.append(a[key])
        if tag=="script" and "src" not in a:self.inside=True
    def handle_endtag(self,tag):
        if tag=="script":self.inside=False
    def handle_data(self,data):
        if self.inside:self.scripts.append(data)
def strict_json(data):
    def pairs(items):
        result={}
        for key,value in items:
            if key in result:raise ValueError("duplicate JSON key: "+key)
            result[key]=value
        return result
    def invalid_constant(value):
        raise ValueError("nonfinite JSON constant: "+value)
    return json.loads(data,object_pairs_hook=pairs,parse_constant=invalid_constant)
def audit():
    names=subprocess.check_output(["git","ls-files","-z"],cwd=ROOT).decode().rstrip("\0").split("\0")
    paths=set(names);issues=[];counts=Counter();links=0;scripts=0
    inventory=[]
    def check_link(name,target):
        nonlocal links
        url=urlsplit(target)
        if url.scheme.lower() in {"javascript","vbscript","file"}:
            issues.append([name,"unsafe link scheme",target]);return
        if url.scheme or url.netloc or not url.path:return
        links+=1
        try:p=(ROOT/name).parent.joinpath(unquote(url.path)).resolve().relative_to(ROOT).as_posix()
        except ValueError:issues.append([name,"outside repository",target]);return
        if p not in paths and not any(x.startswith(p.rstrip("/")+"/") for x in paths):issues.append([name,"missing local link",target])
    for name in names:
        p=ROOT/name
        if p.is_symlink() or not p.is_file():issues.append([name,"nonregular or missing"]);continue
        data=p.read_bytes();suffix=p.suffix.lower();counts[suffix]+=1
        inventory.append({"path":name,"bytes":len(data),"sha256":sha256(data).hexdigest()})
        try:
            if suffix==".py":ast.parse(data,filename=name)
            elif suffix==".json":strict_json(data)
            elif suffix==".svg":ElementTree.fromstring(data)
            elif suffix==".md":
                for target in re.findall(r"\]\(([^)\n]+)\)",data.decode()):check_link(name,target)
                for target in re.findall(r'<img[^>]+src="([^"]+)"',data.decode()):check_link(name,target)
            elif suffix==".html":
                h=HTML();h.feed(data.decode());h.close()
                for target in h.links:check_link(name,target)
                if h.scripts:
                    if not shutil.which("node"):raise ValueError("Node required for inline script syntax")
                    with tempfile.TemporaryDirectory() as tmp:
                        script=Path(tmp)/"inline.js";script.write_text("\n".join(h.scripts))
                        subprocess.run(["node","--check",str(script)],check=True,capture_output=True)
                    scripts+=len(h.scripts)
        except Exception as e:issues.append([name,type(e).__name__,str(e)[:300]])
    return {"schema":"csu-repository-audit-v1","tracked":len(names),"types":dict(sorted(counts.items())),
            "local_links":links,"inline_script_blocks":scripts,"issues":issues,"inventory":inventory,
            "scope":"all tracked file hashes; Python syntax, JSON, SVG XML, local Markdown/HTML links, inline JS syntax; no browser rendering, secret scan, remote links, licensing or proof certification"}
if __name__=="__main__":
    r=audit();print(json.dumps(r,indent=2,sort_keys=True))
    if r["issues"]:raise SystemExit(1)
