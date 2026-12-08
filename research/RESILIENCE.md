# Resilience, quantum models & defensive security

[Atlas](PROJECTS.md) · [Evidence](EVIDENCE.md)

**Ω-QUANTUM** investigates ideal error correction. For independent bit flips of probability p, majority voting over three bits gives 3p²−2p³. Five bits give 10p³−15p⁴+6p⁵. These equations do not model a full quantum device, gate errors or phase noise.

A common flip with probability c, independent of the individual flips, gives logical error c+(1−2c)P. For c≤1/2 the common-mode term is a lower bound. Redundancy alone cannot provide independence.

**ROOT GUARD / Trust Continuity / Ω-SENTINEL** explore authenticated artifacts, anti-rollback policy, independent witnesses and defensive monitoring. A valid signature does not establish freshness; a hash is not proof of authorship; co-located witnesses share a failure domain.

## Research tasks

- Compare ideal noise models with correlated noise and realistic simulation.
- Test anti-rollback against restored snapshots using independently anchored state.
- Audit dependency provenance and isolate secrets from public artifacts.
- Use only authorized environments for security testing.

[Public reference equations](../lab/reference.py) · [NIST post-quantum standards](https://csrc.nist.gov/projects/post-quantum-cryptography).
