# P6-FIBER · Does a gapped neutral height vacuum force a fiber functor?

**Inputs.** An arbitrary unitary fusion category $\mathcal C$. Assume
the **matrix identities in the output** of [P6-CUT](cut.md), with
$Q$ of [P6-PATH](paths.md). Concretely, one source is the neutral
five-block hypothesis of P6-CUT. A second source is one unbounded
sequence of cyclic regular path rings at a fixed generating site with
vacancy, with a fixed bounded finite-range endpoint-preserving
interaction, each having on the full legal space a unique ground line
in the image of (17) and a positive **unscaled** gap uniform in that
sequence. Use [P6-SPIN](spin.md) and [P6-GAP](gap.md) for this second
source. No assumption of a uniform finite bond dimension or of a limit
representation on an infinite chain.

For comparison, [Evans and Jones, Definition 5.8 and Corollary 5.15](https://arxiv.org/pdf/2507.05185#page=35)
study a categorical notion of gaplessness for symmetric states of
quasi-local algebras. We do not infer a spectral gap from their
definition, or use their claimed implications. The argument here starts
with finite-ring states and derives the functor from the cut.

**Output.** There is a unitary fiber functor
$\mathcal C\to\operatorname{Hilb}_{\rm fd}$, meaning a faithful linear
star functor with unitary tensor and unit isomorphisms satisfying the
monoidal coherence laws. Thus absence of a fiber functor precludes the
state hypothesis and the uniformly gapped neutral ground hypothesis.
If the closed heights have a unique neutral ground for every sufficiently
large allowed size, the unscaled gaps must then tend to zero.
This conclusion is independent of whether the resulting dynamics is
conformal. The ground and the gap are required on the whole closed
height ring, not only on the unit-puncture subspace.

## Proof

Use $x\star y=y x$ for the tensor product of $\mathcal C^{\rm rev}$.
Thus $Q(x\star y)=Q(x)Q(y)$ with the fixed tensorators of P6-PATH.
For a row or column the same letter without an index also denotes
the Hilbert direct sum of its entries. In particular put
$$
      D_x=V Q(x),\qquad C_x=Q(x) U.
$$
After taking all outer sums, $W^Z_x$ of P6-CUT is a unitary
$$
          T_x:U\otimes D_x\longrightarrow C_x\otimes V .
$$
It preserves the initial and final height indices. Handle the zero
object by the zero space throughout.

**⟨1⟩1.** There is a normal unital star representation
$\pi_x:B(V)\to B(D_x)$ for each nonzero $x$ such that
$$
       T_x^*(1_{C_x}\otimes B)T_x=1_U\otimes\pi_x(B)
               \quad(B\in B(V)).                                 \tag{26}
$$

> **⟨2⟩1.** Insert the fixed $\eta$ of (25) and apply $W^L_x$
> first. This is an isometry of the form $1_U\otimes A_x$ with
> $$
>  A_x:D_x\longrightarrow
>   \left(\bigoplus_{b,f} M_b\otimes Q(x)_{bf}\otimes N_f\right)\otimes V .
> $$
>
> **Proof.** Write $\eta=\sum_b\eta_b\in\bigoplus_b M_b\otimes N_b$.
> On the summand $N_b\otimes D_x$ the map $W^L_x$ has output
> $\bigoplus_f Q(x)_{bf}\otimes N_f\otimes V$. It is independent of
> the initial $U$ vector. Keep the paired $M_b$. This is an isometry
> because $\eta$ is unit and $W^L_x$ is unitary.
>
> **⟨2⟩2.** The next operation is a unitary on the factors preceding
> $V$, tensored with $1_V$.
>
> **Proof.** For each $f$, $W^K_x$ acts from
> $U\otimes\bigoplus_b(M_b\otimes Q(x)_{bf})$ to $C_x\otimes M_f$.
> Keep $N_f$ and take the direct sum over $f$. By (25) the composite
> equals $T_x$ followed by inserting $\eta$ between $C_x$ and $V$.
> These descriptions respect the whole direct sums, even for an
> observable on $V$ mixing final heights.
>
> **⟨2⟩QED.** Compute the pullback of $B$ two ways through ⟨2⟩1–2.
> This gives (26) with $\pi_x(B)=A_x^*(1\otimes B)A_x$. It is normal
> and unital. Since $T_x$ is onto, its left side is multiplicative
> and star-preserving as a function of $B$. As $U\ne0$, so is $\pi_x$.

**⟨1⟩2.** There are Hilbert spaces $F_x$ and unitaries
$$
  R_x:D_x\to F_x\otimes V,\qquad
  L_x:U\otimes F_x\to C_x,\qquad
  T_x=(L_x\otimes1_V)(1_U\otimes R_x).                            \tag{27}
$$
$R_x$ preserves the final height and $L_x$ the initial height.

**Proof.** Choose matrix units $e_{ij}$ on $V$. Put
$F_x=\pi_x(e_{11})D_x$ and map $w$ to
$\sum_i\pi_x(e_{1i})w\otimes e_i$ with $e_i$ the basis vectors.
This is isometric since $\sum_i\pi_x(e_{ii})=1$ strongly by normality,
and onto by applying $\pi_x(e_{i1})$ to vectors of $F_x$. It conjugates
$\pi_x(B)$ to $1\otimes B$, first for matrix units and then by normality.
By (26), $T_x(1\otimes R_x^*)$ intertwines the full last-factor
algebras, so has form $L_x\otimes1$ by taking matrix entries against
the $e_{ij}$. It is unitary. For the projection onto $V_d$ the left
side of (26) is exactly the projection onto the input final height
$d$ by the endpoint rule for $T_x$. Thus $R_x$ acts entrywise as a
row map. The initial height rule for $L_x$ follows from (27).
At the tensor unit take $F_1=\mathbb C$ with the canonical maps.

**⟨1⟩3.** Factorizations as in (27) are unique up to a single unitary
on the intermediate space. They define a faithful linear star functor
$F$ on $\mathcal C^{\rm rev}$.

> **⟨2⟩1.** Whenever
> $1_U\otimes A=B\otimes1_V$ from $U\otimes F\otimes V$ into
> $U\otimes F'\otimes V$, there is a unique $C:F\to F'$ with
> $A=C\otimes1_V,\ B=1_U\otimes C$.
>
> **Proof.** Slice against the same fixed unit vector on $U$ on both
> sides. This gives the first identity. Cancel the nonzero factor
> $V$ for the second. The slice is unitary if the two operators are.
>
> **⟨2⟩2.** For $h:x\to y$ the defining equation of $F(h)$ is
> $$
> R_y(V Q(h))R_x^*=F(h)\otimes1_V,\qquad
> L_y^*(Q(h) U)L_x=1_U\otimes F(h).                              \tag{28}
> $$
>
> **Proof.** Naturality of $T_x$ identifies
> $T_y(1_U\otimes V Q(h))$ with $(Q(h) U\otimes1_V)T_x$.
> Substitute (27), cancel the two outer unitaries and use ⟨2⟩1.
> The same calculation with two factorizations of a single $T_x$
> and the identity arrow gives uniqueness up to a unitary.
>
> **⟨2⟩QED.** Products, adjoints, identities and linear combinations
> follow from (28). Since all $U_a$ are nonzero, vanishing of
> $Q(h) U$ implies vanishing of every block of $Q(h)$. In the row
> indexed by the tensor unit these blocks are postcomposition by $h$
> on all simple multiplicity spaces. Thus $h=0$.

**⟨1⟩4.** There is a coherent unitary tensorator
$J_{x,y}:F_x\otimes F_y\to F_{x\star y}$.

> **⟨2⟩1.** Factor $T_{x\star y}$ with intermediate space
> $F_x\otimes F_y$.
>
> **Proof.** In Hilbert matrix notation use
> $$
>  R_{x,y}=(1_{F_x}\otimes R_y)(R_x\,1_{Q(y)}),\qquad
>  L_{x,y}=(1_{Q(x)} L_y)(L_x\otimes1_{F_y}).
> $$
> The first passes $V Q(x)Q(y)$ to $F_x\otimes F_y\otimes V$.
> The second passes $U\otimes F_x\otimes F_y$ to $Q(x)Q(y) U$.
> This is valid on each matching height by ⟨1⟩2. Substitution in
> the tensor law for $W^Z$ gives (27) with these maps, since the
> operations on different factors commute.
>
> **⟨2⟩2.** The comparison in ⟨1⟩3 uniquely gives
> $R_{x\star y}=(J_{x,y}\otimes1_V)R_{x,y}$, and
> $L_{x,y}=L_{x\star y}(1_U\otimes J_{x,y})$ after the $Q$ identifications.
>
> **Proof.** These are the two equations of (28) for comparison of the
> factorizations in ⟨2⟩1 and ⟨1⟩2.
>
> **⟨2⟩3.** These comparisons are natural, associative and unital.
>
> **Proof.** For $h:x\to x'$ and $k:y\to y'$, move the induced maps
> through the first and then the second component of $R_{x,y}$ by (28).
> The resulting arrow on $F_x\otimes F_y$ is $F(h)\otimes F(k)$.
> Moving the same maps through $R_{x\star y}$ gives $F(h\star k)$,
> proving naturality by ⟨2⟩2. For three objects use
> $V Q(x)Q(y)Q(z)$ and pass the row through the three factors in
> order. Both parenthesizations have this same ungrouped composite
> $R_{x,y,z}$ by associativity of the Hilbert matrix product. Comparing
> with the grouped row maps gives respectively
> $J_{x\star y,z}(J_{x,y}\otimes1)$ and
> $J_{x,y\star z}(1\otimes J_{y,z})$. Transport the first target to
> the second by the image of the associator. The two comparisons
> coincide because the $Q$ identifications obey that associator and
> (28) acts on its image. Cancel the unitary $R_{x,y,z}$ and $1_V$.
> The unit comparisons use the canonical choice in ⟨1⟩2.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 are the monoidal functor laws, including
> the associator even for objects with integral fusion dimensions.

**⟨1⟩5.** The $F_x$ are finite dimensional.

**Proof.** The functor preserves both conjugate equations. In Hilbert
spaces the two coevaluation vectors can be approximated in norm by
finite sums of elementary tensors. The identity on $F_x$ expressed by
one conjugate equation is thus an operator norm limit of finite-rank
maps, by continuity of contraction with those vectors. A compact
identity forces finite dimension.

**⟨1⟩6.** The stated microscopic hypothesis gives the input (25).

**Proof.** By P6-SPIN add the bounded fixed penalty on a fixed spin
site. The unique legal ground stays unique and its gap stays bounded
below along the sequence. Cut into five consecutive blocks of positive
limiting fractions. P6-GAP supplies the alternative hypotheses of
P6-CUT. Its hypotheses on the states use precisely the given membership
in (17). Apply P6-CUT.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give the strong unitary tensor functor on
$\mathcal C^{\rm rev}$. For $\mathcal C$ use the same arrow maps,
flipping $F_x,F_y$ before applying $J_{y,x}$. The symmetry of Hilbert
tensor products satisfies the coherence laws for this reversal.
Step ⟨1⟩6 gives the spectral obstruction. If gaps failed to tend to zero
while uniqueness and neutrality held, take a subsequence bounded below
to obtain exactly the forbidden input.

## What this leaves open

A fiber functor is not required for a critical vacuum. The gap here
precedes any size rescaling. A gap of order inverse length in the
joint puncture criterion is compatible with this theorem. The
argument supplies neither that scale nor a continuous stress tensor.
