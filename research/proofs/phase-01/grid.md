# P1-GRID · One qubit ring for many cuts and every fixed word

[Register](../../dag.md#p1-grid) · Proposed construction

**Inputs.** Start with **any** ordinary bosonic boundary theory passing
the hypotheses of [P1-BLOCK](compression.md), at every fixed finite
equatorial grid. Assume these single-cut and smooth sewing rules on
the ordinary pieces and surfaces below.

* Use the unitary closed space, simple vacuum and metric conventions
  of [P1-FRAME](frame.md), with gap $\Delta_*>0$ as in
  [P1-HOLES](holes.md). For each positive integer length $\ell$
  require cylinder propagation at circumference $2\pi\ell$ and a
  Hilbert boundary vector at some fixed positive time $t_{0,\ell}$,
  with the **same** physical boundary condition as on the little
  holes in P1-BLOCK. The time may depend on $\ell$. On a smooth
  disc with that physical boundary assume constant rescaling of
  lengths by $r$ multiplies the amplitude by $r^{c/6}$.
  This is the Gauss–Bonnet specialization of the usual boundary
  Weyl law without other counterterms. The weaker nonzero positive
  vacuum projection at each $\ell$ also suffices, with a different
  constant in (1) below.
* Ordinary cutting on a single interval with boundary endpoints,
  and on a product circle, holds on each smooth surface used here,
  with adjoints and convergent sums. The closed exterior functionals
  are finite Hilbert tensors at every fixed word and grid. Only
  the two genus-zero families in P1-BLOCK require norm control as
  the radius varies. For the thermal claim use also the flat trace
  conventions of [P1-THERM](thermal.md).
* Fix any countable set $S_*$ of desired angular cuts, expressed
  as fractions of a full turn. It may be empty. No predetermined
  state, replica limit or agreement of lattice and continuum
  amplitudes is given. Compare the ordinary clipped-interval
  construction of [P1-BR2](../../glossary.md#p1-br2), §§2–3.
  All truncation and diagonal limits below are separate arguments.

**Output.** There exist unit vectors $\psi_N$ on rings of **$N$ qubits**,
and a common increasing-in-stages grid of $q_N\to\infty$ possible
junctions. The same vector works for all three-cut choices from
that grid and every fixed permutation word $w$. For any ordered
positions $P=(p_1,p_2,p_3)$ on it write
$$
 D_w(P)=C_w\prod_{p<q}d_{pq}^{\,X_r-X_p-X_q},\qquad
 X_w=\sum_i x_{\ell_i},\quad
 R_w^{\rm ram}=\sum_i(\ell_i-1),\quad k_w=\max_i\ell_i ,
$$
as in [P1-SHAPE](collisions.md), where $r$ is the third point.
The distances use the actual grid angles. With a fixed $g_b>0$
depending on the physical boundary and $z_w$ the
[P4-frame](../../glossary.md#p4-frame) scalar of the oriented cover,
$$
 \left|\frac{W_N(w)}
 {g_b^{-R_w^{\rm ram}} N^{-X_w}D_w(P)}-z_w\right|
       \le N^{-\Delta_*/k_w+o(1)} .                             \tag{1}
$$
This is uniform in the distinct triples from the grid at each
fixed word, even if their fractions coalesce. It includes complex
amplitudes and zeros. Any prescribed positive fractions can be
approached by grid cuts with error $O(1/q_N+1/N)$ in position.
Moreover at **literal** integer cuts $\lfloor Np\rfloor$ the same
assertion holds eventually for every $p\in S_*$ and for almost
every fixed $p$ in Lebesgue measure, with the effective positions
specified in step 6. There is also a version with increasing
finite site dimensions and all literal cuts.

In (1) the metric factor and degree of a lift match exactly at the
same effective positions. The rectangular and skew results
[P1-THERM](thermal.md) (1)–(2) therefore hold for this class with
$O(N^{-\Delta_*/4+o(1)})$ bias at each fixed order. The construction
uses genus-independent microscopic degrees of freedom. It does
**not** prescribe a fixed finite-range Hamiltonian or prove that
every critical interaction is approximated this way.

### Proof

**⟨1⟩1.** There is a common $g_b>0$ such that the vacuum coefficient
of a boundary propagated to time $T\ge t_{0,\ell}$ on a circle of
circumference $2\pi\ell$ is $g_b e^{cT/(12\ell)}$.

**Proof.** By the propagation law the coefficient has this form
with a constant $g_\ell$ at each circumference. Sew the radial
cap of P1-FRAME to that circle. The result is a smooth disc with
amplitude $\kappa_\ell g_\ell e^{cT/(12\ell)}$, with
$\kappa_\ell=\ell^{c/6}\kappa_1$ by P1-FRAME steps 1 and 3.
It is the length rescaling by $\ell$ of the analogous disc
at radius one with time $T/\ell$. For sufficiently large $T$
both boundary vectors exist. The disc law cancels the scale of
$\kappa_\ell$ and gives $g_\ell=g_1=:g_b>0$ by P1-BLOCK.
Without this rescaling law, positive $g_\ell$ suffice when
$g_b^{-R_w^{\rm ram}}$ is replaced by $\prod_i g_{\ell_i}/g_1^{\ell_i}$.

**⟨1⟩2.** At any **fixed** grid and any fixed word, the untruncated
$\Phi_\epsilon$ of P1-BLOCK has
$$
 W_{\Phi_\epsilon}(w)=
    g_b^{-R_w^{\rm ram}}\epsilon^{X_w}D_w(P)
      \big(z_w+O_{q,w,P}(\epsilon^{\Delta_*/k_w})\big).          \tag{2}
$$

> **⟨2⟩1.** The contraction equals the ratio of an ordinary smooth
> physical-boundary amplitude on the lifted exterior to the $n$th
> power of the one-sheet one.
>
> **Proof.** Group consecutive open legs into the three arcs. Cut
> along all the original intervals in the glued surface. A single
> cut contracts paired Hilbert basis labels. Iterating gives the
> replica sum, absolutely convergent by Cauchy–Schwarz on the
> permuted ket and bra products. The squared norm is the same
> calculation at one sheet. At each of the $q-3$ unused grid
> points the two permutations coincide, giving $n$ ordinary holes.
> At a chosen point $2\ell$ successive semicircles give the circle
> of length $2\pi\ell$ in the logarithmic metric, one per cycle,
> by [P3-TRIPLE](../phase-03/triples.md) step 2. Thus the
> surface is smooth up to its physical boundaries. No boundary
> condition changing insertions are present.
>
> **⟨2⟩2.** At the $q$ points use the product metric from fixed
> disjoint chart radii $R_p$ down to $\epsilon$. The local factor
> for each cycle in P1-HOLES is
> $g_b^{1-\ell}(\epsilon/R_p)^{x_\ell}$.
>
> **Proof.** The full length to the outer circle is
> $\log(R_p/\epsilon)$. Include the initial time in the inner
> state and apply step 1 above. The normalized excitation has norm
> $O_{q,\ell}(\epsilon^{\Delta_*/\ell})$ by the gap. Divide by
> the one-sheet factors and use P1-HOLES step 5. The proof of
> P1-HOLES allows the initial length to depend on the circumference
> here because the **total** vacuum multiplier is as in step 1.
> Equivalently use the maximum of the finitely many initial times
> for the current word.
>
> **⟨2⟩QED.** The number of circles and all exterior norms are
> fixed at this step. P1-HOLES (1) supplies the indicated error.
> The regular factors cancel, and P1-SHAPE (2) cancels all remaining
> $R_p$ powers, giving (2).

**⟨1⟩3.** At $\epsilon=1/N$ and fixed $q$, replace the continuum
vector by its normalized product projection from P1-BLOCK step 7.
Equation (2) still holds with the same leading factor and error order.

**Proof.** For unit vectors the change in any $n$-copy permutation
expectation is bounded by $2n$ times their distance by telescoping
the two tensor powers. The distance here is smaller than every
power of $1/N$ at fixed $q$. After division by the factor in (2)
the loss is only a fixed constant times $N^{X_w}$. Projection is
chosen by the single-copy interval marginals, independent of all
words and of the choice of three grid points. The rank estimate
in P1-BLOCK step 5 gives an active block of
$h(N)\le C(1+\log^{3/2}N)$ qubits per interval. Its rank bound
uses only the one open Hamiltonian, so the upper constant can be
common to the grids.

**⟨1⟩4.** A single increasing sequence of grid sizes gives (1)
on all its distinct triples and every fixed word.

**Proof.** At stage $j\ge4$ take a uniform equatorial grid of
$q_j=j!$ points, independent of $N$. Choose a strictly increasing
threshold $N_j$ so large that for **every** $N\ge N_j$ steps 2–3
give (1) with $o(1)$ in the exponent replaced by $1/j$ for all
grid triples and all words of degree at most $j$. This is possible
by finiteness of the list and (2) at fixed stage. For these choices
one may bound $|z_w|$ using the exterior norm and positive divisors
in P1-HOLES, without any measured value of $W_N(w)$. Also require
$q_j(h(N)+4)\le N/j^3$. For $N_j\le N<N_{j+1}$ use just this
grid, radius and projected state. Before the first threshold any
unit vector suffices. This proves the claimed bound with a common
stage index $j(N)\to\infty$. No effective estimate on the growth
of $N_j$ is implicit.

**⟨1⟩5.** The state embeds in the indicated ring with exactly the
same contractions at grid cuts.

**Proof.** Divide the $N$ qubits cyclically at
$\lfloor Nl/q_j\rfloor$ for $0\le l<q_j$. In cell $l$ encode
the finite projected interval space by an isometry on $h(N)$
consecutive qubits with all other qubits in a fixed product state.
The size inequality of step 4 gives room. Permutations on whole
cells commute with the tensor powers of these isometries. Thus
each grid overlap is unchanged. For any limiting ordered positive
fractions, round the cut positions to the grid first. Dividing by
$N$ gives position errors at most $1/q_j+1/N$. When using limiting
positions in the smooth distance factors at separated cuts, add
the corresponding $O_w(1/q_j+1/N)$ relative geometric error by
differentiability on a compact separated set.

**⟨1⟩6.** The active blocks can be placed so that the literal cut
claim holds, using the same placement throughout each stage up to
integer rounding.

**Proof.** At stage $j$ choose $\xi_j\in[1/4,3/4]$ with distance
at least $1/(10j)$ from each of the first $j$ fractional parts
$\{q_j p\}$ in the given countable list (or all the list if
shorter). The excluded total length is at most $1/5$. Start the
active block at the cut $\lfloor N(l+\xi_j)/q_j\rfloor$.
A literal cut through its interior at any size in this stage
requires $|\{q_jp\}-\xi_j|\le 2/j^3$ by the room inequality.
These subsets of the unit interval have measures at most $4/j^3$,
a summable series. The measure of their union over stages $j\ge J$
tends to zero. No specified $p$ lies in infinitely many, either.
Thus for each such triple, eventually none of its cuts splits a
block. Move each cut through product sites to the cell boundary
preserving the set of whole blocks on both sides. These are the
**effective** positions, within $1/q_j+2/N$ of the requested ones,
and they are distinct eventually at fixed positive limiting fractions.
If arbitrary increasing finite site dimensions are allowed, put each
active block on a single site instead. Every literal cut then
preserves whole blocks, with the same error in position.

**⟨1⟩7.** The unramified ratios and thermal claims have the asserted
rates, including at a skew zero.

**Proof.** On a lift by degree $m$ all cycle counts are repeated
$m$ times and the capped metric pulls back. By P1-LIFT step 2
or directly P1-FRAME (1), the geometric factor before removing the
powers of $R_p$ is the $m$th power in lifted metrics. Thus $D_w(P)$
also has that property by P1-SHAPE. All prefactors in (1) cancel
in a lift quotient at identical grid cuts. Apply the algebraic
estimate P1-LIFT (1) with the errors of (1) here. The square base
is strictly positive, and $k_w=4$ on these lifts. P1-THERM steps
1–3 now identify the limiting ratios and the finite rectangular
operator. This uses the already proved (1) here, independently
of the microscopic convergence premises in P1-SEW.

**⟨1⟩QED.** The boundary coefficient and exact continuum
contraction are steps 1–2. Step 3 controls finite truncation,
steps 4–6 supply a single sequence and its cut quantifiers, and
step 7 gives the lift consequences. All microscopic objects in
the construction are finite spin vectors or isometries. Their
preparation starts from a supplied **one-copy** open tensor.

## Scope of the realization

The construction works uniformly over theories only in its
quantifiers, with constants and grids depending on the supplied data.
It permits interacting, non-Gaussian boundary theories. It is not
a derivation of the boundary axioms for an arbitrary abstract CFT.
Most sites in the qubit realization can be idle. A cut through an
encoding need not implement a whole interval permutation. No
equivalence of local observable nets, constant-depth preparation,
fixed interaction range, exponential grid density or efficient
classical algorithm follows from (1).
