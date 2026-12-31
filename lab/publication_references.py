"""New bounded teaching references for F02/F11/F15, not recovered private engines."""
from fractions import Fraction
from itertools import product
import json

def schur_certificate(a,b,d,witness):
    """Exact scalar Schur certificate for d>0."""
    if any(type(x) is not int or abs(x)>10000 for x in (a,b,d)) or d<=0:
        raise ValueError("invalid domain")
    if type(witness) is not Fraction:
        raise ValueError("exact rational witness required")
    return witness == Fraction(a*d-b*b,d)

def contract_step(x):
    if type(x) is not int or abs(x)>1000000:
        raise ValueError("invalid state")
    return divmod(x,2)

def contract_restore(q,r):
    if type(q) is not int or type(r) is not int or r not in (0,1) or abs(q)>500000:
        raise ValueError("invalid residual")
    x=2*q+r
    if abs(x)>1000000:
        raise ValueError("invalid reconstructed state")
    return x

def compose(value, steps, budget):
    """Pure finite composition; no external invocation or authority."""
    if type(value) is not int or abs(value)>1000000 or type(budget) is not int or not 0<=budget<=32:
        raise ValueError("invalid input")
    if type(steps) is not tuple or len(steps)>budget:
        raise ValueError("budget")
    for step in steps:
        if step=="double": value*=2
        elif step=="increment": value+=1
        else: raise ValueError("unbound reference")
        if abs(value)>1000000: raise ValueError("state bound")
    return value

def campaign():
    counts={"F02":0,"F11":0,"F15":0}
    for a,b,d in product(range(-4,5),range(-4,5),range(1,6)):
        exact=Fraction(a)-Fraction(b*b,d)
        if not schur_certificate(a,b,d,exact) or schur_certificate(a,b,d,exact+1):
            raise AssertionError("certificate")
        counts["F02"]+=2
    for x in range(-1000,1001):
        q,r=contract_step(x)
        if contract_restore(q,r)!=x or abs(q)>abs(x):
            raise AssertionError("reconstruction")
        counts["F11"]+=1
    for n in range(7):
        for ops in product(("double","increment"),repeat=n):
            a,b=1,0
            for op in ops:
                if op=="double": a,b=2*a,2*b
                else: b+=1
            for x in range(-10,11):
                if compose(x,ops,n)!=a*x+b:
                    raise AssertionError("composition")
                counts["F15"]+=1
    return {"scope":"finite mathematical teaching references only","checks":counts}
if __name__=="__main__":
    print(json.dumps(campaign(),sort_keys=True))
