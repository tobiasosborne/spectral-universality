# P6-CUT · Does a pair limit retain the fusion associator?

**Inputs.** An arbitrary fixed $\mathcal C$ and a sequence of neutral
vectors (17) of [P6-PATH](paths.md), with rings divided in order into
three nonempty words $A,B,C$. The words and the site objects may vary.
Embed each path space for the first two arcs into a fixed separable
Hilbert matrix, entry by entry in its two heights. Embed the third
arc isometrically with its heights also retained. Suppose the vectors
so embedded converge in norm to a product of three bipartite pure
states on $AB,BC,CA$ up to single-arc support unitaries. Local pure
factors may be absorbed into the ends of the pairs. The factorization
at this point need not respect the height labels. No product assumption
at finite sizes.

Here is a sufficient alternative input without embeddings. Refine $C$
into three nonempty contiguous blocks as in [P6-GAP](gap.md), with the
uniform five-block entropy bound and (9) on its six designated pairs.
Only the state part of P6-GAP, including [P6-FIVE](five.md), is used
for this alternative. The conclusion may then require a subsequence.

**Output.** Regard $Q$ of P6-PATH as a unitary tensor functor on
$\mathcal C^{\rm rev}$, which reverses tensor order. There exist Hilbert
columns $U,N$ and Hilbert rows $M,V$, indexed by heights with all entries
nonzero and separable, and a unit vector
$\eta\in M N=\bigoplus_b M_b\otimes N_b$. Put
$$
      K=U M,\qquad L=N V,\qquad Z=U V .
$$
Each $P=K,L,Z$ has natural unitaries
$$
    W^P_x:P Q(x)\longrightarrow Q(x) P
$$
satisfying the unit and the second composition identity (21) of P6-PATH.
Moreover the insertion $j:Z\to K L$ given by $u\otimes v\mapsto
u\otimes\eta\otimes v$ satisfies
$$
  (W^K_x\,1_L)(1_K W^L_x)(j\,1_{Q(x)})
       =(1_{Q(x)}j)W^Z_x .                                      \tag{25}
$$
This is an actual unitary transport law on the limiting supports,
including the multiplicity spaces. It does not merely count their
dimensions.

**⟨1⟩1.** The alternative input implies the convergence input on a
subsequence with separate fixed height spaces.

**Proof.** In P6-GAP ⟨1⟩3 all five single-block densities are diagonal
by endpoint blocks by P6-PATH (19). Within each such block order
eigenvectors by decreasing weight and embed into its own $\ell^2$.
Keeping the first $D$ per block keeps at least as much mass as the
globally first $D$. There are finitely many height pairs, so the same
compactness proof works. Norm convergence passes the six product tests,
and P6-FIVE gives the pair form. Group the last three blocks by matching
their heights, using the Hilbert matrix product in (20). The resulting
third arc retains its outer heights.

**⟨1⟩2.** On the limiting supports, the left and right height
projections of each arc act on its left and right pair factors
separately.

> **⟨2⟩1.** A height projection on one arc acts on the vector exactly
> like its matching neighbour projection. Each height $a$ occurs with
> probability $d_a^2/\mathcal D>0$.
>
> **Proof.** This is true on all finite legal vectors by endpoint
> matching and P6-PATH. The projections are fixed and bounded under
> the chosen embeddings, so it remains true in the limit.
>
> **⟨2⟩2.** The left projection on $A$ commutes with the $AB$ density,
> and preserves the $A$ support.
>
> **Proof.** In the partial trace over $C$, move the matching projection
> on $C$ from ket to bra by cyclicity and apply ⟨2⟩1 twice. Trace out
> $B$ as well to obtain commutation with the $A$ density.
>
> **⟨2⟩3.** A bounded operator $T$ on $U\otimes M$ for which
> $T\otimes1_N$ preserves $U\otimes\mathbb C\eta$ must have form
> $T_0\otimes1_M$ when $\eta\in M\otimes N$ has full Schmidt supports.
>
> **Proof.** Define $T_0$ by the action on that subspace. Slice
> $(T\otimes1)(u\otimes\eta)=T_0u\otimes\eta$ against each Schmidt
> vector of $N$. The corresponding positive Schmidt coefficients cancel
> and their partners span densely in $M$.
>
> **⟨2⟩QED.** Before indexing by heights, write the supports of $A,B$
> as $U\otimes M,N\otimes V$, taking full pair supports, with $\eta$
> the $AB$ pair. The joint support of $AB$ is
> $U\otimes\mathbb C\eta\otimes V$. By ⟨2⟩2 its left projection on $A$
> preserves this subspace. Apply ⟨2⟩3. Cycling or reversing the argument
> gives every other endpoint assertion.

**⟨1⟩3.** The supports on $A,B,AB$, as Hilbert matrices, are
$K,L,jZ$ in the statement.

