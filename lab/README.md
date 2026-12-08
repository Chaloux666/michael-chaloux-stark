# Public reference lab

These standalone educational models are newly authored public references, not copies or substitutes for historical private implementations.

Run from repository root:

```bash
python -m unittest discover -s tests -v
python lab/reference.py
```

No third-party Python packages are required. The demonstration outputs JSON: budget balance, observed-remove convergence, chosen codec size and exact rational error probabilities. The codec demonstration is not a production security boundary: decompression is capped, inputs are limited, and SHA-256 detects accidental mismatch but is not authentication. Unique distributed tags must be allocated outside the OR-set. The quantum calculation is classical and idealized.
