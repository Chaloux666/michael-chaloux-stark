"""New bounded public reference demonstrations, not recovered historical engines."""
from fractions import Fraction as Q
from itertools import product
from statistics import median
from math import exp, sqrt, pi, cos, sin, isclose
from hashlib import sha256
from pathlib import Path
import json
from lab.flagship import compile_geometry, demo_nodes, run_graph, evolve, verify_lineage, legacy_gate, monotone_gate

def require(ok):
    if not ok: raise ValueError("contract failed")

def adjoint():
    # Graph X->A,B->Y, all local bounds are exact rationals.
    w={"Y":Q(1),"A":Q(5),"B":Q(7)}
    w["X"]=2*w["A"]+3*w["B"]
    for e in product(range(3),repeat=4):
        x,a,b,y=map(Q,e)
        actual=y+5*(a+2*x)+7*(b+3*x)
        require(actual==sum(w[k]*v for k,v in zip(("X","A","B","Y"),e)))
    return {"weight_X":int(w["X"]),"exact_cases":81}

def caputo():
    h=1/32;R=4;delta=1
    bound=2*h/pi+exp(-delta*R*R)/(pi*delta*R)
    errors=[]
    for t in (1,2,4,8,16,32):
        approx=2*h/pi*sum(exp(-t*(j*h)**2) for j in range(128))
        errors.append(abs(1/sqrt(pi*t)-approx))
    require(max(errors)<bound)
    return {"terms":128,"samples":6,"analytic_bound":bound,"max_sample_error":max(errors),"floating_evaluation":True}

def intersect(a,b):
    require(a[0]<=a[1] and b[0]<=b[1])
    result=(max(a[0],b[0]),min(a[1],b[1]))
    require(result[0]<=result[1])
    return result

def interval():
    r=intersect((Q(-1),Q(2)),(Q(0),Q(3)))
    require(r==(0,2))
    return {"intersection":[str(x) for x in r],"same_domain_assumed":True}

def schur():
    checked=0
    for a,b,d,y in product(range(-2,3),range(-2,3),range(1,4),range(-2,3)):
        a,b,d,y=map(Q,(a,b,d,y))
        s=a-b*b/d;u=a-2*b*y+d*y*y;r=b-d*y
        require(s==u-r*r/d and u-r*r/d<=s<=u)
        checked+=1
    return {"exact_cases":checked}

def sat():
    # Two tiny connected components; enumerate independently, compare globally.
    clauses=[(1,2),(-1,2),(3,-4),(-3,4)]
    def ok(bits,cs):return all(any(bits[abs(k)-1]==(k>0) for k in c) for c in cs)
    full=sum(ok(bits,clauses) for bits in product((False,True),repeat=4))
    left=sum(ok(bits,clauses[:2]) for bits in product((False,True),repeat=2))
    right=sum(ok((False,False)+bits,clauses[2:]) for bits in product((False,True),repeat=2))
    require(full==left*right)
    return {"solutions":full,"global_assignments":16,"component_assignments":8}

def algebra():
    count=0
    for a,b,x,y in product(range(-2,3),repeat=4):
        require((a*x+b*y)**2==a*a*x*x+2*a*b*x*y+b*b*y*y)
        count+=1
    return {"exact_cases":count}

def delta():
    base=bytes(range(256));old=bytes(x&15 for x in base)
    new=bytearray(base);new[7]^=16;new[9]^=1
    out=bytearray(old)
    changed=[i for i in range(len(base)) if base[i]!=new[i]]
    for i in changed:out[i]=new[i]&15
    require(bytes(out)==bytes(x&15 for x in new))
    return {"input_changes":len(changed),"output_changes":sum(a!=b for a,b in zip(old,out)),"full_equality":True,"cost_note":"input scan counted separately"}

def proof():
    # Tiny finite certificate; compare claimed arithmetic against recomputation.
    cert={"a":7,"b":4,"sum":11}
    require(cert["a"]+cert["b"]==cert["sum"])
    return {"valid":True,"tampered_valid":cert["a"]+cert["b"]==12}

