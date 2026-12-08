"""Public reference: reversible typed graphs, monotone gates, bounded lineage.

These small models are not novelty claims or production security mechanisms.
"""
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import isqrt

MAX_NODES=64
MAX_BUDGET=4096

def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode()

def digest(x):
    return sha256(canonical(x)).hexdigest()

def integer(x,lo,hi):
    if type(x) is not int or not lo<=x<=hi:
        raise ValueError("integer outside contract")
    return x

def compile_geometry(nodes,budget):
    """Grid coordinates are symbolic addresses; each edge strictly ascends y."""
    integer(budget,0,MAX_BUDGET)
    if not isinstance(nodes,list) or not 1<=len(nodes)<=MAX_NODES:
        raise ValueError("invalid node count")
    clean={}
    for n in nodes:
        if not isinstance(n,dict) or set(n)!={"id","x","y","op","parents"}:
            raise ValueError("invalid node schema")
        name=n["id"]
        if not isinstance(name,str) or not name.isascii() or not name.isalnum() or len(name)>24 or name in clean:
            raise ValueError("invalid or duplicate identifier")
        x,y=integer(n["x"],-64,64),integer(n["y"],0,64)
        op=n["op"]
        if op not in ("input","add","max","square"):
            raise ValueError("unsupported operation")
        parents=n["parents"]
        arity={"input":0,"add":2,"max":2,"square":1}[op]
        if not isinstance(parents,list) or len(parents)!=arity or any(not isinstance(p,str) for p in parents):
            raise ValueError("arity/type violation")
        clean[name]={"id":name,"x":x,"y":y,"op":op,"parents":list(parents)}
    if len({(n["x"],n["y"]) for n in clean.values()})!=len(clean):
        raise ValueError("coordinate collision")
    order=sorted(clean.values(),key=lambda n:(n["y"],n["x"],n["id"]))
    for n in order:
        for p in n["parents"]:
            if p not in clean or clean[p]["y"]>=n["y"]:
                raise ValueError("edge is not strictly ascending")
    # One operation and one postcondition check per node.
    cost=2*len(order)
    if cost>budget:
        raise ValueError("budget insufficient")
    return {"schema":"csu-grid-ir-v1","budget":budget,"cost":cost,"nodes":order}

def run_graph(ir,inputs):
    if ir!=compile_geometry(ir["nodes"],ir["budget"]):
        raise ValueError("noncanonical or altered IR")
    expected={n["id"] for n in ir["nodes"] if n["op"]=="input"}
    if not isinstance(inputs,dict) or set(inputs)!=expected:
        raise ValueError("input mismatch")
    values={}
    for n in ir["nodes"]:
        p=[values[k] for k in n["parents"]]
        op=n["op"]
        v=(integer(inputs[n["id"]],-1000,1000) if op=="input"
           else p[0]+p[1] if op=="add"
           else max(p) if op=="max"
           else p[0]*p[0])
        values[n["id"]]=integer(v,-10**12,10**12)
    return {"ir_sha256":digest(ir),"values":values,"calls":ir["cost"]}

def decompile_geometry(ir):
    checked=compile_geometry(ir["nodes"],ir["budget"])
    if checked!=ir:
        raise ValueError("invalid IR")
    return json.loads(canonical(checked["nodes"]))

def mean(xs):
    if not xs: raise ValueError("empty sample")
    return sum(map(Fraction,xs))/len(xs)

def legacy_gate(xs):
    """Exact toy score: mean plus twice the mean absolute deviation.
    Not a confidence interval; designed to exhibit nonmonotonicity.
    """
    m=mean(xs)
    return m+2*mean([abs(Fraction(x)-m) for x in xs])

def monotone_gate(xs):
    if not xs: raise ValueError("empty sample")
    return max(map(Fraction,xs))

@dataclass(frozen=True)
class Candidate:
    weight:int
    parent:str
    generation:int

