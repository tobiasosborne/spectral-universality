# P6-FIVE · What do separated blocks force on a pure ring?

**Inputs.** A pure unit vector on five separable Hilbert tensor factors
$A,B,U,V,W$ in cyclic order. Here $W$ is a block name only inside this
lemma. Each single-block von Neumann entropy is finite, in nats. Require
product reductions on just six separated pairs of regions,
$$
 (AB,V),\ (U,W),\ (BU,W),\ (A,V),\ (A,U),\ (B,VW).             \tag{7}
$$
A product reduction means $\rho_{FG}=\rho_F\otimes\rho_G$.
Use strong subadditivity with finite entropies and
[Jenčová and Petz, §6, Theorem 8](https://arxiv.org/pdf/math-ph/0412093#page=24)
for **faithful** normal densities. We will not apply the faithful theorem
directly to an arbitrary reduction. For the finite-dimensional theory
compare [Hayden et al., Theorem 6](https://arxiv.org/pdf/quant-ph/0304007).
No other result ID is needed.

**Output.** Group $C=UVW$. Up to independent isometries on the
single-arc supports, the vector on $A,B,C$ is a tensor product of
three bipartite pure states, one on each of $AB,BC,CA$, and local
pure factors. In fact with $R=VW$ there are independent pairs on
$AB,BU,UR,RA$ in the four-block partition. No translation invariance,
interaction, or particle basis is assumed.

**⟨1⟩1.** The state on $ABU$ saturates strong subadditivity.

**Proof.** Write $S_F$ for the entropy on $F$. All the entropies are
finite by subadditivity. Purity and (7), applied to the two complementary
sides of each partition, give
$$
 S_{AB}+S_V=S_U+S_W,\quad
 S_{BU}+S_W=S_A+S_V,\quad
 S_A+S_U=S_B+S_R .
$$
Thus $S_{AB}+S_{BU}=S_B+S_{ABU}$ since $S_R=S_{ABU}$. This use of
a fifth block supplies the crossing entropy relation missing from the
two opposite-pair tests alone.

**⟨1⟩2.** On the support of $\rho_B$ there is a countable orthogonal
decomposition into $L_j\otimes F_j$ such that
$$
        \rho_{ABU}=\bigoplus_j p_j \alpha_{A L_j}\otimes\beta_{F_j U}
        \quad (p_j>0).                                         \tag{8}
$$

> **⟨2⟩1.** Replacing either outer factor by its marginal with probability
> $1/2$ preserves zero conditional mutual information.
>
> **Proof.** For the $A$ replacement, retain a two-valued classical flag
> $T$. Then $I(AT:U\mid B)=I(T:U\mid B)+I(A:U\mid BT)=0$. The first
> term vanishes since the flag is independent of $BU$. The second is
> the mean of the two conditional informations, both zero by ⟨1⟩1 and
> by the product branch. Expand the chain rule in the other order.
> Strong subadditivity gives $0\le I(A:U\mid B)\le I(AT:U\mid B)$
> after discarding $T$. All terms are finite by subadditivity, since
> the single-factor entropies have not changed. The argument for $U$
> uses the same identities with $A,U$ exchanged.
>
> **⟨2⟩2.** Apply the faithful theorem to the twice-noised state.
>
> **Proof.** Work on the product of the three individual marginal supports,
> which contains the joint support by positivity. The twice-noised density
> dominates $\rho_A\otimes\rho_B\otimes\rho_U/4$ and is therefore faithful
> there. Its entropies are finite and it saturates strong subadditivity
> by ⟨2⟩1. Jenčová–Petz Theorem 8 gives (8) for this density.
>
> **⟨2⟩3.** Undo both linear maps in (8).
>
> **Proof.** On trace-class operators the replacement map $P$ (take the
> partial trace, then insert the fixed marginal) is a bounded idempotent.
> The noise $(1+P)/2$ has bounded trace-preserving inverse $2-P$.
> It acts on the outer factor alone, so undoing it on $A$ and $U$
> preserves the displayed block products and weights. The inverse need
> not be positive on arbitrary input. Here each resulting product is a
> positive block of the original density, and each factor has trace one.
> The two partial traces show the factors are positive.
>
> **⟨2⟩QED.** The bounded inverses also preserve the trace-norm convergent
> block sum. Steps ⟨2⟩1–3 prove (8) for the actual reduction.

**⟨1⟩3.** Only one block has positive weight in (8).

**Proof.** Schmidt decompose $ABU$ against $R$ in an eigenbasis adapted
to the blocks. The orthogonal subspaces of $R$ paired to distinct blocks
record $j$ perfectly. The block index is also measured on $B$ alone.
By (7) the two outcomes are independent. Their coincidence for each $j$
therefore gives $p_j=p_j^2$.

**⟨1⟩4.** A unitary identification of the support of $R$ splits the
vector into pure factors on $A L R_1$ and $F U R_2$, with $B=L\otimes F$
on its support.

**Proof.** Use a product eigenbasis of the two densities in the single
remaining block of (8) and the Schmidt basis on $R$. Identify the
latter with the tensor product of the two eigenvalue support spaces.
The Schmidt coefficients are products of the two square roots, so the
vector is the product of the canonical purifications. This proof works
for countably many positive eigenvalues, including degeneracies.

**⟨1⟩5.** The first factor splits into bipartite states on $AL$ and
$AR_1$, and the second on $FU$ and $UR_2$, splitting the supports of
$A$ and $U$ accordingly.

**Proof.** The reductions on $LR_1$ and $FR_2$ are products by (7)
for $B,R$ and ⟨1⟩4. Use the same product purification argument on each.

**⟨1⟩QED.** Step ⟨1⟩5 gives the four pairs. Grouping $U,R$ makes the
$UR_2$ pair internal to $C$, leaving precisely the three claimed pairs.

## Why two opposite products would not suffice

For four qutrits over $\mathbb F_3$, the vector
$3^{-1}\sum_{a,b}|a,b,a+b,a+2b\rangle$ has maximally mixed reductions
on every pair. Indeed each pair of linear forms and its complement are
invertible. This passes opposite independence. It cannot be made from
four independent pairs since its $S_{AB}+S_{BU}$ is $4\log 3$ while
$S_B+S_R$ is $2\log 3$. Four independent pairs give equality by adding
the entropies of the edges cut on each side.
