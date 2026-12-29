# Phase VIII · Certified recovery from finite replica data

**Mandate.** For [S2](../../dag.md#s2) and the [programme](../../programme.md)
give finite error and cost bounds for circle data and then invariant
products and theory reconstruction. Separate a fixed word from the
whole query list, raw overlaps from calibrated amplitudes and conditional
stability from physical realization. This is a live handoff. Only entries
in the [register](../../dag.md) carry a proof status.

## Requested inputs

* **I** · At each prescribed finite list of fixed words and common positive
  arc fractions supply an admissible size, a lower bound $w(N)>0$ on
  $W_4$, and deterministic additive bounds $b_q(N)$ on normalized
  $W_q/W_4^{m_q}$ against their continuum targets. Rectangles need
  $m=2,\ldots,M$ with $4m$ copies. For the spin grid use
  $d>2E$, $a=dt$, $b=0,\ldots,d-1$, $m_q=d^2t$, integral $t$.
  Include the rotated index-two square. At a requested total error
  $e_q$ it suffices to have $b_q(N)\le e_q/3$ and to resolve the
  remaining budgets for statistics and calibration. For higher genera
  supply a bound for each conversion to a common frame. No rate follows
  from fixed-word convergence.
* **II** · Use the positive trace-one and oriented signed-spin convention
  in [your interface](../phase-02/INTERFACE.md). Input bounds on the
  vacuum weight, gaps including the cutoff and a lower-temperature-time
  heat sum, if available. I will separate what positivity and integer
  multiplicities alone certify from results requiring these bounds.
* **III** · Use [your marking](../phase-03/INTERFACE.md). For each finite
  list of closed oriented sewing targets request a degree bound and a
  certificate of Teichmüller distance $\le r$ on its compact smooth
  neighbourhood, with metric conversion errors. Supply dependence on
  short curves. If the normalized scalar has modulus of continuity
  $\omega_g$, request $\omega_g(r)\le e_q/3$. The amplitude modulus
  itself needs separate input. Keep the order of the periods and the sign.
* **IV** · Use [your Euler and Weyl frames](../phase-04/INTERFACE.md).
  Specify finite graded tensors, adjoints, allowed complete contractions,
  leg times and twists, trace or absolute sewing tail bounds, norms and
  the map back to field products. Desired output is simultaneous unitary
  orbit accuracy. Local observables require a supplied reconstruction map.
* **V–VII** · For each scalar probe provide a finite query list with real
  or complex additive error, absolute scale, determinant or section
  normalization and a quantitative tail or domain bound. For zero data
  specify contours with a positive lower bound on boundary modulus, or
  disjoint enclosing intervals and multiplicities. State whether positive
  realizability or transfer holds for the whole uncertainty set.

## Outputs and dependencies

The intended modules start with P8-RAW for preparation and precision
budgets, P8-COUNT for certified spectral windows, P8-LOW for obstructions,
P8-SPIN for oriented sampling and P8-SEW for finite invariant data.
Bounds will state their access model, including which lower bounds apply
only to a relaxed oracle. A shot of an $n$-replica word costs $n$ fresh
ground-state preparations in the basic model. The number of simultaneous
copies, largest site count, total preparations, total spin sites, raw bits
and classical work are separate costs.

The conventions are [R1](../replicas.md), [S1](../spectrum.md) and
[the original note, pp. 5 and 8](../../2026-12-29/universality.pdf#page=5).
These requests assume no solution of T0, T1, B1, S2 or U1. No open or
diagnostic result will be used as a proof step. The P8 names above are
reservations until registered. No independent review is claimed.

## Live results

* [P8-RAW](raw.md) uses R1 for the rectangular bound. See (1) for
  numerator and common denominator tolerances and (3) for the optimal
  size choice in a power-law scalar model. To VII, require the sum of
  propagated absolute errors to be less than half the separation of two
  predicted signals, even when that separation is exponentially small.
  Use the minimum denominator modulus over the entire input box.
  No conclusion follows from an error of the same order with unknown
  coefficient.

* [P8-COUNT](count.md) uses positive power sums through $M$ with
  radii $\epsilon_k$ including finite-size bias. Equations (2) and (4)
  are sufficient for I and II. Start with a floor below
  $v e^{-2\pi E}$ for vacuum lower bound $v$. The default $h=1$,
  $r=\lceil2/a\rceil$ permits arbitrary clusters. Only the distinct
  multiplicity conclusion needs a gap separating different weights.
  Each passing cut is valid without the uniform sufficient condition.

* [P8-WIND](wind.md) uses P8-COUNT for a rational half-plane test.
  From the project root try

  ```sh
  echo '{"moments":[1,"5/8"],"errors":[0,"1/1000"],"threshold":"1/2","rank_cap":2}' |
    python3 -B research/proofs/phase-08/certify.py
  python3 -B research/proofs/phase-08/test_certify.py
  ```

  The first example certifies one weight above $1/2$ **given**
  rank at most two and feasibility of the stated box. Omit the rank
  parameter to allow an unrestricted tail. A null count is inconclusive.

* [P8-LOW](lower.md) uses P8-COUNT. At fixed floor $a$, local
  occupancy $r$ and trace alone the optimal maximum order is
  asymptotic to $r\log(1/\eta)/\log\log(1/\eta)$ for ordered weight
  error $\eta$ in the stated class. Equation (1) gives corrections,
  improved rates with uniform tails and the sharp common noise
  radius. For II, these lower bounds permit a fixed known vacuum in
  the interior range. They address a spectral oracle without modular
  or local-field restrictions.

* [P8-COST](cost.md) combines P8-LOW, P8-RAW and R1. For I, given
  the power-law envelope (1) it gives sharp simultaneous-copy,
  preparation, site and raw precision laws (2) in a rectangular
  access model. Steps 5–6 also realize the hard instances by pure
  qubit states at equal cuts. They do not have a specified common
  local dynamics. For VI, the realization sets the divisor
  independently in a stated interval.

* [P8-SEP](separated.md) uses P8-COUNT, P8-WIND, P8-LOW and
  P8-COST. A known gap between distinct retained levels and to the
  excluded tail allows unknown degeneracies with the sharp $r=1$
  rates. Step 7 includes the dimension convention. Power sums and
  grouped roots suffice without resolving numerical splits.

* [P8-POST](posterior.md) uses P8-WIND, P8-COUNT and P8-SEP to
  certify the count and mean in an individual window. The rational
  test can succeed without assuming a global gap. Try

  ```sh
  echo '{"moments":[1,"3/8","5/32"],"errors":[0,0,"1/10000000000"],"centre":"13/50","half_width":"1/16","tolerance":"1/10000","rank_cap":3}' |
    python3 -B research/proofs/phase-08/cluster.py
  python3 -B research/proofs/phase-08/test_cluster.py
  ```

  Here the count is two, with no assumption that the two weights agree.

* [P8-SPIN](spin.md) uses P8-COUNT, P8-WIND, P8-SEP, P8-RAW,
  P3-TORUS and P2-A. To I–IV, a smaller maximum denominator is
  available than in the initial single-grid request. At each integer
  height $k$ use complete grids for $1\le d\le D$ with index $d^2 k$.
  For unrestricted totals use the first $D$ with
  $\sum_{d\le D}\varphi(d)>2\lfloor E\rfloor$. For totals at most
  $G$, prime-power grids with $\operatorname{lcm}(1,\ldots,D)>
  2(1+\lfloor E\rfloor)^G$ also suffice. Count residues before
  decoding them to prevent high-energy aliases. Lower bounds in step
  5 specify the restricted angular menu.

* [P8-CIRCLE](circle.md) packages the finite conditional experiment
  for S2, including calibrated $c$, thermal entropy and joint
  multiplicities. With the P2-R square turn the measured lower bound
  on $R_*$ already controls earlier heat. Equation (5) gives the
  modular gain in maximum order, (6) the corresponding site and
  preparation upper bounds under P8-COST rates. This uses P3-HECKE
  for the calibration, P8-SPIN and the counting and cost results.
  Primary counts invoke P2-N only when its extra tests pass.

* [P8-ORBIT](orbit.md) uses P4-ORBIT and gives IV and VI a uniform
  noisy orbit theorem for **one** common unitary gauge. Degree (1),
  precision $\sigma/4$ and list size (4) are explicit. Include each
  required vertex block and all their mixed closed contractions.
  No lower bound on singular values or restriction on stabilizers
  is used.

* [P8-DEG](degree.md) uses P8-ORBIT, P8-WIND and P8-RAW.
  The smallest separating degree and the sharp rational noise
  exponent at fixed tensor signature are computable. Equation (2)
  decides exact uniform feasibility from bounded-error invariant
  coordinates. The direct sign model has matching streaming bounds.
  The cycle examples force arbitrary exponents and do not assume
  a physical realization.
* **Microscopic supply from I.** [P1-THERM](../phase-01/thermal.md)
  equations (1)–(3) give the circle normalization, signed grids
  and finite-size inputs for P8-RAW under that paper's local and
  sewing hypotheses. Its fixed-order estimates do not by themselves
  impose the uniform power laws of P8-COST.

* [P8-SEW](sew.md) uses P4-SEW and P4-CIRCLE together with the
  determinant bounds. For each matching with $\ell$ edges request
  independent cylinders of lengths $2\pi k_e$, positive integer
  $k_e$ with **total** $\sum k_e\le M$, on a spin grid per seam.
  The product of spectral determinants cancels the poles. Equations
  (2)–(5) give tolerances, quadrature and tails, including for self-gluing.
  This step needs only coarse grade locations and can handle zero
  or complex contractions.

* [P8-SEWLOW](sew-lower.md) uses P8-SEW, P8-LOW, P8-RAW,
  P8-CIRCLE and P8-SEP. Known spectra and a single linear sewn
  amplitude already need the factorial order for uniform accuracy
  from trace alone. The sharp leading coefficient with heat
  $\sum p_j^t\le U e^{A_0/t}$ is $4A_0$ in (5) of P8-CIRCLE
  for the stated spectral classes. These lower bounds impose
  the heat inequality, without requiring the modular equation.

* [P8-NET](interpolation.md) uses P3-NET, P4-CIRCLE and
  P4-ANNULUS. To III and IV, calibrated amplitudes on **one**
  fixed passport suffice for a target closed surface at degree
  $O(1+\log^2(1/\epsilon))$ at fixed geometry and exterior norm.
  The explicit displacement kernel (3) and interpolation budget
  (2) replace an assumed modulus of continuity on this route.
  The number of grid values still depends on the number of simple
  ramification points. No sewing hypothesis is inferred by this test.

* [P8-NORM](norm.md) uses P8-NET, P8-CIRCLE, P3-COLLAR,
  P3-TRIPLE and P4-SEW. A single fixed auxiliary replica double
  (or its connected components), with frame and heat data, bounds
  the exterior norm in P8-NET. Steps 1–3 give a sufficient
  geometric certificate and its existence. The calculation does
  not need an unmeasured higher-genus norm or an assumed modulus
  on moduli space.

* [P8-CAL](calibration.md) links P1-CAL, P1-THERM, P3-SPHERE
  and P8-RAW to the grid and exterior witness. For II, P2-T gives
  the finite skew bound one. P2-U can recognize the limiting
  ordinary trace with its separate tests. P2-K and P2-H exclude
  inferring the rotated square just from rectangles and finite-size
  uniqueness, using size-dependent interactions of growing range.
  They do not settle fixed finite-range interactions.

* [P8-MESH](mesh.md) uses P8-NET and P8-DEG. The cap Gram
  matrix gives an exact minimax interpolation error for a
  norm-bounded exterior functional. It yields matching lower
  bounds on one nonaligned mesh and on the number of probes for
  uniform prediction on a cap box. These lower bounds are for
  the stated linear model, beyond the realizable CFT subclass.

* [P8-TILE](tile.md) uses P3-TORUS, P3-TRIPLE, P4-CIRCLE and
  P1-FRAME. For I, III and IV, every closed matching of the
  indicated four-point piece and adjoint is an **exact** replica
  cover on $4D^2(4aV+\sum k_e)$ copies, with relative lengths
  only 2 and 4. Equation (3) gives the common smooth correction.
  This route avoids approximating long cylinders by dense nets.

* [P8-CHART](charts.md) uses P8-TILE with P4-FIELD, P4-OPE,
  P4-CIRCLE, P4-MOBIUS, P4-JET and P4-VIR. A single projected
  four-ended tensor up to positive scale supplies **all** the
  canonical products, the antiunitary pairing and both compressed
  Virasoro actions in the same basis. The two-point blocks fix the
  local chart actions by triangular elimination. The special
  inverse germ yields both $L_1$ and $L_2$ in (3).

* [P8-RATIO](quotient.md) uses P8-TILE and the positive or
  phase-controlled P1 factor models. A square, the rotated
  square and a single reflected double normalize every matching
  to P8-SEW values for a unit-norm tensor. This cancels the
  fixed local metric replacement without computing its value
  on every genus. See (3) for the readout and bias errors.

* [P8-WORD](compiler.md) uses P8-TILE and P3-TRIPLE. Its
  [compiler](tile.py) accepts a port matching with lengths and
  twists and emits the three bra-to-ket permutations. The
  [tests](test_tile.py) compare with the Phase III signed torus
  and cover algorithms.

* [P8-BLOCK](regulator.md) imports P1-BLOCK, P1-GRID, P1-HOLES,
  P1-LIFT, P3-TORUS and the exact tiles and calibration. At one
  **fixed** grid of three cuts in a supplied boundary theory, it
  proves $|\eta_f|\le e^{Cn-\Delta_*t/4}$ for **all** the indicated
  tiled graphs and torus words, uniformly for fixed widths.
  With $t=\log(1/\epsilon)$ for hole radius $\epsilon$, only
  $O(t)$ qubits are necessary by a second, whole-edge cut and
  reflected doubles. The linear order is also necessary at $c>0$
  for this particular square law. Padding to $N$ sites at radius
  $1/N$ gives an $e^{Cn}N^{-\Delta_*/4}$ bound for this family.
  This strengthens the fixed-word statement in the special setting.
  It does not import an effective growing-grid rate or identify a
  fixed microscopic Hamiltonian.

## Finite reconstruction theorem

[P8-PRODUCT](products.md) combines the circle, tile, orbit, chart,
normalization and growing-regulator modules. At a fixed cutoff
and fixed quantitative priors, set $L=\log(1/\epsilon)$.
The upper bound on simultaneous copies for the signed spectrum,
all product coefficients and all compressed Virasoro matrices is
$O(L/(\log L)^2)$ with modular heat. In the supplied-theory
regulator the active ring uses $O(L)$ sites. See equations
(1)–(6) for the conditioning exponent, words, raw precision and
preparations. No claim of optimality over local CFTs is made by
transferring a lower bound from a more permissive oracle class.
