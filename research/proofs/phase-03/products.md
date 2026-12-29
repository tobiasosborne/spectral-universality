# P3-PRODUCT · Can disconnected scalars hide a relation between ratios?

**Inputs.** Use the compact-boson probe formula (1) of
[P3-BOSON](boson.md) including its sphere normalization and multiplicativity.
Use the finite-rank period and polarization conventions there.
The theta divisor theorem is [P3-RR](../../glossary.md#p3-rr),
same notes §12, Theorem 12.18. Use [P3-Torelli](../../glossary.md#p3-torelli)
on each positive-genus factor. All curves are smooth compact and oriented.
No geometric cover or microscopic convergence is needed.

**Output.** For any finite family of distinct **multisets** of isomorphism
classes of connected positive-genus curves with sum of genera at most $H$,
their products of scalar values are linearly independent as functions on
any nonempty open parameter set at each fixed $r\ge\max(1,2H)$. Spheres
have value one. Allowing all sufficiently high ranks, a proposed polynomial
identity in closed values valid on all probes must be the formal identity
after identifying equal oriented classes, multiplying on disjoint unions
and setting the sphere to one. The same test applies to Laurent identities
after clearing nonidentically-zero monomial denominators. In particular
for a connected unramified projection of degree $m>1$ between
positive-genus curves, its normalized ratio specifies **both unmarked
classes** as a function of the probes.

**⟨1⟩1.** A positive definite real form $H_0$ and an alternating form $E$
on a finite-rank lattice determine its finest simultaneous orthogonal
direct sum decomposition, uniquely up to order.

**Proof.** Call a nonzero lattice vector indivisible here if it cannot be
written as the sum of two nonzero $H_0$-orthogonal lattice vectors.
Every vector is a sum of such vectors by descent in $H_0$-length, since
a bounded ball contains finitely many lattice vectors. Join two indivisible
vectors whenever either of their pairings is nonzero. The spans over
$\mathbb Z$ of graph components are mutually orthogonal for both forms
and generate the whole lattice. Their sum is direct by positive
definiteness, with at most the rank many summands. In any simultaneous
orthogonal decomposition every indivisible vector lies in one summand,
and adjacent ones lie in the same summand. Hence the graph decomposition
refines every other one.

**⟨1⟩2.** The two forms of P3-BOSON on a connected positive-genus
curve admit no nontrivial simultaneous orthogonal direct sum.

**Proof.** Such a splitting would be complex on real spans, since the
two forms specify multiplication by $i$ and orthogonal blocks are
preserved by this operation. The alternating restrictions would each
be unimodular by their integral determinants and unimodularity on the
sum. Choose symplectic bases on each block. The principally polarized
Jacobian would have a block diagonal normalized period matrix. The
theta series in such a basis factors as the product of those of the
blocks. Each positive-dimensional block has a nonempty proper zero
divisor. The series is nonzero by its constant Fourier coefficient,
and it vanishes at $(e_1+\Omega e_1)/2$ by pairing the terms at
$k$ and $-k-e_1$ in the series
$\sum_k \exp(\pi i k^t\Omega k+2\pi i k^t z)$.
The product divisor is therefore reducible. But Riemann's theorem
identifies the theta divisor up to translation with the image of the
$(h-1)$-fold product of the connected genus-$h$ curve under Abel addition.
This image is irreducible since its domain is irreducible. This gives
the contradiction, including the point divisor when $h=1$.

**⟨1⟩3.** A full-basis coefficient of the product determines exactly
the multiset of positive-genus curves.

**Proof.** Multiply (2) of P3-BOSON. Its lattice becomes the direct sum,
with the two forms added orthogonally and determinant exponent half
the total genus. The full-basis argument of P3-BOSON ⟨1⟩3 recovers
the two forms up to integral isometry. By ⟨1⟩1–2 it recovers the
individual polarized factors with multiplicity. Torelli identifies
the oriented curves. Thus the Fourier and exponential isolation in
P3-BOSON ⟨1⟩2,4 isolates a nonzero coefficient for each multiset
separately. The empty multiset gives one.

**⟨1⟩4.** For a ratio of products on these probes, equality up to a
parameter-independent scalar requires equality of the formal signed
multiplicity vectors on the positive-genus classes and scalar one.

**Proof.** At $B=0$ all series are nonzero. Clear the denominators on
the nonzero domain and use ⟨1⟩3 at a rank sufficient for the two
cross-products. Conversely equal signed vectors give identical values
where defined. For a connected degree-$m$ ratio the vector is
$[Y]-m[X]$. If $Y$ and $X$ are isomorphic it is the single negative
coefficient $1-m$, otherwise its two signs distinguish the classes.
In either case $m>1$ determines both from the vector.

**⟨1⟩QED.** The decomposition in ⟨1⟩1–2 and the coefficient test in
⟨1⟩3–4 give the assertions, grouping identical monomials in any
polynomial after the stated reductions.

## Scope

The rank bound applies to each fixed finite collection after clearing
denominators. It is not a degree-independent algebraic independence
claim at a single rank. The ratios do not specify which projection
between the two surfaces was used. A single physical theory may obey
additional relations.