def candidate_record(c):
    integer(c.weight,-32,32)
    integer(c.generation,0,MAX_BUDGET)
    if not isinstance(c.parent,str) or len(c.parent)!=64 or any(x not in "0123456789abcdef" for x in c.parent):
        raise ValueError("invalid parent")
    return {"weight":c.weight,"parent":c.parent,"generation":c.generation}

def evolve(start,target,budget):
    """One candidate evaluation per step; reject equal or worse losses.
    A fixed deterministic toy problem, not an optimizer superiority claim.
    """
    integer(start,-32,32);integer(target,-32,32);integer(budget,1,MAX_BUDGET)
    root=Candidate(start,"0"*64,0)
    lineage=[{"candidate":candidate_record(root),"loss":(start-target)**2}]
    current=root
    for step in range(1,budget):
        direction=1 if step%2 else -1
        nxt=current.weight+direction
        if not -32<=nxt<=32:
            continue
        trial=Candidate(nxt,digest(candidate_record(current)),step)
        loss=(nxt-target)**2
        if loss<lineage[-1]["loss"]:
            lineage.append({"candidate":candidate_record(trial),"loss":loss})
            current=trial
    return {"start":start,"target":target,"budget":budget,"lineage":lineage}

def verify_lineage(report):
    # Independent structural checks and deterministic replay. Hashes alone
    # cannot authenticate the origin or prevent replacing a whole lineage.
    try:
        start,target,budget=report["start"],report["target"],report["budget"]
        integer(start,-32,32);integer(target,-32,32);integer(budget,1,MAX_BUDGET)
        rows=report["lineage"]
        if not 1<=len(rows)<=budget: return False
        prev=None
        for row in rows:
            c=Candidate(**row["candidate"]);r=candidate_record(c)
            if type(row["loss"]) is not int or row["loss"]!=(c.weight-target)**2 or c.generation>=budget: return False
            if prev is None:
                if c!=Candidate(start,"0"*64,0): return False
            else:
                old=prev["candidate"]
                if c.parent!=digest(old) or c.generation<=old["generation"] or abs(c.weight-old["weight"])!=1 or row["loss"]>=prev["loss"]: return False
            prev=row
        return report==evolve(start,target,budget)
    except (KeyError,TypeError,ValueError):
        return False

def demo_nodes():
    return [{"id":"a","x":-1,"y":0,"op":"input","parents":[]},
            {"id":"b","x":1,"y":0,"op":"input","parents":[]},
            {"id":"s","x":0,"y":1,"op":"add","parents":["a","b"]},
            {"id":"q","x":0,"y":2,"op":"square","parents":["s"]}]

def campaign():
    ir=compile_geometry(demo_nodes(),8)
    output=run_graph(ir,{"a":2,"b":3})
    a,b=[0,0,0],[0,0,-3]
    # Lowering one loss by 3 makes mean+2*MAD rise from 0 to 5/3.
    states=[tuple(x) for x in product(range(-2,3),repeat=3)]
    pairs=violations=legacy_violations=0
    for x in states:
        for y in states:
            if all(i<=j for i,j in zip(x,y)):
                pairs+=1
                violations+=monotone_gate(x)>monotone_gate(y)
                legacy_violations+=legacy_gate(x)>legacy_gate(y)
    lineage=evolve(-8,3,32)
    report={"schema":"csu-flagship-v1","geometry":{"roundtrip":compile_geometry(decompile_geometry(ir),8)==ir,"result":output},
            "meta_verification":{"ordered_pairs":pairs,"legacy_violations":legacy_violations,"max_violations":violations,
            "example":{"before":str(legacy_gate(a)),"after_improvement":str(legacy_gate(b))}},
            "lineage":{"accepted_states":len(lineage["lineage"]),"start_loss":lineage["lineage"][0]["loss"],"final_loss":lineage["lineage"][-1]["loss"],"verified":verify_lineage(lineage)}}
    return {"report":report,"sha256":digest(report)}
if __name__=="__main__":
    print(json.dumps(campaign(),indent=2,sort_keys=True))
