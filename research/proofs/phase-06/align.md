# P6-ALIGN · Can neighbouring cuts use the same fiber functor?

**Inputs.** In [P6-PATH](paths.md) take an arbitrary sequence of neutral
vectors satisfying the alternative state input of [P6-CUT](cut.md)
on five blocks. Keep **four** arcs $A,B,U,R$ with $R=VW$ as in
[P6-FIVE](five.md), now numbered $1,\ldots,4$ in that order. Use the
proofs of P6-CUT and [P6-FIBER](fiber.md). The argument is about
ordinary unit vectors, with no bound on the finite word lengths or
limiting Schmidt ranks.

**Output.** After one common subsequence and height-preserving
embeddings there are Hilbert matrix supports
$K_i=U_i V_i$ with $U_i$ a column and $V_i$ a row. The limiting
vector is a cyclic product of unit pairs
$\eta_i\in V_i U_{i+1}$ with full Schmidt supports (cyclic indices).
The limiting recouplings of the individual arcs factor with one
unitary fiber functor $F$ of $\mathcal C^{\rm rev}$:
$$
 \begin{split}
 R_{i,x}:V_i Q(x)&\longrightarrow F_x\otimes V_i,\\
 L_{i,x}:U_i\otimes F_x&\longrightarrow Q(x)U_i,\\
 W^{K_i}_x&=(L_{i,x}\otimes1)(1\otimes R_{i,x}).
 \end{split}                                                     \tag{31a}
$$
They obey (28) of P6-FIBER and its tensor law at each $i$. For the
**three internal joins** $i=1,2,3$ and every $z\in F_x$ they satisfy
$$
   (1_{V_i} L_{i+1,x})(\eta_i\otimes z)
        =(R_{i,x}^*1_{U_{i+1}})(z\otimes\eta_i).                 \tag{32}
$$
Here products carrying a shared height are Hilbert matrix products.
The initial seam $4,1$ need not obey a prescribed identification of
the functor with itself.

**⟨1⟩1.** There is a common subsequence with the individual and
two-arc recouplings of P6-CUT at each internal join.

**Proof.** Keep the four-pair output of P6-FIVE when applying P6-CUT
⟨1⟩1. Its ⟨1⟩2 applies at each arc to the two neighbouring height
records. It uses only that the support of a neighbouring pair of
arcs is the full two outer factors times their fixed inner pair,
which holds on the four-cycle. For each adjacent pair the remaining
two arcs can also be grouped as the third arc of P6-CUT. Use the
**same** endpoint factors throughout, defined by the four-pair state.
The positive-band extraction in P6-CUT ⟨1⟩4 can be made simultaneously
for the four arcs by diagonal selection. P6-CUT ⟨1⟩5 gives (25)
separately at every join.

**⟨1⟩2.** At any one join, the splitting for the two-arc transport
also splits both individual recouplings, with the very same intermediate
space.

> **⟨2⟩1.** Suppress $x$ and denote the two arcs by $1,2$ for this
> step. Write $T$ for their joint support unitary, $S_i=W^{K_i}_x$,
> and $F_x,L_1,R_2$ for the splitting of $T$ in P6-FIBER (27).
> The marginal vector state of $\eta=\eta_1$ on $U_2$ is faithful,
> as is the other marginal on $V_1$. With $\omega_{U_2}$ the first,
> $$
> (\omega_{U_2}\otimes{\rm id})[S_2^*(1\otimes B)S_2]
>                  =R_2^*(1\otimes B)R_2,\qquad B\in B(V_2).    \tag{33}
> $$
>
> **Proof.** Use the two operations in P6-FIBER ⟨1⟩1. Inserting the
> initial pair, applying $S_2$ and taking the pullback of a final
> observable on $V_2$ gives the left side, with a spectator $1_{U_1}$.
> $S_1$ acts on the other factors. Inserting the pair **after** $T$
> gives the right side with the same spectator, by (27). Equation
> (25) identifies the results. Full Schmidt support gives faithfulness.
>
> **⟨2⟩2.** The slice in (33) can be removed, replacing the right
> side by its tensor product with $1_{U_2}$.
>
> **Proof.** For $X=S_2^*(1\otimes B)S_2$ let $E$ be the slice and
> $b=E(X)$. Then $E(X^*X)=b^*b$ by (33) at $B^*B$, since the
> right side represents a star homomorphism. Consequently
> $E((X-1\otimes b)^*(X-1\otimes b))=0$. Slicing a positive operator
> with a faithful density is faithful: test on each vector of the other
> factor and expand the strictly positive Schmidt weights. Thus
> $X=1\otimes b$.
>
> **⟨2⟩3.** There is a unitary $L_2$ with
> $S_2=(L_2\otimes1)(1\otimes R_2)$, and a unitary $R_1$ with
> $S_1=(L_1\otimes1)(1\otimes R_1)$.
>
> **Proof.** For the first assertion apply the last-factor commutant
> argument of P6-FIBER ⟨1⟩2 to ⟨2⟩2. For the other use (25) for
> the inverse, which first applies $S_1^*$ and then $S_2^*$ on the
> inserted pair. Slicing $S_1(A\otimes1)S_1^*$ on $V_1$ gives
> $L_1(A\otimes1)L_1^*$ for every $A\in B(U_1)$, by the same
> calculation with input and output interchanged. The faithful slice
> argument removes the slice, and the first-factor commutant gives
> $R_1$. Initial and final projections are preserved as in P6-FIBER.
>
> **⟨2⟩QED.** Insert the two splittings from ⟨2⟩3 into (25) and
> cancel the outer unitaries $L_1,R_2$ and spectator identities.
> This gives $(R_1 1)(1 L_2)(\eta\otimes z)=z\otimes\eta$, which
> is (32) at this join.

**⟨1⟩3.** The individual splittings in ⟨1⟩2 are coherent for the
joint functor, including their arrow and tensor maps.

**Proof.** The identities (28) of P6-FIBER for $S_2$ determine its
arrow map already from $R_2$, hence give exactly the arrow map for
$T$. The identity for $R_{x\star y}$ there likewise determines the
tensorator from that same row. The other column $L_2$ must then obey
the corresponding equations by the comparison of the two splittings.
For $S_1$ use the column $L_1$ instead. Units are canonical by the
same cancellations. This verifies coherence for every arrow and
tensor product, beyond the separate Hilbert space factorizations.

**⟨1⟩4.** A simultaneous choice exists for the three internal joins.

**Proof.** Start with the first. At the second join compare the two
factorizations of $S_2$ obtained from the two joins. P6-FIBER ⟨1⟩3
gives one unitary between the two intermediate spaces for each $x$.
It is natural by (28) on $S_2$, and monoidal by comparing the row maps
at $x\star y$ with their two-step composites. Transport both splittings
of the second join by these unitaries. This keeps (32), since the
same identification is used on its two sides, and makes the choices
on $S_2$ identical. Do the same at the third join using $S_3$.
No closing consistency around the fourth join is needed.

**⟨1⟩QED.** Step ⟨1⟩1 gives the joint limit and its recouplings.
Steps ⟨1⟩2–4 give (31a) and (32) on a common functor, as claimed.
