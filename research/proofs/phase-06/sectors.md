# P6-SECT · Which central punctures contain the two ordinary spin readings?

**Inputs.** Use [P6-PATH](paths.md) with arbitrary $\mathcal C$. A
central object $p$ consists of an underlying object $F_0p$ and a
unitary natural half-braiding $e_X:(F_0p)X\to X(F_0p)$ satisfying the
tensor and unit identities. The letter $F_0$ denotes forgetting this
braiding. For any object $W$ use
$$
      K_p(W)=\operatorname{Hom}(F_0p,W),\qquad
      \langle f,g\rangle=\operatorname{Tr}_{F_0p}(f^*g).
$$
For $W=XV$ rotate $X$ to the end by
$$
  L_X f=(g e_{\bar X}\otimes 1_X)(1_{F_0p}\otimes R_X),\qquad
  g=(R_X^*\otimes1_V)(1_{\bar X}\otimes f).                      \tag{30}
$$
This is the convention in the pinned
[annulus, §1](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/annulus-lattice.md#L17-L24).
Use the standard rigidity identities given there, with standard nested
solutions on products. We need only the part of the puncture comparison
proved below. For comparison see [L3, §2](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/tube-paths.md#L22-L37).

Take the direct sum of $K_p(W)$ over all simple central $p$ once.
A *word Hamiltonian* acts by postcomposition by $h=h^*$ on a consecutive
$k$-site word, with other translates obtained by conjugation by the
cyclic bend (30). Use $W=Y^n$, $n>2k$, a fixed site $Y$ with vacancy
and a fixed Hermitian $h\in\operatorname{End}(Y^k)$. Suppose the
joint Hamiltonian has a simple lowest vector $f_n$ in the unit puncture
and gap $\gamma_n>0$. No unscaled lower bound on $\gamma_n$. The
following assertion also makes sense separately at each size.

**Output.** The same energy subtraction, a unique ground and a gap
at least $\gamma_n$ hold in both readings below.

* The regular legal height ring of $Y$ with the cyclic word action of
  $P(h)$, ground (17).
* For **any** unitary fiber functor $F$, the ordinary spin ring
  $F(Y)^{\otimes n}$ with word density $F(h)$ and ground $F(f_n)$,
  using the tensorators to identify the spaces.

In particular the gap statement does not require the two readings
to contain every puncture or to have the same multiplicities.

**⟨1⟩1.** Each reading is a linear star functor $T$ of the word $W$
to finite Hilbert spaces, with natural unitary cyclic changes
$\sigma_{X,V}:T(XV)\to T(VX)$ satisfying
$$
 \sigma_{1,V}=1,\qquad
 \sigma_{XY,V}=\sigma_{Y,VX}\,\sigma_{X,YV}.
 \tag{31}
$$

**Proof.** For $T(W)=\bigoplus_a P(W)_{aa}$ use (20) to write
$T(XV)=\bigoplus_{a,b}P(X)_{ab}\otimes P(V)_{ba}$. Interchange the
two factors. The three-word expression proves (31). For $T(W)=F(W)$
use the usual flip in Hilbert spaces. Coherence of the tensorators
gives (31) also for nonskeletal choices. Both functors represent a word
endomorphism by its specified action.

**⟨1⟩2.** Any such functor $T$ is unitarily identified with $K_p$
for some central object $p$, carrying the cyclic changes to (30).

> **⟨2⟩1.** Set $A=\bigoplus_i i^{\oplus\dim T(i)}$.
> There is a natural unitary from $\operatorname{Hom}(A,W)$ with
> spherical trace inner product to $T(W)$.
>
> **Proof.** With inclusions $u_{ij}:i\to A$ and orthonormal bases
> $v_{ij}$ of $T(i)$ send $f$ to
> $\sum_{i,j}\sqrt{d_i}\,T(fu_{ij})v_{ij}$. The trace on $A$ gives
> exactly this inner product. Resolution of $W$ into simples gives
> surjectivity. Postcomposition gives naturality.
>
> **⟨2⟩2.** Under this identification the family $\sigma_{X,V}$
> gives a unique unitary $e_{\bar X}:A\bar X\to\bar X A$.
>
> **Proof.** The bend $f\mapsto g$ of (30) identifies
> $\operatorname{Hom}(A,XV)$ with $\operatorname{Hom}(\bar X A,V)$.
> Its inverse is $g\mapsto(1_X\otimes g)(\bar R_X\otimes1_A)$.
> The other bend $b\mapsto(b\otimes1_X)(1_A\otimes R_X)$ identifies
> $\operatorname{Hom}(A\bar X,V)$ with $\operatorname{Hom}(A,VX)$.
> Both are unitary by the two partial trace identities and conjugate
> equations. Between these identifications $\sigma_{X,V}$ is natural
> in $V$, so takes $g$ to $g e_{\bar X}$, by applying naturality to
> the identity on $\bar X A$. The inverse is similarly precomposition.
> Isometry for all $g$ implies $e_{\bar X}e_{\bar X}^*=1$ by the
> faithful trace pairing against $g^*g$, so invertibility gives unitarity.
>
> **⟨2⟩3.** This is a half-braiding, with the specified direction.
>
> **Proof.** For $s:X\to X'$ the first bend converts multiplication
> by $s$ on the output leg to precomposition by $s^\vee\otimes1_A$.
> The second uses $1_A\otimes s^\vee$ instead. Thus naturality gives
> $(s^\vee\otimes1_A)e_{\bar X'}=e_{\bar X}(1_A\otimes s^\vee)$.
> Duality is an equivalence with reversed arrows. For a product write
> $g_{XY}=(R_{XY}^*\otimes1_V)(1_{\bar Y\bar X}\otimes f)$,
> with $R_{XY}=(1_{\bar Y}\otimes R_X\otimes1_Y)R_Y$. The two
> successive bends in (31), before the last inverse bend, give
> $g_{XY}(1_{\bar Y}\otimes e_{\bar X})(e_{\bar Y}\otimes1_{\bar X})$:
> the $Y$ evaluation acts on $f$ immediately after the $X$ evaluation,
> and the inserted $X$ cup passes the $Y$ crossing on disjoint factors.
> Compare with the single bend $g_{XY} e_{\bar Y\bar X}$ for every
> $g_{XY}$. This proves the tensor identity, and (31) gives the unit.
>
> **⟨2⟩QED.** The unitary in ⟨2⟩1 now gives $K_p$ with $F_0p=A$
> by ⟨2⟩2–3. One can first choose duals on a skeleton and transport by
> the naturality just proved.

**⟨1⟩3.** The unit central object occurs exactly once in each $p$.

> **⟨2⟩1.** The multiplicity equals the dimension of natural linear
> families $\operatorname{Hom}(1,W)\to T(W)$ commuting with the bends.
>
> **Proof.** Under ⟨1⟩2 a family has form $f\mapsto f c$ for $c:A\to1$,
> by naturality at the identity of the tensor unit. Commuting with
> the bends is equivalent to
> $(1_{\bar X}\otimes c)e_{\bar X}=c\otimes1_{\bar X}$. Indeed take
> (30) on both sides and cancel the two bends for all $g:\bar X\to V$.
> This is exactly centrality of $c$.
>
> **⟨2⟩2.** For the fiber reading this space is one dimensional.
>
> **Proof.** The value at $1$ belongs to $F(1)=\mathbb C$, giving
> the upper bound. $f\mapsto F(f)$ is one such isometry. To check
> the bend, take (18) and use that $F$ preserves standard solutions
> by the dimension and singular-value argument in
> [P6-GAPPED](pair-model.md) ⟨1⟩1. In dual Hilbert bases the unit
> cup and its opposite are exchanged by the ordinary flip.
>
> **⟨2⟩3.** For the height reading any family has coefficients
> $c_a(1_a\otimes f)$, with $c_a/d_a$ constant.
>
> **Proof.** The coefficients are its value on the unit. Insert the
> normalized cup $f=\bar R_i/\sqrt{d_i}$. Formula (22) of P6-PATH,
> multiplied in initial sector $a$ by $c_a\sqrt{\mathcal D}/d_a$,
> gives its amplitudes in an orthogonal path expansion. After the flip
> and comparison at the new starting height $b$, the same nonzero
> coefficients are multiplied instead by $c_b\sqrt{\mathcal D}/d_b$.
> Thus $c_a/d_a=c_b/d_b$ whenever $b\subset a i$, in particular
> from $a=1$ to every $b=i$. Conversely (17) is natural and commutes
> with rotations by P6-PATH.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 give multiplicity one and identify the
> ground embeddings up to a common phase.

**⟨1⟩4.** Every $K_p$ here splits into simple punctures with
multiplicities, preserving the word operators and bends.

**Proof.** The algebra of central endomorphisms of $p$ is a
finite-dimensional star subalgebra of $\operatorname{End}(A)$. Resolve
its identity by minimal projections. Their ranges as subobjects carry
unitary restricted half-braidings by centrality, with scalar central
endomorphisms by minimality. The corresponding source decomposition
of $\operatorname{Hom}(A,W)$ is orthogonal by the trace. Both
postcomposition and (30) preserve the decompositions. This needs no
completeness assertion about an infinite-volume representation category.

**⟨1⟩QED.** The Hamiltonian in ⟨1⟩1 is precisely the sum of the same
translated terms as in each simple summand of ⟨1⟩4 by ⟨1⟩2. The unit
appears exactly once with the stated embeddings by ⟨1⟩3. Every other
summand has energies at least $\gamma_n$ above that ground, as does
the orthogonal complement in the unit summand. This proves both
claims at each size. The decomposition depends on the chosen reading.
