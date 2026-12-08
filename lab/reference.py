"""Small public models; no dependency on historical private implementations."""
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb
import json
import zlib

MAX = 1 << 20

def budget_remaining(total, compute, verify):
    if any(type(x) is not int or x < 0 for x in (total, compute, verify)):
        raise ValueError("nonnegative integer budgets required")
    if compute + verify > total:
        raise ValueError("budget exceeded")
    return total - compute - verify

@dataclass(frozen=True)
class ORSet:
    adds: frozenset = frozenset()
    removed: frozenset = frozenset()

    def __post_init__(self):
        if type(self.adds) is not frozenset or type(self.removed) is not frozenset:
            raise ValueError("immutable sets required")
        if any(type(pair) is not tuple or len(pair)!=2 or not all(type(v) is str for v in pair) or not pair[1] for pair in self.adds):
            raise ValueError("invalid add record")
        tags={t for _,t in self.adds}
        if len(tags)!=len(self.adds) or not self.removed<=tags:
            raise ValueError("conflicting tag or unobserved removal")
    def add(self, item, tag):
        if not isinstance(item, str) or not isinstance(tag, str) or not tag:
            raise ValueError("string item and unique tag required")
        if tag in self.removed or any(t == tag for _, t in self.adds):
            raise ValueError("tag reused")
        return ORSet(self.adds | {(item, tag)}, self.removed)

    def remove(self, item):
        return ORSet(self.adds, self.removed | {t for x, t in self.adds if x == item})

    def merge(self, other):
        adds = self.adds | other.adds
        if len({t for _, t in adds}) != len(adds):
            raise ValueError("conflicting tag")
        return ORSet(adds, self.removed | other.removed)

    def visible(self):
        return frozenset(x for x, t in self.adds if t not in self.removed)

def _bounded(data):
    if not isinstance(data, bytes) or len(data) > MAX:
        raise ValueError("bytes with length <= 1 MiB required")

def _header(mode, data, ref):
    return bytes([mode]) + len(data).to_bytes(4, "big") + sha256(data).digest() + (sha256(ref).digest() if mode == 2 else b"")

def candidates(data, ref=None):
    _bounded(data)
    if ref is not None:
        _bounded(ref)
    out = [_header(0, data, ref) + data,
           _header(1, data, ref) + zlib.compress(data)]
    if ref is not None and len(data) == len(ref):
        delta = bytes(a ^ b for a, b in zip(data, ref))
        out.append(_header(2, data, ref) + zlib.compress(delta))
    return out

def encode(data, ref=None):
    return min(candidates(data, ref), key=len)

def decode(frame, ref=None):
    if not isinstance(frame, bytes) or len(frame) < 37 or len(frame) > MAX + 69:
        raise ValueError("invalid frame")
    mode, n = frame[0], int.from_bytes(frame[1:5], "big")
    if n > MAX or mode not in (0, 1, 2):
        raise ValueError("invalid header")
    if mode == 2:
        if len(frame) < 69 or ref is None:
            raise ValueError("reference required")
        _bounded(ref)
        if len(ref) != n or sha256(ref).digest() != frame[37:69]:
            raise ValueError("reference mismatch")
    payload = frame[69 if mode == 2 else 37:]
    if mode == 0:
        data = payload
    else:
        try:
            obj = zlib.decompressobj()
            data = obj.decompress(payload, n + 1)
        except zlib.error as exc:
            raise ValueError("bad compressed stream") from exc
        if not obj.eof or obj.unused_data or obj.unconsumed_tail or len(data) != n:
            raise ValueError("invalid compressed stream")
        if mode == 2:
            data = bytes(a ^ b for a, b in zip(data, ref))
    if len(data) != n or sha256(data).digest() != frame[5:37]:
        raise ValueError("integrity mismatch")
    return data

def repetition_error(n, p, common=Fraction(0)):
    p, common = Fraction(p), Fraction(common)
    if type(n) is not int or n < 1 or n > 99 or n % 2 == 0 or not 0 <= p <= 1 or not 0 <= common <= 1:
        raise ValueError("odd n in [1,99] and valid probabilities required")
    logical = sum(comb(n,k) * p**k * (1-p)**(n-k) for k in range(n//2+1,n+1))
    return common + (1-2*common)*logical

def main():
    a = ORSet().add("x", "A:1")
    left, right = a.remove("x"), a.add("x", "B:1")
    ref = bytes(range(256))*16
    data = b"X"+ref[1:]
    frame = encode(data,ref)
    print(json.dumps({
        "scope":"educational reference models",
        "budget_remaining":budget_remaining(128,125,3),
        "converged_visible":sorted(left.merge(right).visible()),
        "codec_bytes":len(frame),
        "codec_roundtrip":decode(frame,ref)==data,
        "logical_errors":{str(n):str(repetition_error(n,Fraction(1,10))) for n in (1,3,5)}
    },indent=2))
if __name__=="__main__":
    main()
