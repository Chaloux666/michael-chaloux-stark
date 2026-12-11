"""Bounded research experiments: exact affine DAGs, modular grid, IAAFT.

New public implementations, not the historical native engines. Standard library.
"""
from itertools import product
from math import factorial, comb, sqrt, pi, sin, isfinite
from cmath import exp
from random import Random
from statistics import mean
import json

def need(condition,message="research contract failed"):
    if not condition:raise ValueError(message)

def make_graph(seed):
    r=Random(seed)
    return tuple(tuple((j,r.choice((-2,-1,1,2))) for j in r.sample(range(i),min(2,i))) for i in range(6,30))

def full(graph,inputs):
    need(len(inputs)==6 and len(graph)==24)
    v=list(inputs)
    for i,edges in enumerate(graph,6):
        need(all(type(j) is int and 0<=j<i and type(c) is int for j,c in edges),"invalid edge")
        v.append(sum(c*v[j] for j,c in edges))
    return v

def update(graph,old,new):
    # Cached old values are trusted only inside this reference campaign.
    need(len(old)==30 and len(new)==6)
    v=list(old)
    changed=set()
    for i,x in enumerate(new):
        if x!=v[i]:changed.add(i);v[i]=x
    count=0
    for i,edges in enumerate(graph,6):
        if any(j in changed for j,_ in edges):
            count+=1
            x=sum(c*v[j] for j,c in edges)
            if x!=v[i]:changed.add(i);v[i]=x
    return v,count

def influence(graph):
    signed=[tuple(int(i==j) for j in range(6)) for i in range(6)]
    unsigned=list(signed)
    for edges in graph:
        signed.append(tuple(sum(c*signed[j][k] for j,c in edges) for k in range(6)))
        unsigned.append(tuple(sum(abs(c)*unsigned[j][k] for j,c in edges) for k in range(6)))
    return sum(map(abs,signed[-1])),sum(unsigned[-1])

def dag_campaign():
    rows=[];corners=0
    for seed in range(8100,8164):
        graph=make_graph(seed);r=Random(seed+1000)
        old=[r.randrange(-4,5) for _ in range(6)]
        cache=full(graph,old)
        s,u=influence(graph)
        observed=max(abs(full(graph,x)[-1]) for x in product((-1,1),repeat=6))
        need(observed==s<=u,"affine bound disagreement")
        corners+=64
        counts=[]
        for density in (1,3,6):
            new=old.copy()
            for j in r.sample(range(6),density):new[j]+=r.choice((-1,1))
            v,count=update(graph,cache,new)
            need(v==full(graph,new),"incremental mismatch")
            counts.append(count)
        rows.append({"seed":seed,"signed":s,"absolute":u,"recomputed":counts})
    return {"graphs":len(rows),"corner_checks":corners,"updates":len(rows)*3,
            "strictly_tighter":sum(x["signed"]<x["absolute"] for x in rows),
            "signed_total":sum(x["signed"] for x in rows),"absolute_total":sum(x["absolute"] for x in rows),
            "full_per_density":24*len(rows),"recomputed_by_density":[sum(x["recomputed"][i] for x in rows) for i in range(3)],
            "densities":[1,3,6],"rows":rows,
            "limits":"exact linear DAG; counts exclude scanning, cache, full verification and CPU; no measured speedup"}

def v2(n):
    need(type(n) is int and n>0)
    return (n&-n).bit_length()-1

def grid(bits,dim,degree):
    need(type(bits) is int and 1<=bits<=8 and type(dim) is int and 1<=dim<=3 and type(degree) is int and 0<=degree<=12)
    points=[a for a in product(range(degree+1),repeat=dim) if sum(a)<=degree]
    points.sort(key=lambda a:(sum(a),a))
    return points,[a for a in points if sum(v2(factorial(k)) for k in a)<bits]

def basis(x,a):
    return product_value(comb(i,j) if i>=j else 0 for i,j in zip(x,a))

def product_value(xs):
    v=1
    for x in xs:v*=x
    return v

