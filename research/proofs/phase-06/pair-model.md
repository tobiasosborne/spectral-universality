# P6-GAPPED · Which categories admit a fixed gapped neutral height model?

**Inputs.** An arbitrary [unitary fusion category](paths.md) with its
finite simple objects, fusion spaces, unitary associator and standard
duals. Use [P6-PATH](paths.md), [P6-FIBER](fiber.md) and its sense of
an unscaled gap on the full legal height space. The site and interaction
in the following existence assertions may depend on the category but
must be fixed before varying the size. For an empty excited space use
the gap inequality $S_n-e_n\ge g(1-|\Psi\rangle\langle\Psi|)$.

**Output.** The following are equivalent.

1. $\mathcal C$ admits a [unitary fiber functor](../../glossary.md#p6-functor).
2. Some generating site containing the unit and some fixed finite-range
   Hermitian height interaction have, on an unbounded sequence of
   closed path rings, unique ground lines in the image (17) with a
   uniform positive unscaled gap.
3. There is such a site with a **word** interaction in
   $\operatorname{End}(Y^2)$ made of commuting projections, working on
   every ring of at least three sites with gap inequality $g=1$.
   The ground state is a product of identical pairs across successive
   sites in explicit one-spin coordinates.
4. The finite coherence test in ⟨1⟩6 has a solution.

This is a fixed-interaction realization or an algebraic obstruction
for the stated gapped problem. It is not a criterion for the conformal
limit of a gap closing with size.

**⟨1⟩1.** If $F$ is a unitary fiber functor, $\dim F(i)=d_i$ for
each simple, and $F$ preserves the positive spherical partial traces.

**Proof.** The strictly positive dimension vector of $F$ and $(d_i)$
are characters of the fusion ring, both normalized at $1$. For the
matrix $\sum_i(N_{ai}^b)_{ab}$ both are positive right eigenvectors.
All entries of this matrix are positive by rigidity, so uniqueness of
the positive eigenline proves equality. In Hilbert spaces a pair of
solutions of the conjugate equations has reciprocal singular values
in the two coevaluation vectors, by writing them as matrices and
multiplying the equations. Here the squared norms of both are $d_i$,
the number of singular values. Since $s^2+s^{-2}\ge2$ with equality
only at $s=1$, all are one. Closing a simple strand therefore takes
the ordinary partial trace. Resolve sums into simples for general
strands.

**⟨1⟩2.** Choose
$$
          Y=\bigoplus_i i^{\oplus d_i}.
$$
In $F(i)$ choose orthonormal vectors $e_{ij}$ for $1\le j\le d_i$,
using $1\in\mathbb C$ for the unit. On the $j$th copy define the
functional $\tau:F(Y)\to\mathbb C$ by $\sqrt{d_i}\langle e_{ij},-\rangle$.
Then there are unitary one-spin coordinates
$$
  P(Y)_{ab}\ \longrightarrow
     \operatorname{HS}(F(b),F(a)),\qquad
  f\longmapsto M_f=\frac{(1\otimes\tau)F(f)}{\sqrt{d_b}}.         \tag{28a}
$$

**Proof.** For $f,g$ coming from arrows $u:b\to a i$, $v:b\to a i'$
in copies $j,j'$, the partial trace over $a$ of $v u^*$ is zero if
$i\ne i'$, and otherwise $(d_b/d_i)(u^*v)1_i$ by simplicity and
the full trace. Apply ⟨1⟩1. Taking the two $\tau$ components and
dividing by $d_b$ gives
$\operatorname{Tr} M_f^*M_g=f^*g$ including the copy Kronecker delta.
The dimension of the source is
$\sum_i d_i N_{ai}^b=\sum_i d_i N_{\bar a b}^i=d_a d_b$,
so the map is onto. Tensorators and unitors of $F$ are understood
in all such identifications.

**⟨1⟩3.** There is a morphism $m:YY\to Y$ satisfying
$\tau F(m)=\tau\otimes\tau$, and $\Delta=m^*/\sqrt{\mathcal D}$
is an isometry. On two legal spins $P(\Delta)$ inserts the vector
$$
       \eta=\sum_{c,j}\sqrt{d_c/\mathcal D}\;
                          e_{cj}^*\otimes e_{cj}                 \tag{29}
$$
between the two outer indices. The first entry belongs to a dual
Hilbert space.

**Proof.** The linear map $\operatorname{Hom}(X,Y)\to F(X)^*$ given
by $r\mapsto\tau F(r)$ is bijective. On a simple it sends the copy
inclusions to a scaled basis, and finite direct sums suffice. Use
$X=YY$ to obtain $m$. In the legal two-edge summand through $c$ the
arrow $(1_a\otimes m)(f\otimes1_Y)g$ for $f:c\to aY$, $g:b\to cY$
has coordinate $\sqrt{d_c}\,M_f M_g$ by (28a) and the equation for
$m$. Ordinary matrix multiplication contracts the intermediate index.
Its adjoint divided by $\sqrt{\mathcal D}$ inserts (29). This vector
has squared norm $\sum_c d_c^2/\mathcal D=1$. Thus
$P(\Delta^*\Delta)=1_{P(Y)}$ and $\Delta^*\Delta=1_Y$ since the
unit row detects all arrows.

**⟨1⟩4.** The bond $h=1-\Delta\Delta^*$ has a unique closed ground,
with the asserted gap and product structure.

**Proof.** The unconstrained one-spin coordinates are
$(\bigoplus_a F(a))\otimes(\bigoplus_b F(b)^*)$. At a join the
right factor of one site and left of the next are restricted to
$\bigoplus_c F(c)^*\otimes F(c)$ by the matching rule. Thus the
legal closed ring is exactly the tensor product of these join spaces
after reordering the factors. By ⟨1⟩3 the translate of $h$ there
is $1-|\eta\rangle\langle\eta|$ on a single join, so the claims
follow. The same projector on the full join spin space also defines
an unconstrained spin realization. This particular extension penalizes
mismatched heights automatically.

**⟨1⟩5.** The ground lies in the neutral embedding (17).

**Proof.** Start with the unit inclusion $u:1\to Y$.
The component $1_a\otimes u$ has coordinate $1_{F(a)}/\sqrt{d_a}$.
Multiplying by the weight $d_a/\sqrt{\mathcal D}$ in (17) gives the
one-site closure of (29), with factors reordered. Replacing a site by
two with $\Delta$ is postcomposition on the neutral word and isometric
by ⟨1⟩3. In the path coordinates it leaves the old joins untouched and
inserts precisely (29) at the new join. Iterate to any length.

**⟨1⟩6.** A fiber functor exists exactly when the following finite
coherence test passes.

> **⟨2⟩1.** Require positive integral $d_i$. Put $V_i=\mathbb C^{d_i}$
> and $V_1=\mathbb C$. For each simple pair seek one unitary
> $$
>  U_{ij}:\bigoplus_k\operatorname{Hom}(k,i j)\otimes V_k
>                 \longrightarrow V_i\otimes V_j .
> $$
> Require the unit maps in the given unit bases. For every $i,j,l$
> and final simple $m$, require the two successive applications of
> these decompositions to agree after the **given** associator identifies
> the two multiplicity decompositions from $m$ into $(ij)l$ and $i(jl)$.
> Explicitly the first route applies $U_{k l}$ and then $U_{ij}$
> on the intermediate $V_k$, the second applies $U_{i k'}$ and then
> $U_{j l}$ on $V_{k'}$. The spectator multiplicity vectors travel
> with their named factors.
>
> **Proof.** Any fiber functor gives these unitaries by the images of
> simple isometries and the inverse tensorator, with dimensions fixed
> by ⟨1⟩1. Associativity and the unit diagrams give the equalities.
>
> **⟨2⟩2.** These equations suffice.
>
> **Proof.** On each $X$ use $\bigoplus_i\operatorname{Hom}(i,X)\otimes
> V_i$ with postcomposition on arrows. This is a faithful linear star
> functor by semisimplicity. Use the given unitaries on simple pairs,
> extended on multiplicity spaces by identity and ordinary reordering,
> as inverse tensorators. This is natural by construction. Check the
> tensor diagram on each simple triple and each final simple isometry.
> These are the equations of ⟨2⟩1 and span every component.
>
> **⟨2⟩QED.** The test is finite and polynomial in real and imaginary
> parts with the supplied constants. For algebraic input coefficients
> real closed field decision applies. No numerical near-solution is
> used as an existence certificate.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove $1\Rightarrow3$. Assertion 3 implies
2 since a word bond is endpoint-preserving. P6-FIBER gives
$2\Rightarrow1$ and ⟨1⟩6 proves the fourth equivalence.

## An integral obstruction

For the pointed category on $\mathbb Z/2$ with scalar associator
$\omega(a,b,c)=(-1)^{abc}$, all dimensions are one. The pentagon
holds by expansion of the exponents modulo two, and the associator
is normalized and unitary. Choose the nontrivial simple self-dual
with the two conjugate cups of opposite sign to compensate
$\omega(1,1,1)=-1$ (here $1$ in the exponent is the nonzero group
element). Thus the category is unitary rigid. A solution of ⟨1⟩6
would be a normalized scalar two-cochain. Its coboundary on the triple
of nonzero elements is one, since the identical pair phases cancel
and both unit phases are one. The required value is minus one.
Hence integrality and the fusion table alone miss the obstruction.

## Boundary of the realization

The construction makes no assertion of a simple joint vacuum on all
central punctures. It is a gapped model of closed paths, with no attempt
to produce the positive-time conformal transfer of PR0. For the trivial
category the construction has one state. If excitations are desired,
use two copies of the unit and the projector onto the unwanted on-site
label, viewed as a two-site term with identity on the second site.
