# P4-PROJECT · Recover the contractions at specified energies

**Inputs.** A *collared scalar datum* consists of the following.

* Use a set of bosonic boundary types. A piece has finite ordered lists of
  inputs and outputs of these types. Allow disjoint unions, all matchings
  of outputs to inputs of the same type (including self-gluings), relabelling
  and a reflection $\dagger$ exchanging inputs and outputs. A closed
  diagram has a finite complex scalar, invariant under relabelling,
  taking reflection to conjugation, multiplying on disjoint unions with
  empty value one and independent of the order of the gluings. Formal
  finite sums are extended linearly, reflection antilinearly.
* Include, for each type, positive-length self-adjoint cylinders of
  additive length. Every actual leg can be shortened by some positive
  collar length, leaving a piece of the same signature, with the original
  obtained by gluing back those cylinders. All legs of a fixed piece can
  be shortened simultaneously by sufficiently small lengths. Cylinder
  closures are continuous in positive length.
* For every finite list of parallel pieces $F_i$ require positivity of
  $[\mathcal Z(\operatorname{cl}(F_i^\dagger F_j))]_{ij}$, with all
  external labels matched. This includes arbitrary unions of circles.
  Thus $\|F\|_2^2=\mathcal Z(\operatorname{cl}(F^\dagger F))$ is a
  seminorm squared on formal sums. For the geometric application use
  [P4-RP](positivity.md) ⟨1⟩3. The abstract input does not require the
  Weyl law, a CFT or a functor.

Import [P4-HEAT](heat.md) at each type. Suppress the type index on its
$q(t)$, levels $E$, multiplicities $d_E$ and measure $\nu$ where clear.

**Output.** For every finite closed matching $\Gamma$ of actual vertices
$F_v$, the scalars determine complex contractions $z_{\Gamma,\mathbf E}$
at *independently specified* energies on all the edges. Edges between
vertices can be cut and rejoined with formal orthogonal energy projectors.
A circle consisting solely of the projector at $E$ has value $d_E$.
The resulting coloured diagram table satisfies multiplicativity,
conjugation and positivity of all trace pairings, including open ends
joined by bare projected wires. With additional cylinders of lengths
$t_e\ge0$ on the edges, the scalar is
$$
 z_\Gamma(\mathbf t)=\sum_{\mathbf E}
         z_{\Gamma,\mathbf E}\exp(-\textstyle\sum_e t_e E_e).     \tag{2}
$$
This series is absolutely convergent at zero and locally uniformly on
the closed positive orthant. A pure cylinder loop with no actual vertex
is evaluated separately at **positive** total length. Exact bounds follow
below. No matching between different energy spaces is required.

**⟨1⟩1.** A real-time-length cylinder combination
$Q=\sum_j a_j C_{t_j}$, $t_j>0$, has seminorm
$\|f\|_{L^2(\nu)}$ for $f(E)=\sum_j a_j e^{-t_j E}$.
Serial composition acts by multiplication and reflection by conjugation.

**Proof.** Expand the squared norm using $q(t_i+t_j)$ and P4-HEAT (1).
The other assertions use additivity of lengths and self-adjointness.
In particular no cylinder of duration zero is used.

**⟨1⟩2.** Inserting one such combination on each edge defines a
multilinear scalar with
$$
 |z_\Gamma((f_e)_e)|\ \le\
       \prod_v\|F_v\|_2\ \prod_e\|f_e\|_{L^2(\nu_e)} .           \tag{3}
$$

**Proof.** Cut between the disjoint union of vertices and the disjoint
union of edge cylinders. The latter runs from the ordered output list
of the former to its input list. The original scalar is the trace
pairing of the former's adjoint and the latter, with appropriate
relabelled ports. Cauchy–Schwarz and disjoint multiplicativity give
(3), including self-edges. Closed vertices contribute their absolute
values. If a type has empty spectrum, any closed diagram passing through
one of its cylinders has value zero.

**⟨1⟩3.** Each edge argument extends continuously to $L^2(\nu_e)$.
For the energy $A$ insert the function $\mathbf1_{\{A\}}$ and denote
the operation by $P_A$. These limits can be taken simultaneously.

