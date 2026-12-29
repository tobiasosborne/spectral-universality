# P6-COLLAR · When do closed collared numbers and local marks have a joint realization?

**Inputs.** Start with the one-circle type of a smooth oriented neutral
table in the sphere and Weyl convention of
[P4-CIRCLE](../phase-04/circle.md). Supply the following **extra** data.
Use the insertion alphabet and support labels of [P6-NET](net.md).
For every $x$ attach formal one-input one-output vertices $T_x(s,t)$
with $s,t>0$, output collar first. It suffices to supply a common sequence
$s_j,t_j\downarrow0$, together with all positive extensions of these
collars, including reflected choices. Supply a single complex value for
every closed matching, **including mixed neutral and marked** vertices,
all adjoints, disjoint lists and repeated copies of the same label. The
whole table must satisfy [P4-collared](../../glossary.md#p4-collared).
A tag does not itself impose a spacelike exchange identity.

**Conditional imports.** Assume the stated implications of
[P4-SEW](../phase-04/sewing.md) on this enlarged table and P4-CIRCLE
on the neutral restriction, including common unitary equivalence.
They are proposed arguments. The proof below needs only their stated
consequences. In particular the distinguished circle has ordered
contractions, a heat generator $H$ and signed rotations $e^{i\theta S}$.
Check on the neutral trace that $D=H+\kappa$ with $\kappa=c/12$ has
$E_p\ge |s_p|$ on all joint grades $p=(E_p,s_p)$ and a **simple**
zero with the normalized cap as vacuum $\Omega$. This uses the
$e^{+i\theta S}$ orientation. Use P6-NET and [P6-CONE](cone.md)
for the independent local criterion. There is no import of a microscopic
limit, of MW, or of sector reconstruction.

## Closed tests

The notation of matrices, projections and norms below denotes **closed
scalar evaluations** as justified in ⟨1⟩1. Put
$Y_x(s,t)=e^{-(s+t)\kappa}T_x(s,t)$, so removing the vacuum factor
converts the heating operator to $D$. Write $\|\cdot\|_2$ for the
Hilbert–Schmidt norm. Require the following.

1. With $K_u=e^{-uD}$ impose
   $$
   Y_x(s+a,t+b)= K_a Y_x(s,t) K_b,\qquad
   Y_1(s,t)=K_{s+t},\qquad Y_{x^*}(t,s)=Y_x(s,t)^* .
   \tag{12}
   $$
   Use all $a,b\ge0$ for the supplied comparisons, omitting a zero
   cylinder. For rational turns require
   $Y_{\rho_\theta x}=e^{i\theta S}Y_x e^{-i\theta S}$. Each equality
   means vanishing squared norm of the difference.
2. On the cofinal sequence require, for every $j$ and $l\ge1$,
   $$
      \operatorname{Tr}\big[(Y^*Y)^{l+1}\big]
         \le \operatorname{Tr}\big[(Y^*Y)^l\big],
       \qquad Y=Y_x(s_j,t_j).                                  \tag{13}
   $$
3. On finite grade pairs form the formal blocks
   $$
    X^x_{pq}=e^{sE_p+tE_q} P_pY_x(s,t)P_q .
   $$
   Use closed cycles
   $$
   M_p(a,b)=\operatorname{Tr}[(X^a_{p0})^*X^b_{p0}],\qquad
   N^x_{pq}(a,b)=\operatorname{Tr}[(X^a_{p0})^*X^x_{pq}X^b_{q0}].
   \tag{14}
   $$
   Require the local rank test 1 of P6-NET on $M$.
4. Require the two Gaussian inequalities of P6-NET test 4 on (14),
   for all external labels and grades. Equivalently use the analytic
   exchange criterion of ⟨1⟩5 below.

**Output.** Under the conditional imports, these tests are necessary
and sufficient for a joint representation of every supplied sewing
and a generated local vacuum net in the sense of P6-NET on its very
same circle, with
$$
      T_x(s,t)=e^{-sH}X_x e^{-tH},\qquad \|X_x\|\le1.              \tag{15}
$$
This includes the time-zero limits in the strong-star topology, positive
times, real translations and fixed mixed products. All joint realizations
are simultaneously equivalent with the stated markings. The test for
unbounded point fields is different. No identification of every surface
vertex with a local observable is made.

**⟨1⟩1.** Each test depends only on the given numbers.

**Proof.** The conditional sewing construction on the enlarged family
restricts to a representation of the neutral subfamily. Its neutral
identification with P4-CIRCLE transports the cap and rotations to the
same graded circle. Every trace in (12)–(13) is a closed matching or
linear combination, using adjoints to compute the squared norms.
A rotation can be placed on a positive subcollar by a twist with the
remaining heat supplied by the other subcollar. Equivalently use the
joint grade blocks. Energy filters there are obtained as limits of
positive-length cylinder combinations as in P4-SEW ⟨1⟩7. On a given
finite energy space multiply the projected twist cylinder of length $u$
by $e^{u(E_p-\kappa)}$ and Fourier project to $s_p$. Even a finite
cyclic Fourier sum suffices at that energy, taking order greater than
the maximum spin difference. Thus (14) needs only closed filtered
diagrams, and (12) can also be tested block by block. A finite grade
projection is inserted before multiplying by any growing exponential.
All these operations are invariant under the simultaneous unitary changes.

**⟨1⟩2.** Conditions (12)–(13) remove the collars by a unique family
of contractions.

> **⟨2⟩1.** Condition (13) is equivalent to $\|Y\|\le1$ at each tested
> pair of lengths.
>
> **Proof.** The positive compact $Y^*Y$ has summable eigenvalues.
> If they are at most one, the moments decrease. A single eigenvalue
> above one makes the moments unbounded, contrary to (13).
>
> **⟨2⟩2.** For each finite grade pair the block in (14) is independent
> of $s,t$.
>
> **Proof.** Extend two choices to a common longer pair in (12), then
> cancel the two nonzero scalar exponentials on the projected legs.
>
> **⟨2⟩3.** The blocks define a contraction $X_x$ on the whole space.
>
> **Proof.** On finite grade sums the matrix elements of the contractions
> $Y_x(s_j,t_j)$ converge to those of the blocks by ⟨2⟩2. The limiting
> form is bounded by the product of the two vector norms and extends by
> density. Testing on grade pairs gives
> $Y_x(s,t)=K_s X_x K_t$ for every supplied choice. This also proves
> uniqueness. It implies strong-star convergence along **any** supplied
> lengths tending to zero by the corresponding strong convergence of $K$.
>
> **⟨2⟩QED.** Restore the scalar in (15). The remaining equalities of
> (12) give the identity, adjoints and label rotations on every block.

**⟨1⟩3.** Conditions 3–4 give the required local realization.

**Proof.** Since $P_0=|\Omega\rangle\langle\Omega|$, (14) is precisely
P6-NET (2). Its positivity, contraction and covariance conditions now
follow from ⟨1⟩2. Its local rank and causal tests hold by hypothesis.
Apply P6-NET. The grade-wise Gram identifications map its constructed
operators onto those of ⟨1⟩2, by the rank equality in every grade.
Transport the local algebras by that identification, leaving all the
given sewing maps on their existing spaces. Products of any fixed
number of the removing-collar operators converge strongly with
adjoints by telescoping and the common norm bound. This also works
with fixed bounded maps between them.

**⟨1⟩4.** The conditions are necessary and the joint equivalence is
simultaneous.

**Proof.** In a joint representation (15) implies (12)–(13). Equations
(14) and the necessity in P6-NET give conditions 3–4. A single sewing
equivalence per type from the conditional P4-SEW assertion intertwines
the marked vertices, grade projections and normalized cap. By ⟨1⟩2 it
intertwines every removed operator. The definition of the generated
algebras then gives the same net identification. This does not assert
that a chosen sewing isomorphism is the unique one on auxiliary types.

**⟨1⟩5.** The causal test has an equivalent formulation using only
positive real lengths in the two orders and analytic continuation.

**Proof.** For fixed spectators use $A_l,B'_l,p,q,r$ of P6-NET test 4.
Ask for one holomorphic function on $|z|<r$ with real restrictions
$$
 \sum_l A_l e^{(E_p-E_l)z}\quad(0<z<r),\qquad
 \sum_l B'_l e^{(E_l-E_q)z}\quad(-r<z<0).
 \tag{16}
$$
The series converge absolutely, analytically in the respective open
half-planes and continuously on their common imaginary axis, by
P6-NET ⟨1⟩2 with external energies fixed. The negative argument on
the second side is a **positive** intervening length $-z$ in reversed
order. A common holomorphic extension forces equality of the two
boundary values at $it$, $|t|<r$, by the identity theorem. Conversely
equality there glues the holomorphic functions across that segment by
Morera's theorem, subdividing triangles at the axis and using continuity.
The boundary difference is exactly the Fourier transform of (4) of
P6-NET. Apply P6-CONE. Thus a proposed monodromy map can supply a
single exchange germ on this disk, with all spectators, in place of
the Gaussian sums. A continuation on another sheet does not suffice.

**⟨1⟩QED.** Steps ⟨1⟩1–4 establish the scalar equivalence and construction.
Step ⟨1⟩5 gives the analytic version.

## Two precise obstructions beyond reflection positivity

* In any infinite spectrum with finite heats take the formal marked
  operator $D$ and its collared maps $D e^{-(s+t)D}$ in the
  vacuum-subtracted convention. They have finite trace norms, admit
  shortening and honest trace Gram matrices. At sufficiently small
  lengths the norm exceeds one, and no fixed finite rescaling gives a
  bounded insertion after removal. Contractivity is substantive.
* In **any** neutral sewing representation with a simple vacuum and
  an excited grade, add formal marked vertices made from the contractions
  $|v\rangle\langle\Omega|$ for each member $v$ of a homogeneous
  orthonormal basis, their adjoints, and all rational rotations. Duplicate
  the list inside every rational arc. All mixed trace pairings are actual
  Gram matrices, and (12)–(14) including local rank pass. Yet the vacuum
  sees a commutator of magnitude one between the adjoint of an excited
  transition and a copy of that transition at disjoint supports. The
  support tags in this free marked diagram system obey no geometric
  exchange relation. Test 4 fails. No change was made to the neutral
  surface data.

In particular the conditional neutral conclusion of
[P1-RP](../phase-01/positivity.md) concerns simultaneous limits of
closed matchings with its common calibration and smooth compatibility
tests. It supplies neither the mixed marked contractions here nor (12),
(13), local preparation, or (16). Even mixed positivity would leave
the two obstructions above. This comparison does not use P1-RP to
prove any part of the equivalence.
