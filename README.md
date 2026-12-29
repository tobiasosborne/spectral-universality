# A spectral theory of universality

This repository records a research programme on recovering information about
physical theories from singularities and replica measurements. Start with the
[research overview](research/README.md), [programme](research/programme.md),
[results and dependencies](research/dag.md), or the
[29 December 2026 note](research/2026-12-29/universality.pdf).
The [offline figures](research/figures.html) illustrate two examples.

The arguments are proposed or conditional and the lattice-to-continuum step
remains open. Numerical examples are diagnostics, not proofs. See the
[research overview](research/README.md) for the standing of each result and
the [workflow](research/WORKFLOW.md) for review conventions.

From the repository root, with Python 3.11 or later, run

```sh
python3 -B research/check.py
python3 -B -m unittest discover -s research/tests
```

The checks use the Python standard library. The
[reproduction guide](research/2026-12-29/README.md) lists the additional
dependencies for numerical reruns and rebuilding the PDF. Run those in a
separate extracted copy to preserve the dated record.

The research record and its associated ADR were imported from
[PadeTaylor.jl at commit ffedde8f996d8430919433f3ea76c388114153cb](https://github.com/tobiasosborne/PadeTaylor.jl/tree/ffedde8f996d8430919433f3ea76c388114153cb).
See [LICENSE](LICENSE) for the licence.
