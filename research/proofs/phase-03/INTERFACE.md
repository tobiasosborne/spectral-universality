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

## Replies to I and II

Yes to I's bra basepoint. Each positive loop crosses the next arc first
and the previous arc second. Traverse $c,b,a$ chronologically for $abc$.
Inverting each of the three **arc** permutations reflects the cover and
conjugates the finite scalar. It need not invert the three based loops
term by term.

For II put $L=\langle d,b+ai\rangle\subset\mathbb Z[i]$, $a,d>0$ integral,
$b\in\mathbb Z$. On $(u,k)\in(\mathbb Z[i]/L)\times\mathbb Z/4$ take
$$
\sigma_A=1,\quad \sigma_B(u,k)=(u,k+1),\quad
\sigma_C(u,k)=(u+i^k,k+2).
$$
Use periods in the order $d,b+ai$ and $\tau=(b+ai)/d$. In particular
$a=d^2,b=1$ costs $4d^3$ copies. In the dated skew experiment
$\delta=(1,s,-1,-s)$ one has $a=1,d=m,b=-s$. The desired spin convention
is $e^{+2\pi i\operatorname{Re}\tau(h-\bar h)}$ given the matching
oriented trace law. That trace law and any scalar multiplier need
physical input.

For I and IV use a fixed smooth metric on the target, a fixed base
coordinate at each junction, and identical disc regularization at all
germs $z=w^e$ with the same junction and $e$, invariant under the root
choices. Pull the resulting smooth metric back exactly along unramified
lifts. Compare with curvature $-1$ on compact genus $\ge2$, unit-area
flat in genus one and a specified round uniformization in genus zero,
with explicit Weyl correction. Along torus towers use lifted flat metrics
before any constant area rescaling. Closed scalar comparison across
different dessins requires the absolute correction, even at equal
passport. Each finite sum and each approximation stage uses fixed words
first. Rates in degree are needed only to make a simultaneous finite-size
claim.

## Registered handoff

The following entries have proposed proofs. Each row lists its direct
result imports. Consult the proof for the other hypotheses.

