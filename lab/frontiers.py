"""Eight newly authored bounded references. No historical implementation is copied."""
from fractions import Fraction as Q
from itertools import product, combinations
from hashlib import sha256
from random import Random
import json
import math

def signed():
    # Same uncertainty e appears through paths +3 and -2; cancellation is valid.
    a,b=Q(3),Q(-2)
    exact=abs(a+b);naive=abs(a)+abs(b)
    if not (all(abs((a+b)*e)<=exact for e in (Q(-1),Q(0),Q(1)))):raise ValueError("reference contract failed")
    return {"signed_bound":int(exact),"absolute_path_bound":int(naive)}

def validate_atlas(nodes,edges):
    if len(set(nodes))!=len(nodes) or any(a not in nodes or b not in nodes or a==b for a,b in edges):
        raise ValueError("invalid graph")
    incoming={n:set() for n in nodes}
    for a,b in edges:incoming[b].add(a)
    done=set()
    while len(done)<len(nodes):
        ready={n for n in nodes if n not in done and incoming[n]<=done}
        if not ready:raise ValueError("cycle")
        done.update(ready)
    return len(done)

def typed_atlas():
    nodes={"a":"bytes","b":"bytes","c":"seconds"}
    def comparable(a,b):return nodes[a]==nodes[b]
    if not (comparable("a","b") and not comparable("a","c")):raise ValueError("reference contract failed")
    return {"nodes":validate_atlas(list(nodes),[("a","b"),("b","c")]),"same_unit":True,"mixed_unit":False}

def capital():
    # Exhaustive signature on a declared finite modulus.
    mod=8
    a=tuple((x*x+2*x+1)%mod for x in range(mod))
    b=tuple(((x+1)**2)%mod for x in range(mod))
    c=tuple((x*x+2*x+2)%mod for x in range(mod))
    if not (a==b and a!=c):raise ValueError("reference contract failed")
    return {"domain_points":mod,"equivalent":True,"negative_control":True}

def gate_twin(control,candidate,evidence):
    if len(control)!=len(candidate) or not control:raise ValueError("unpaired or empty")
    if not all(math.isfinite(x) for x in [*control,*candidate]):raise ValueError("nonfinite")
    return "LOCAL_GATE" if evidence is True and all(b<=a for a,b in zip(control,candidate)) and any(b<a for a,b in zip(control,candidate)) else "SHADOW"

def twin():
    a,b=[3,4,5],[2,4,4]
    return {"paired_cases":3,"no_evidence":gate_twin(a,b,False),"with_evidence":gate_twin(a,b,True),"regression":gate_twin(a,[2,6,4],True)}

def fingerprint(seed):
    r=Random(seed)
    values=[r.randrange(256) for _ in range(128)]
    return sha256(bytes(values)).hexdigest()

def seed():
    a,b,c=fingerprint(19),fingerprint(19),fingerprint(20)
    if not (a==b and a!=c):raise ValueError("reference contract failed")
    return {"samples":128,"same_seed":True,"different_seed_example":True,"sha256":a}

def guard(total,passed,metric):
    if type(total) is not int or type(passed) is not int or total<=0 or passed!=total:return False
    return type(metric) in (int,float) and math.isfinite(metric)

def failure():
    cases=[(0,0,1),(4,3,1),(4,4,float("nan")),(4,4,None),(4,4,1)]
    result=[guard(*x) for x in cases]
    if not (result==[False,False,False,False,True]):raise ValueError("reference contract failed")
    return {"rejected":4,"accepted":1}

def evidence_status(success,independent):
    if success is not True:return "OPEN"
    return "INDEPENDENT_REPRODUCTION_RECORDED" if independent is True else "LOCAL_OBSERVATION"

def evidence():
    return {"failed":evidence_status(False,True),"self_report":evidence_status(True,False),"independent_flag":evidence_status(True,True),"identity_authenticated":False}

def interaction():
    pairs=set(combinations("ABCD",2))
    observed={("A","B"),("A","C"),("B","D")}
    missing=sorted(pairs-observed)
    if not (len(pairs)==6 and len(missing)==3):raise ValueError("reference contract failed")
    return {"possible_pairs":6,"observed_pairs":3,"missing":missing,"semantic_quality_inferred":False}

DEMOS={f.__name__:f for f in (signed,typed_atlas,capital,twin,seed,failure,evidence,interaction)}
def campaign():return {name:f() for name,f in DEMOS.items()}
if __name__=="__main__":print(json.dumps(campaign(),sort_keys=True,indent=2,allow_nan=False))
