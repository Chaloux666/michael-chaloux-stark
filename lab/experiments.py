"""Deterministic synthetic comparisons; reference models, not Ω19 reproductions."""
from bisect import bisect_left, bisect_right
from math import exp, isfinite, sin
from random import Random
import json
from statistics import mean
from lab.reference import encode, candidates, decode

class SpatialIndex:
    def __init__(self, points):
        rows = []
        for i, (x, y) in enumerate(points):
            if not isfinite(x) or not isfinite(y):
                raise ValueError("finite coordinates required")
            rows.append((x, y, i))
        self.rows = tuple(sorted(rows))
        self.xs = tuple(x for x, _, _ in self.rows)

    def query(self, box):
        x0, y0, x1, y1 = box
        if not all(map(isfinite, box)) or x0 > x1 or y0 > y1:
            raise ValueError("invalid bounds")
        lo = bisect_left(self.xs, x0)
        hi = bisect_right(self.xs, x1)
        return sorted(i for _, y, i in self.rows[lo:hi] if y0 <= y <= y1), hi-lo

def scan(points, box):
    x0,y0,x1,y1 = box
    return [i for i,(x,y) in enumerate(points) if x0 <= x <= x1 and y0 <= y <= y1]

def forecast(series, eta=0.5, discount=0.95):
    """One-step predictions. At t all inputs and loss updates come from times < t."""
    if not 0 <= eta <= 10 or not 0 <= discount <= 1:
        raise ValueError("invalid hyperparameters")
    if not all(isfinite(x) and abs(x) <= 1000 for x in series):
        raise ValueError("bounded finite observations required")
    losses=[0.0]*3
    out=[]
    for t in range(2,len(series)):
        prev=series[t-1]
        preds=[prev, 2*prev-series[t-2], mean(series[max(0,t-8):t])]
        base=min(losses)
        weights=[exp(-eta*(v-base)) for v in losses]
        combined=sum(w*v for w,v in zip(weights,preds))/sum(weights)
        out.append((preds[0],preds[1],preds[2],combined))
        # The target is observed only after recording predictions.
        losses=[discount*l+(y-series[t])**2 for l,y in zip(losses,preds)]
    return out

def spatial_campaign(seed=1901, n=4096, q=120):
    rng=Random(seed)
    points=[(rng.random(),rng.random()) for _ in range(n)]
    idx=SpatialIndex(points)
    examined=0
    matches=0
    for _ in range(q):
        x,y=rng.random(),rng.random()
        box=(x,y,min(1,x+.04),min(1,y+.04))
        actual,count=idx.query(box)
        expected=scan(points,box)
        if actual != expected:
            raise RuntimeError("spatial mismatch")
        examined+=count
        matches+=len(actual)
    return {"points":n,"queries":q,"exact_queries":q,"scan_candidates":n*q,
            "index_candidates":examined,"returned_matches":matches,
            "limitation":"candidate counts only; construction, sorting and CPU not compared"}

def time_campaign(seed=1902, count=40, length=120):
    rng=Random(seed)
    results={}
    names=["last","trend","mean8","mixture"]
    for regime in ("stationary","trend","seasonal","shift"):
        losses=[0.0]*4
        n=0
        for _ in range(count):
            offset=rng.uniform(-1,1)
            slope=rng.uniform(-.04,.04)
            phase=rng.uniform(0,6.28)
            values=[]
            for t in range(length):
                center={"stationary":offset,"trend":offset+slope*t,
                        "seasonal":offset+sin(t*.2+phase),
                        "shift":offset+(1 if t>=length//2 else 0)}[regime]
                values.append(center+rng.gauss(0,.1))
            for t,preds in enumerate(forecast(values),2):
                for i,p in enumerate(preds):
                    losses[i]+=(p-values[t])**2
                n+=1
        results[regime]={"predictions_per_policy":n,
                         "mse":{k:round(v/n,9) for k,v in zip(names,losses)}}
    return {"series_per_regime":count,"series_length":length,"results":results,
            "limitation":"same observed history, not equal CPU; synthetic generators only"}

def codec_campaign(seed=1903,count=24,size=8192):
    rng=Random(seed)
    total={}
    for kind in ("related","independent","repetitive"):
        standard=chosen=ref_cost=0
        for _ in range(count):
            ref=rng.randbytes(size)
            if kind=="related":
                data=bytearray(ref)
                for j in rng.sample(range(size),16): data[j]^=1
                data=bytes(data)
            elif kind=="independent": data=rng.randbytes(size)
            else: data=b"A"*size
            base=min(candidates(data),key=len)
            frame=encode(data,ref)
            if decode(frame,ref)!=data:
                raise RuntimeError("codec mismatch")
            standard+=len(base)
            chosen+=len(frame)
            ref_cost+=len(ref)
        total[kind]={"baseline_bytes":standard,"chosen_bytes":chosen,
                     "chosen_plus_separate_reference_bytes":chosen+ref_cost}
    return {"corpora_per_kind":count,"bytes_per_corpus":size,"results":total,
            "limitation":"reference acquisition and storage are not free"}

def run():
    return {"schema":"csu-public-reference-v1","seeds":[1901,1902,1903],
            "spatial":spatial_campaign(),"forecast":time_campaign(),"codec":codec_campaign()}
if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