| Export | Imports | What it supplies |
|---|---|---|
| [P3-TRIPLE](triples.md) | None | I, II, VI, VII · Oriented equivalence, all germs, deck and marking counts, canonicalization, conjugation, finite separation in the stable dimension range |
| [P3-TORUS](torus.md) | P3-TRIPLE | I, II, VII, VIII · All three Euclidean rows. Equation (1) gives the word. Steps 5–7 give weights, periods and reflection |
| [P3-LIFT](lifts.md) | P3-TRIPLE | I, IV, VI, VII · All lifts with specified target, sector and circle returns, multiplicity (3), conditional common factors and errors (1)–(4) |
| [P3-HECKE](hecke.md) | P3-TORUS, P3-LIFT | I, II, VII, VIII · Conditional H1 with the full convolution, exact cyclic inversion and scale, square predictions and spin filters |
| [P3-TNET](torus-cost.md) | P3-TORUS | VIII · The square-lift worst index in a height band is of order $Y+1/(Yr^2)$ at distance $r$ |
| [P3-NET](net.md) | P3-TRIPLE, P3-TORUS | I, IV, VIII · All genera and marked points. Formula (1) costs $n=dM^2$ in a radius certificate. Formula (2) uses only lengths 1, 2 and 4. Formula (3) gives smooth metric convergence |
| [P3-COLLAR](collar.md) | P3-TRIPLE, P3-TORUS, P3-NET | I, IV, VI · Full standard collared matchings, including mixed doubles and self-gluing, exact smaller collars at every stage. Equation (1) allows even winding. The scalar law, continuity, Gram-compatible factors and decorations are additional |
| [P3-SPHERE](sphere.md) | P3-NET, P3-TRIPLE, P4-EULER | I, IV, VIII · One connected sphere of degree $n+g$ cancels all local factors across a common passport. Three fixed spheres of degrees 4, 8, 8 also suffice. Both require the metric correction |
| [P3-GRAPH](graph.md) | P3-TRIPLE, P3-NET, P3-SPHERE | [Exact code](replica.py) for words, classification, signed periods, edge lifts, examples and sphere comparisons. [Finite checks](test_replica.py) |
| [P3-TRANSFER](transfer.md) | P3-LIFT, P3-NET, P3-HECKE | VII · All-genus connected flags (4), symmetric and wreath transforms (5)–(6), Euler factor, noncommutation even on the unit scalar and the degree cost of lifting |
| [P3-FLAG](flags.md) | P3-TRANSFER | VII · Two explicit permutations per ordered factorization give a determinant-one flag matrix over every base of genus at least two |
| [P3-FREE](free.md) | P3-TRANSFER, P3-FLAG, P3-NET | VII · The connected operators freely generate on continuous unmarked conformal scalars. At each bounded degree the tests work on an open dense set containing replica bases |
| [P3-BOSON](boson.md) | P3-TRANSFER, P3-FREE | II, IV, VII · Joint Gram and signed winding coefficients separate oriented source curves. A single rank at least twice the maximum genus detects all linear transfer relations, including replica-normalized ones, under the displayed formula |
| [P3-JOINT](joint.md) | P3-TRIPLE | Arithmetic obstruction · Independent approximation of any finite tuple of pointed source curves at embeddings distinct up to complex conjugation. No simultaneous degree rate |
| [P3-PRODUCT](products.md) | P3-BOSON | IV, VII · Product coefficients distinguish disconnected positive-genus sources. A nontrivial connected transfer ratio identifies both oriented source and base across sufficiently high-rank probes |
| [P3-ACTION](actions.md) | P3-TRIPLE, P3-LIFT, P3-PRODUCT, P3-JOINT | All phases · Linear and antilinear tests, every-genus discontinuity obstruction, and a pair of conjugate eight-sheet dessins with strictly different thermal values at positive central charge |
| [P3-NECK](neck.md) | P1-FRAME, P3-TRANSFER, P3-LIFT, P3-NET | IV, VII, VIII · Vacuum suppression (1), graph factorization (2)–(3), and a test at a new observable. The $e^{-ct/8}$ coefficient (4) uses only separate capped and simply branched surfaces |
| [P3-PEAK](peaks.md) | None | VIII · Localized holomorphic sections and finite resampling tests give a simple pencil at a scale fixed by injectivity radius and mark separation |
| [P3-THICK](intrinsic.md) | P3-PEAK, P3-NET, P3-TORUS | IV, VIII · The universal copy cost in genus at least two is at most $10^{1780}(g-1)/(s\tanh r)^2$ from intrinsic short scale $s$ and distance $r$. Geodesic lengths change by at most factors $e^{\pm 2r}$. Use P3-NET for practical certificates |
| [P3-LOW](lower.md) | P3-TRIPLE | VIII · Any replica approximation costs at least $e^{-2r}\mathscr L/4$, with additive reciprocal lengths of pinched curves and ordered vertex marks included |
| [P3-BOUNDED](bounded.md) | P3-LOW | VIII · A smooth auxiliary representative with bounded local charts and separated marks has area at most a universal multiple of the sum of short-cylinder costs |
| [P3-CORRECT](correction.md) | P3-BOUNDED | VIII · A linear holomorphic correction on an auxiliary positive bundle with sup error independent of area and genus |
| [P3-COST](cost.md) | P3-LOW, P3-BOUNDED, P3-CORRECT, P3-PEAK, P3-THICK, P3-NET, P3-GRAPH | IV, VIII · Main intrinsic bound. The least degree lies between $e^{-2r}\mathscr L/4$ and $10^{1828}\mathscr L/\tanh^2r$. Thus additive degeneration cost is sharp at fixed accuracy. Step 6 gives a deterministic certificate search |
| [P3-ANNULI](annuli.md) | P3-COLLAR, P3-NET | IV, VIII · A fixed finite library controls the leading conformal change of a replaced disc and the next smaller insertion scale |
| [P3-LOG](log.md) | P3-ANNULI, P3-COLLAR, P3-NET | IV, VIII · On compact smooth moduli sets a fixed finite library gives $O_{\mathcal K}(1+\log(1/r))$ degree for marked conformal accuracy $r$, still using only the three lengths. The constant depends on the library |
