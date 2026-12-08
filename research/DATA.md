# Compression, memory & distributed state

[Atlas](PROJECTS.md) · [Evidence](EVIDENCE.md)

**Fractal-Bit / μ-NEXUS** investigate compact, bounded representations and exact reconstruction. A shared reference can reduce storage only when its acquisition, retention and distribution costs are counted.

**Ω-ACI** studies an observed-remove set where additions carry unique tags and deletion records only observed tags. The public model merges add and remove sets by union. Associativity, commutativity and idempotence follow from set union under well-formed input. Eventual delivery is still required for convergence, and tag uniqueness is an external assumption.

**Ω-MEMORY / CSU-FEDERATION** address versioned knowledge, provenance and binding contracts to concrete components. Authentication, authorization, freshness and recovery are separate properties.

## Reproduce

```bash
python -m unittest discover -s tests -v
python lab/reference.py
```

Research directions: compare against established codecs with all metadata counted; evaluate memory retrieval on independently labeled tasks; test authenticated exchange across partitions; prohibit unsafe deletion-marker collection until causal stability is established.

Reference: [Shapiro et al., CRDT research report](https://inria.hal.science/inria-00555588).
