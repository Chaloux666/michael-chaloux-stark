"""Independent workload for PR 15. Exact inclusive rectangles on frozen point sets."""
from bisect import bisect_left, bisect_right
from math import isfinite
from functools import lru_cache


class DualAxis:
    """Keep two sorted projections and visit the smaller candidate interval."""

    def __init__(self, points):
        self.points = tuple((x, y) for x, y in points)
        if any(not isfinite(x) or not isfinite(y) for x, y in self.points):
            raise ValueError("finite coordinates required")
        self.axes = tuple(self._axis(i) for i in (0, 1))

    def _axis(self, i):
        ids = tuple(sorted(range(len(self.points)), key=lambda j: self.points[j][i]))
        return tuple(self.points[j][i] for j in ids), ids

    def query(self, box):
        if len(box) != 4 or not all(map(isfinite, box)) or box[0] > box[2] or box[1] > box[3]:
            raise ValueError("invalid bounds")
        candidates = []
        for i, (axis, ids) in enumerate(self.axes):
            lo = bisect_left(axis, box[i])
            hi = bisect_right(axis, box[i+2])
            candidates.append((hi-lo, i, lo, hi))
        visits, i, lo, hi = min(candidates)
        other = 1-i
        indices = self.axes[i][1]
        hits = sorted(j for j in indices[lo:hi]
                      if box[other] <= self.points[j][other] <= box[other+2])
        return hits, visits


def benchmark():
    import platform
    from random import Random
    from statistics import median
    from time import perf_counter_ns
    import numpy as np
    from lab.experiments import SpatialIndex, scan

    def array_query(points):
        x, y = np.asarray(points, dtype=float).T.copy()
        return lambda b: tuple(np.flatnonzero(
            (x >= b[0]) & (y >= b[1]) & (x <= b[2]) & (y <= b[3])).tolist())

    def sorted_query(points):
        x, y = np.asarray(points, dtype=float).T.copy()
        order = y.argsort(kind="stable")
        ys = y[order]
        xs = x[order]

        def query(box):
            lo = ys.searchsorted(box[1], side="left")
            hi = ys.searchsorted(box[3], side="right")
            interval = xs[lo:hi]
            ids = order[lo:hi][(interval >= box[0]) & (interval <= box[2])]
            ids.sort()
            return tuple(ids.tolist())
        return query

    def index_query(index):
        return lambda b: tuple(index.query(b)[0])

    engines = [("single", lambda p: index_query(SpatialIndex(p))),
               ("dual", lambda p: index_query(DualAxis(p))), ("numpy", array_query), ("sorted_y", sorted_query)]
    rows = []
    for seed in (1701, 1702, 1703):
        for n in (4096, 32768):
            for mode in ("uniform", "cluster", "vertical"):
                rng = Random(seed)
                if mode == "uniform":
                    pts = [(rng.random(), rng.random()) for _ in range(n)]
                elif mode == "cluster":
                    pts = [(rng.gauss(.5, .1), rng.gauss(.5, .1)) for _ in range(n)]
                else:
                    pts = [(.5, rng.random()) for _ in range(n)]
                boxes = [(0., 0., 1., 1.), (.5, 0., .5, 1.), (0., 0., 0., 0.),
                         (*pts[0], *pts[0])]
                for i in range(64):
                    x = .45 if mode == "vertical" else rng.random()*.9
                    y = rng.random()*.99
                    boxes.append((x, y, x+.1, y+.01))
                expected = [tuple(scan(pts, b)) for b in boxes]
                samples = {key: [] for key, _ in engines}
                for i in range(len(engines)):
                    for key, factory in engines[i:] + engines[:i]:
                        start = perf_counter_ns()
                        query = factory(pts)
                        built = perf_counter_ns()
                        answers = [query(b) for b in boxes]
                        end = perf_counter_ns()
                        if answers != expected:
                            raise ArithmeticError((seed, n, mode, key))
                        cached = lru_cache(maxsize=68)(query)
                        for b in boxes:
                            cached(b)
                        before = perf_counter_ns()
                        replay = [cached(b) for b in boxes]
                        after = perf_counter_ns()
                        if replay != expected:
                            raise ArithmeticError("cached replay")
                        samples[key].append([built-start, end-built, end-start, after-before])
                        cached.cache_clear()
                        del cached, query, replay, answers
                medians = {key: list(map(median, zip(*values))) for key, values in samples.items()}
                rows.append(dict(seed=seed, n=n, distribution=mode, samples=samples, medians=medians))
    return dict(python=platform.python_version(), numpy=np.__version__, unit="ns",
                columns=["build", "batch", "total", "warm_68_cached"], rows=rows)


if __name__ == "__main__":
    import json
    print(json.dumps(benchmark(), indent=2))
