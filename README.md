# A spectral theory of universality

**Can three pieces of a quantum vacuum reveal an entire field theory?**

We study how singularities of analytic functions encode physical spectra.
One example relates real poles of Painlevé II to entanglement energies.
Another asks what we can recover by permuting copies of a ground state on three fixed arcs.

[Scientific programme](research/programme.md) · [Research note (PDF)](research/2026-12-29/universality.pdf) · [Data and source (ZIP)](research/2026-12-29/universality-reproduction.zip)

## Research record

The [research overview](research/README.md) links the numerical experiments
and proposed proofs. The lattice-to-continuum step remains open.
The [results DAG](research/dag.md) distinguishes open questions, proposed
arguments and numerical evidence. See the [glossary](research/glossary.md)
for notation, definitions and sources, and the [workflow](research/WORKFLOW.md)
for review conventions.

## Checks and reproduction

From the repository root, with Python 3.11 or later, run

```sh
python3 -B research/check.py
python3 -B -m unittest discover -s research/tests
```

The checks use the Python standard library. The
[reproduction guide](research/2026-12-29/README.md) lists the additional
dependencies for numerical reruns and rebuilding the PDF. Run those in a
separate extracted copy to preserve the dated record. To explore both
examples offline, open the local [interactive figures](research/figures.html)
in a browser.

The research record and its [note on numerical methods](docs/adr/0029a-independent-research-diagnostics.md)
originated in [PadeTaylor.jl at `ffedde8`](https://github.com/tobiasosborne/PadeTaylor.jl/tree/ffedde8f996d8430919433f3ea76c388114153cb).
See [LICENSE](LICENSE) for the licence.