**Proof.** The approximations of P4-HEAT ⟨1⟩4 at singleton sets are
finite linear combinations of positive integer-length cylinders.
The singleton indicators span a dense subspace by discreteness. Apply
(3) to the telescoping difference of two evaluations. The factors
in the other slots stay bounded in $L^2$. This gives the unique extension
and also an error estimate, with the norm of the error in one slot
and the norms of the other actual arguments in each telescoping term.

**⟨1⟩4.** Projected wires obey the claimed algebra and positivity.

**Proof.** On a finite string use the approximations of ⟨1⟩3 with
their common supremum bounds for each fixed energy and their $L^1$
convergence from P4-HEAT ⟨1⟩4. Serial products converge in $L^1$ and
$L^2$ by telescoping. Thus $P_A P_B=\delta_{AB}P_A$ and
$C_t P_A=e^{-tA}P_A$ in every such evaluation. A closed string with
no vertex uses the integral of the product, hence the $L^1$ convergence
and $\int P_A\,d\nu=d_A$. A string between actual vertices uses (3).
These two cases exhaust every component after joining strings.
For open diagrams put projectors also on all free ends, with the same
specified energy for corresponding free ends of a finite list.
Allow straight wires consisting of projectors alone. Approximate
each occurrence, reflecting the approximant on the reflected copy.
Every approximating trace Gram matrix is positive semidefinite by
the input, and the entrywise limit is the projected pairing just
defined. Multiplication and conjugation pass to the limits. This proves
positivity even for sums mixing contractions of different shapes.

**⟨1⟩5.** Let $F_v^-$ be shortened vertices and $l_e>0$ the sum of
the two exposed lengths on edge $e$. Then
$$
 |z_{\Gamma,\mathbf E}|
 \le \prod_v\|F_v^-\|_2\ \prod_e \sqrt{d_{E_e}}e^{-l_eE_e}.       \tag{4}
$$
In particular for $0<a_e<l_e+t_e$, omitting all tuples with at
least one $E_e>K_e$ costs at most
$$
 \prod_v\|F_v^-\|_2
 \sum_e e^{-a_eK_e}\, q_e(l_e+t_e-a_e)
              \prod_{j\ne e}q_j(l_j+t_j).                       \tag{5}
$$

**Proof.** Move each exposed cylinder onto its projector using ⟨1⟩4,
then use (3) and $\|P_A\|_2=\sqrt{d_A}$. The expansion of each
$e^{-(l_e+t_e)E}$ by indicators converges in $L^2$ at $t_e=0$ as
well as for positive $t_e$. Multilinearity and (3) give (2). Absolute
convergence follows from $\sqrt{d_A}\le d_A$ and finite heat sums.
For a bad coordinate use $e^{-a_e E_e}\le e^{-a_eK_e}$ and sum over
the union of the bad sets. Negative energies form a finite set per
edge, so convergence is locally uniform in $\mathbf t\ge0$.
There is no uniformity across unrelated graphs or vanishing exposed
collar budgets.

**⟨1⟩6.** The coefficients are also determined by successive long
cylinders, with no rationality or independence assumption on the levels.

**Proof.** For one edge, keep all other lengths fixed. Subtract the
exponentials at strictly smaller distinct energies already recovered
in increasing order. Multiply by $e^{tA}$ and take $t\to\infty$.
The remaining terms with energy greater than $A$ vanish by dominated
convergence from (4). There are finitely many earlier energies.
Apply the same procedure to the resulting function of the remaining
variables, one edge at a time. Equal energies on a single edge give a
whole projected space. Coincidences of sums across edges cannot cause
aliasing because their lengths are independent.

**⟨1⟩QED.** Steps ⟨1⟩1–4 construct the coloured table from scalar
values alone, ⟨1⟩5 recovers all original matchings with explicit
bounds and ⟨1⟩6 gives the equivalent degeneration procedure. For the
three-cut application evaluate each fixed gluing by P4-CLOSED before
these limits. Whether the resulting contractions are realizable by
one family of genuine tensors is a further question.
