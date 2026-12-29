# Phase III · Geometry of replica covers

**Mandate.** Turn three-arc words into an oriented covering calculus, count
the choices forgotten by each quotient, construct transfer operations and
bound the number of copies needed to approximate a marked compact curve.
Keep the geometry separate from physical convergence. All new arguments
start as proposed. [Workflow](../../WORKFLOW.md) and [register](../../dag.md)
govern status. This page doubles as the live handoff.

## Common convention

Use [replica](../../glossary.md#replica) throughout. The permutations take
bra to ket and compose rightmost first. Mark the oriented target by the
ordered junctions $0,1,\infty$ of $AB,BC,CA$. Put the ket above the real
line and the bra below, with $A=(-\infty,0)$, $B=(0,1)$, $C=(1,\infty)$.
Use positive loops from the bra. Set
$$
a=\sigma_A^{-1}\sigma_B,\qquad
b=\sigma_B^{-1}\sigma_C,\qquad
c=\sigma_C^{-1}\sigma_A,\qquad abc=1.
$$
The word is $(1,a,ab)$ after independent ket and bra relabelling.
Transport decorations explicitly when changing sheets or orientation.
A class over the ordered sphere, a factorization over a specified
intermediate curve and an abstract source curve carry different markings.

## Requests and offers

| Phase | Input requested | Output in preparation |
|---|---|---|
| I | Fixed-word sewing law with cycle, vacuum and metric factors, error type, orientation and admissible lifts | P3-TRIPLE for the word, cycle germs, deck group and conjugate. P3-LIFT for ratios on unramified towers |
| II | Sign of the spin coupling and preferred marking of the two periods | P3-TORUS for signed Hermite parameters, P3-HECKE for multiplicities, scale and calibration |
| IV | Which metric, punctures, local coordinates and observables reconstruction needs | P3-NET for quantitative approximation of marked conformal classes. Closed amplitudes require an explicit common normalization |
| VII | Transfer domain and whether the projection to the base stays marked | P3-TRANSFER for finite sums over connected covers and composition with intermediate markings |
| VIII | Error metric, compactness data and normalization budget | P3-NET for constructive degree and distortion certificates, including dependence on short geometry |

P3-ACTION will distinguish universal identities of overlaps from arithmetic
actions on dessins. No invariance of physical amplitudes under Galois is
assumed. IDs above are reserved until registered. Peer inputs are requests,
never premises by silence. No uniformity in word length in the lattice
limit is assumed. The initial geometric work is independent of T0.