def pareto():
    costs=[(2,8),(4,3),(5,5),(8,2)]
    keep=[x for x in costs if not any(y!=x and all(a<=b for a,b in zip(y,x)) for y in costs)]
    require(keep==[(2,8),(4,3),(8,2)])
    return {"frontier":keep,"dominated":len(costs)-len(keep)}

def cost():
    # Artificial accounting units, not energy or monetary measurements.
    raw=1000;delta_bytes=100;parent=1000
    require(delta_bytes<raw<delta_bytes+parent)
    return {"raw":raw,"delta_shared":delta_bytes,"delta_separate_parent":delta_bytes+parent}

def polygon():
    values=[3,5,8,8,11,14];n=len(values)
    pred=[values[0]+i*(values[-1]-values[0])//(n-1) for i in range(n)]
    residual=[x-y for x,y in zip(values,pred)]
    require([a+b for a,b in zip(pred,residual)]==values)
    return {"prediction":pred,"residual":residual,"exact":True,"compression_not_measured":True}

def latent():
    # Linear projection W on latent vectors commutes with weighted aggregation.
    W=((Q(1),Q(2)),(Q(3),Q(-1)),(Q(2),Q(2)))
    z=((Q(2),Q(3)),(Q(-1),Q(4)),(Q(0),Q(1)))
    p=(Q(1,2),Q(1,3),Q(1,6))
    def project(v):return tuple(sum(a*b for a,b in zip(row,v)) for row in W)
    full=tuple(sum(p[i]*project(z[i])[j] for i in range(3)) for j in range(3))
    low=project(tuple(sum(p[i]*z[i][j] for i in range(3)) for j in range(2)))
    require(full==low)
    return {"dense_values":9,"latent_values":6,"projection_entries":6,"exact":True}

def router():
    # Budget is inclusive, even when a route is refused.
    costs={"a":3,"b":5};budget=5;overhead=1
    feasible=[k for k,v in costs.items() if v+overhead<=budget]
    require(feasible==["a"])
    return {"feasible":feasible,"budget":budget,"spent":4,"overhead":overhead}

def prefix():
    old=[1,2,3,4];new=[1,2,7,8]
    n=0
    for a,b in zip(old,new):
        if a!=b:break
        n+=1
    require(n==2)
    return {"reused_prefix":n,"invalidated":len(old)-n}

def stack_run(program,budget):
    require(type(budget) is int and 0<=budget<=64 and len(program)<=budget)
    s=[]
    for op,value in program:
        if op=="push":
            require(type(value) is int and abs(value)<=1000);s.append(value)
        elif op=="add":
            require(len(s)>=2);b=s.pop();a=s.pop();s.append(a+b)
        else:raise ValueError("unsupported opcode")
    require(len(s)==1)
    return s[0]

def stack():
    return {"result":stack_run([("push",2),("push",3),("add",None)],3),"operations":3}

def evolution():
    r=evolve(-8,3,32);require(verify_lineage(r))
    return {"verified":True,"final_loss":r["lineage"][-1]["loss"]}

def geometry():
    r=run_graph(compile_geometry(demo_nodes(),8),{"a":2,"b":3})
    return {"value":r["values"]["q"],"calls":r["calls"]}

def apply_local(receipts,key,value):
    if key in receipts:
        require(receipts[key]==value)
        return 0
    receipts[key]=value
    return value

def effects():
    receipts={};a=apply_local(receipts,"K",7);b=apply_local(receipts,"K",7)
    require(a+b==7)
    return {"effect":a+b,"replays":1,"external_effects":False}

def allowed(role,action):
    return action in {"reader":{"read"},"writer":{"read","write"}}.get(role,set())

def authority():
    require(allowed("reader","read") and not allowed("reader","write") and not allowed("unknown","read"))
    return {"default_deny":True,"real_permissions":False}

def gate():
    a,b=[0,0,0],[0,0,-3]
    require(legacy_gate(b)>legacy_gate(a) and monotone_gate(b)<=monotone_gate(a))
    return {"legacy_after":str(legacy_gate(b)),"maximum_after":str(monotone_gate(b))}

def digest(x):
    return sha256(json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()

def lineage():
    a={"text":"synthetic","parent":None};b={"text":"revised","parent":digest(a)}
    require(b["parent"]==digest(a) and b["parent"]!=digest({"text":"changed","parent":None}))
    return {"versions":2,"parent_matches":True,"authentication":False}

def signals():
    data=[1,1,2,2,100];m=median(data);mad=median(abs(x-m) for x in data)
    require(m==2 and mad==1)
    return {"median":m,"mad":mad,"outlier":100,"D4_replayed":False}

def surrogate():
    x=[1,2,3,4,5];y=[4,1,5,2,3]
    require(sorted(x)==sorted(y))
    return {"distribution_preserved":True,"IAAFT":False,"spectrum_guarantee":False}

def flow():
    x=Q(1)
    for _ in range(10):x*=Q(9,10)
    require(x==Q(9,10)**10)
    return {"state_after_10":str(x),"contraction":True}

def audio():
    samples=[sin(2*pi*4*i/64)*min(i,63-i)/32 for i in range(64)]
    require(samples[0]==0 and samples[-1]==0 and max(map(abs,samples))<=1)
    return {"samples":64,"peak":max(map(abs,samples)),"speech_model":False}

def photon():
    # Equal amplitudes at ideal two-port interference.
    values=[]
    for phase in (0,pi/2,pi):
        a=(1+cos(phase))/2;b=(1-cos(phase))/2
        require(isclose(a+b,1,abs_tol=1e-12))
        values.append([a,b])
    return {"probabilities":values,"hardware":False}

def fractal():
    def escapes(c):
        z=0j
        for i in range(32):
            z=z*z+c
            if abs(z)>2:return i+1
        return None
    require(escapes(0j) is None and escapes(3+0j)==1)
    return {"iterations":32,"origin_escape":False,"c3_escape":1,"boundary_proof":False}

def orbit():
    samples=[(cos(2*pi*i/16),sin(2*pi*i/16)) for i in range(16)]
    require(all(isclose(x*x+y*y,1,abs_tol=1e-12) for x,y in samples))
    return {"points":16,"radius":1,"ephemerides":False}

def calibration():
    p=[Q(1,2),Q(3,4),Q(1,4)];outcome=[0,1,0]
    score=sum((a-b)**2 for a,b in zip(p,outcome))/3
    require(score==Q(1,8))
    return {"brier":str(score),"observations":3,"consciousness_claim":False}

def consent(granted,action):
    return granted is True and action=="synthetic_evaluation"

def consent_demo():
    require(not consent(None,"synthetic_evaluation") and not consent(True,"external_share") and consent(True,"synthetic_evaluation"))
    return {"default_deny":True,"personal_data":False}

def contradiction():
    claims=[("P",True),("Q",True),("P",False)]
    bad=sorted({k for k,v in claims if (k,not v) in claims})
    require(bad==["P"])
    return {"contradictions":bad}

def load_registry():
    return json.loads((Path(__file__).resolve().parents[1]/"research/expansion/projects.json").read_text())

def atlas():
    rows=load_registry()
    require(len(rows)==52 and len({r["id"] for r in rows})==52)
    return {"entries":len(rows),"math":sum(r["domain"]=="math" for r in rows)}

DEMOS={"adjoint":adjoint,"caputo":caputo,"interval":interval,"schur":schur,"sat":sat,"algebra":algebra,
"delta":delta,"proof":proof,"pareto":pareto,"cost":cost,"polygon":polygon,"latent":latent,
"router":router,"prefix":prefix,"stack":stack,"evolve":evolution,"geometry":geometry,"effects":effects,
"authority":authority,"gate":gate,"lineage":lineage,"signals":signals,"surrogate":surrogate,"flow":flow,
"audio":audio,"photon":photon,"fractal":fractal,"orbit":orbit,"calibration":calibration,"consent":consent_demo,
"contradiction":contradiction,"atlas":atlas}

def campaign():
    registry=load_registry()
    require(all(r["demo"] is None or r["demo"] in DEMOS for r in registry))
    return {"schema":"csu-expansion-v1","entries":len(registry),"linked_entries":sum(r["demo"] is not None for r in registry),
            "reference_demos":{k:f() for k,f in DEMOS.items()}}

if __name__=="__main__":
    print(json.dumps(campaign(),indent=2,sort_keys=True,allow_nan=False))
