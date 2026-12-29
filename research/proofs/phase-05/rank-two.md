# P5-FUCH · Which scalar equations are equivalent to rank-two Schlesinger data?

[Register](../../dag.md) · [Conventions](schlesinger.md) · Proposed

**Inputs.** In [P5-SCH](schlesinger.md) require traceless complex
two by two residues and the ordinary trace. All $N$ finite positions
are labelled independent variables. Supply a holomorphic log germ
$l(t)$ with $l(t^*)=0$ and constants $d_1,\ldots,d_N\in\mathbb C$
candidate for the diagonal traces. If these are unknown, quantify
over them as below. Define $G_{ii}=d_i$, and off the diagonal
define $G_{ij},C_{ijk}$ from (2) of P5-SCH. Extend $C$ by
alternation, including zero on repeats. The pairs are unordered.
For ordered triples $I,J$ write $G_{I,J}$ for the indicated
submatrix and $C_I$ for the triple value. Compare
[P5-KS](../../glossary.md#p5-ks), Theorem 3.1 and the concluding
question on equivalent scalar equations. No sufficiency theorem
is imported.

**Output.** The following finite list of differential identities
of order at most four, with algebraic tests at **one** point, is
necessary and sufficient for the normalized germ $e^l$ to arise
from (1) of P5-SCH with these diagonal traces.

* At $t^*$ require
  $$
  \operatorname{rank}G\le3,\qquad
  C_I C_J=-2\det G_{I,J}\quad\text{for all triples }I,J.
  \tag{1}
  $$
* As germs require
  $$
  \begin{aligned}
  dl&=\sum_{i<j}G_{ij}\eta_{ij},\\
  dG_{ij}&=\sum_{k\ne i,j} C_{ijk}(\eta_{ik}-\eta_{jk}),\\
  dC_{ijk}&=2\sum_{\rm cyc(i,j,k)}
     \sum_{a\ne i}(G_{ij}G_{ak}-G_{aj}G_{ik})\eta_{ia}
          \quad(i,j,k\ \text{distinct}).
  \end{aligned}
  \tag{2}
  $$

On this image the mixed two- and three-jets at one point suffice
to invert the completely reducible tuple up to common conjugation,
hence all its marked data by P5-SCH. Here completely reducible means
a tuple acting semisimply as a joint matrix algebra. For arbitrary
tuples the exact remaining freedom is an upper triangular extension
of the recovered characters when the Gram rank is at most one.
The normalization and exponents at infinity are included. For
unknown diagonals the candidate set is exactly a finite-dimensional
algebraic set described below. An unframed divisor alone is not the
input $l$.

**⟨1⟩1.** Equations (1)–(2) are necessary.

**Proof.** On $\mathfrak{sl}_2$ the trace form is nondegenerate.
The three Pauli matrices divided by $\sqrt2$ are an orthonormal
basis over $\mathbb C$ for this bilinear form. In that basis
$\operatorname{tr}([A,B]C)$ is $i\sqrt2$ times the oriented
determinant, yielding (1). The first two differential identities
are P5-SCH. Differentiate
$C_{ijk}=\operatorname{tr}(A_i[A_j,A_k])$ cyclically. The
identity
$$
 [[U,V],W]=2\big(\operatorname{tr}(VW)U-\operatorname{tr}(UW)V\big)
$$
follows by polarization of $U^2=\operatorname{tr}(U^2)I/2$.
Consequently
$\operatorname{tr}([A_i,A_a][A_j,A_k])
=2(G_{aj}G_{ik}-G_{ij}G_{ak})$. Substitute P5-SCH (1) for
$dA_i$ to obtain the third equation of (2).

**⟨1⟩2.** A tuple with initial invariants (1) always exists.

**Proof.** Factor the symmetric matrix as $G=V^t V$ by complex
congruence, using $r=\operatorname{rank}G$ independent rows.
Identify the columns with vectors in the first $r$ coordinates
of the Pauli basis of ⟨1⟩1. For $r<3$ all prescribed $C_I$ vanish
by (1) with $I=J$. For $r=3$ choose a nonzero minor of the
column matrix. The two possible orientations produce the two
square roots of the prescribed product at that triple. Use the
one with correct sign, then (1) with this triple fixed gives all
the remaining values. For $r=0$ take the zero tuple.

**⟨1⟩3.** Equations (1)–(2) suffice.

**Proof.** Start the analytic Schlesinger system in P5-SCH with
the residues from ⟨1⟩2. Its invariants obey the closed first-order
system for $(G,C)$ in (2), with the same initial values as those
from $l$. Restrict to line segments from the basepoint in a small
polydisc. Ordinary analytic ODE uniqueness identifies the invariants
along every segment, without any division by a minor. The first
line and normalization then identify the scalar. The test only
requires (1) at the basepoint because the differential equations
propagate realizability.

**⟨1⟩4.** For Gram rank two or three the tuple is irreducible
and unique up to common conjugation.

> **⟨2⟩1.** The span has nondegenerate form of the same rank.
>
> **Proof.** A degenerate two-plane in a nondegenerate three-space
> has rank one, and the full space is nondegenerate. A triangular
> tuple has Gram rank at most one by multiplying its diagonal
> entries. In dimension two, common reducibility would give such
> a triangular basis.
>
> **⟨2⟩2.** Any two realizations are related by an oriented
> orthogonal map of $\mathfrak{sl}_2$.
>
> **Proof.** Nondegeneracy makes the kernels of the two column
> maps equal to $\ker G$. Thus matching columns gives an isometry
> of their spans. For a plane extend it to the orthogonal line
> with the orientation-preserving sign. For the full space the
> sign is fixed by $C$.
>
> **⟨2⟩QED.** The oriented isometry preserves the alternating
> tensor of ⟨1⟩1 and the form, hence the Lie bracket. Every such
> automorphism is inner. Indeed the image of
> $\operatorname{diag}(1,-1)$ has eigenvalues $1,-1$ by its trace
> square, so conjugate to fix it. The two one-dimensional root
> spaces must then scale inversely by their bracket. A diagonal
> conjugation implements these scalings. This proves the claim.

**⟨1⟩5.** The exact ambiguity at ranks zero and one is triangular.

**Proof.** If the span is a degenerate plane, its radical is a
nonzero nilpotent line by the trace-square identity. Conjugate it
to $\mathbb C E_{12}$. Its orthogonal plane is upper triangular.
A one-dimensional span can always be triangularized, and a totally
isotropic subspace has dimension at most one. Thus in either case
all possible initial residues are, up to simultaneous conjugation,
$$
 R_i=\begin{pmatrix}a_i&b_i\\0&-a_i\end{pmatrix},
 \qquad G_{ij}=2a_i a_j,\qquad C=0 .
 \tag{3}
$$
The diagonal list is fixed up to simultaneous sign. The $b_i$
are arbitrary modulo common conjugation. Conversely every such
choice has the same invariants and therefore the same scalar by
⟨1⟩3. The equations preserve triangularity and the diagonal list.
The completely reducible representative sets $b_i=0$. For a concrete
loss of marked data take one nonzero nilpotent residue and all
others zero versus the zero tuple. Both give scalar one and zero
exponents, but the first loop has nonidentity unipotent monodromy.

**⟨1⟩6.** If diagonal traces are unknown their fibre is algebraic,
and (2) is only linear in those unknowns.

**Proof.** In the last line of (2) each summand contains at most one
diagonal entry. The first two lines for distinct indices do not
use them. The third line gives an affine linear system, including
all its Taylor coefficients at the basepoint. Its augmented rows
span a subspace of dimension at most $N+1$, so some finite subset
defines the same affine constraints. This assertion alone supplies
no a priori Taylor cutoff. Intersect with the finite base equations
(1), including the rank minors, and use ⟨1⟩2–5. For each solution
the trace square at infinity is $\sum_{ij}G_{ij}$. If required,
specify it by one more linear constraint. Even for known $d_i$,
choosing a Jordan type or a resonant flag when (3) is possible
requires the corresponding extra selection.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give a scalar range theorem. Steps
⟨1⟩4–6 give the complete fibre prescription, including necessity
of additional data for extensions. The equations as germs involve
more than a finite list of measured numbers. The two- and three-jet
inverse is for a known realization class with given $d_i$.
No existence at singular times or single-valuedness over the
configuration space has been assumed.