**Proof.** Decompose the separate factors in ⟨1⟩2 by their endpoint
projections. Their orthogonal ranges give $U_a,M_b,N_b,V_c$. Each
is nonzero by ⟨1⟩2, nested ⟨2⟩1. The equality at the $AB$ join puts
$\eta$ in $\bigoplus_b M_b\otimes N_b$. The product supports are now
$K_{ab}=U_a\otimes M_b$, $L_{bc}=N_b\otimes V_c$, and the outer
$(a,c)$ part of $AB$ is $U_a\otimes\mathbb C\eta\otimes V_c$.
This also gives the isometric $j$ in (25).

**⟨1⟩4.** After a further common subsequence the unitaries (20) for
$A$ and $B$ converge strongly on the input supports, and their adjoints
on the output supports, to natural unitaries $W^K_x,W^L_x$.

> **⟨2⟩1.** In each fixed ambient matrix put
> $T_{F,n;ab}=\mathcal D\,\rho^F_{n;ab}/(d_a d_b)$ for $F=A,B,AB$,
> extended by zero off the embedded path spaces. These positive compact
> operators converge in trace norm to scaled limiting marginals $T_F$.
>
> **Proof.** Norm convergence of the vectors implies trace-norm
> convergence of the reductions. Fixed endpoint compression and
> multiplication by the finitely many constants preserve it.
>
> **⟨2⟩2.** For $F=A,B$, extend $S^F_x$ by zero from the finite
> embedded spaces and call the resulting contractions $S_{x,n}$,
> suppressing $F$. They exactly intertwine
> $T_{F,n}\,1_{Q(x)}$ with $1_{Q(x)}T_{F,n}$ and are unitary between
> corresponding strictly positive spectral subspaces.
>
> **Proof.** This is (19), (23) of P6-PATH and unitary recoupling on the
> original path spaces. A positive eigenvector cannot lie outside their
> embedded supports. The same relation holds for adjoints in reverse.
>
> **⟨2⟩3.** Positive spectral bands give simultaneous strong limits
> on both supports.
>
> **Proof.** Choose positive thresholds decreasing to zero avoiding all
> positive spectra of the two limiting matrices. For any fixed simple
> $x$ the input and output operators of ⟨2⟩2 are finite sums of copies
> of the corresponding blocks, hence converge in norm. Their spectral
> projections above each threshold converge in norm by the gap there.
> They eventually have fixed finite rank. Restrict $S_{x,n}$ to such
> a band by these projections. The restrictions are precompact in norm:
> compress them further to the two limiting projections at a norm cost
> tending to zero, then use finite dimensionality. Extract for the
> countably many bands, both arcs and finitely many simples by one diagonal
> subsequence. The norm limits are unitary between the limiting bands by
> taking the two adjoint products. They agree under restriction. Their
> union is dense in the positive supports, so the contractions converge
> strongly there with the analogous statement for adjoints.
>
> **⟨2⟩QED.** Extend from simples by finite direct sum decompositions
> on a skeleton and transport by unitary equivalence. Indeed all components
> of $Q(f)$ for any morphism are fixed finite matrices, and naturality
> commutes with the inclusions and projections of simple summands.
> The finite-size unit and tensor identities pass to the supports by
> ⟨2⟩3. For a product of contractions one first takes the limit on the
> input vector and then uses convergence on its **limiting** intermediate
> vector, which belongs to the next support. In (21) adjoining any
> fixed $Q(x)$ only repeats finitely many components. This proves
> naturality and coherence for the actual associators.

**⟨1⟩5.** The composed limit on $K L$ restricts to the support of $AB$
and gives (25).

**Proof.** On $K L Q(x)$ the composition for the two consecutive arcs
converges strongly to $(W^K_x1_L)(1_K W^L_x)$, and the adjoints converge
on $Q(x)K L$. To see this even with infinite spectator spaces, first
test finite sums of elementary tensors in the limiting supports and
use the uniform bounds for the rest. In this calculation extend the
spectator identities by the finite embedded path projections. They
converge strongly on the respective limiting supports, since they
dominate each of the positive spectral bands of ⟨1⟩4 before the limit.
The composition is the recoupling for $AB$ by (21) of P6-PATH. It
therefore intertwines the scaled $AB$ marginal by (23). Pass to the
limit using ⟨1⟩4, nested ⟨2⟩1, in operator norm for the marginals
and strong convergence on the supports for the maps. The $AB$ marginal
is supported in $K L$, since support on each single factor is necessary
and mismatched heights vanish. The same argument for adjoints gives a
unitary onto the output support. By ⟨1⟩3 these supports are $jZ\,Q(x)$
and $Q(x)\,jZ$. Transport by $j$ to obtain $W^Z_x$. Naturality and
the two composition laws on $K L$ restrict to this invariant family
of subspaces.

**⟨1⟩QED.** Steps ⟨1⟩2–5 give all spaces, the unitary identities and
(25). Step ⟨1⟩1 gives the state-hypothesis alternative. No estimate
on a smallest positive eigenvalue uniform in system size was required.
There is no assertion of convergence on a discarded zero eigenspace.