def modular_campaign():
    all_points,active=grid(8,3,12)
    need(len(all_points)==455 and len(active)==364)
    triangular=0
    for i,x in enumerate(active):
        need(basis(x,x)==1)
        for a in active[i+1:]:
            need(basis(x,a)==0)
            triangular+=1
    # Verify small finite example: omitted falling-factorial terms vanish.
    small,sa=grid(3,2,4)
    vanished=0
    for a in set(small)-set(sa):
        for x in product(range(8),repeat=2):
            need(product_value(product_value(range(i-j+1,i+1)) for i,j in zip(x,a))%8==0)
            vanished+=1
    # For each active basis, show its scaled integer falling factorial is realizable.
    for a in active:
        f=product_value(factorial(i) for i in a)
        g=1<<v2(f)
        need(any(k*f%256==128 for k in range(256//g)))
    return {"total_degree":12,"modulus":256,"dimensions":3,"full_simplex":len(all_points),"active_grid":len(active),
            "triangular_off_diagonal_checks":triangular,"diagonal_checks":len(active),
            "small_domain_vanishing_checks":vanished,"realizable_binary_basis":len(active),
            "limits":"integer polynomial functions, total degree <=12, exact scalar point-evaluation identification; no general symbolic lower bound"}

def dft(x):
    n=len(x)
    return [sum(v*exp(-2j*pi*k*t/n) for t,v in enumerate(x)) for k in range(n)]

def idft(x):
    n=len(x)
    return [sum(v*exp(2j*pi*k*t/n) for k,v in enumerate(x)).real/n for t in range(n)]

def spectrum(x):return [abs(v) for v in dft(x)]

def spectral_error(x,target):
    return sqrt(sum((a-b)**2 for a,b in zip(spectrum(x),target))/max(1e-30,sum(v*v for v in target)))

def iaaft(x,seed,iterations=20):
    need(4<=len(x)<=128 and 1<=iterations<=100 and all(isfinite(v) for v in x))
    sorted_x=sorted(x)
    # Normalize only the spectral computation; preserve original sample values.
    scale=max(map(abs,x)) or 1
    def normalized(values):return [v/scale for v in values]
    target=spectrum(normalized(x))
    y=list(x);Random(seed).shuffle(y)
    best=list(y);initial=error=spectral_error(normalized(y),target)
    for _ in range(iterations):
        yf=dft(normalized(y))
        # Real input gives conjugate symmetry; tolerate roundoff in inverse.
        p=[v/abs(v) if abs(v)>1e-12 else 1+0j for v in yf]
        z=idft([a*b for a,b in zip(target,p)])
        order=sorted(range(len(x)),key=lambda i:(z[i],i))
        y=[0]*len(x)
        for i,v in zip(order,sorted_x):y[i]=v
        current=spectral_error(normalized(y),target)
        if current<error:best=list(y);error=current
    need(sorted(best)==sorted_x and isfinite(initial) and isfinite(error) and error<=initial)
    return best,initial,error

def surrogate_campaign():
    rows=[]
    for seed in range(8200,8216):
        r=Random(seed)
        for regime in ("periodic","ar1"):
            x=[]
            for i in range(32):
                x.append((sin(2*pi*i/8)+.2*r.gauss(0,1)) if regime=="periodic" else (.8*(x[-1] if x else 0)+r.gauss(0,1)))
            y,a,b=iaaft(x,seed)
            rows.append({"seed":seed,"regime":regime,"shuffle_error":round(a,10),"iaaft_error":round(b,10),"rank_exact":sorted(x)==sorted(y)})
    return {"series":len(rows),"iterations":20,"length":32,"strict_improvement":sum(x["iaaft_error"]<x["shuffle_error"] for x in rows),
            "mean_shuffle":round(mean(x["shuffle_error"] for x in rows),10),"mean_iaaft":round(mean(x["iaaft_error"] for x in rows),10),
            "rows":rows,"limits":"best-so-far includes initial shuffle; not a hypothesis test, exact spectrum, independent surrogate, or equal-cost comparison"}

def campaign():return {"schema":"csu-research-v2","dag":dag_campaign(),"grid":modular_campaign(),"iaaft":surrogate_campaign()}
if __name__=="__main__":print(json.dumps(campaign(),sort_keys=True,indent=2,allow_nan=False))
