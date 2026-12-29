# P2-H · Can the rectangular counterexample be a unique ground state?

**Inputs.** Use [P2-K](qubits.md) with its notation $K,M,u_l$ and
its normalized translation-invariant superposition $\psi_N$.
The only imported result is P2-K. For context on matrix product
injectivity and parent Hamiltonians see
[P2-JC](../../glossary.md#p2-jc), Theorem 1 and Corollaries 1–2,
and [P2-PG](../../glossary.md#p2-pg), condition C1 and Theorem 10.
We give the required power-of-two construction directly. Interaction
coefficients and ranges may depend on $N$. Energies here are in
microscopic projector units, with no conformal time rescaling.

**Output.** For every sufficiently large $N$ there exists a
translation-invariant frustration-free qubit Hamiltonian on the ring,
a sum of translates of one norm-one orthogonal projector on
$O(\log^2 N)$ consecutive sites, with a unique normalized ground
state up to phase satisfying all conclusions of P2-K. Its positive
finite-size gap is at most $e^{-aN}$ for some $a>0$ independent of
large $N$. The range can be reduced to $O(\log N)$ if only a
specified fixed inverse power of accuracy is required. There is
no claim of a fixed interaction or a conformal critical spectrum.

**⟨1⟩1.** The states of P2-K admit periodic one-site matrix product
representations of bond dimension $D=2^b$ with $b=O(\log^2 N)$.

**Proof.** Coefficients in such a representation are
$\operatorname{tr}(A_{s_1}\cdots A_{s_N})$ for two $D$ by $D$
matrices, up to normalization. Each identical-site product in
the first group uses a scalar block, multiplying the two local
amplitudes by the same $N$-th root of the desired product coefficient.
For a circular binary string $w=(w_i)_{i\in\mathbb Z/N}$ of the second
group take an $N$ by $N$ block whose matrix for bit $s$ has entries
$\delta_{j,i+1}\mathbf1_{s=w_i}$. Its periodic trace gives the sum
of the different rotations, each once, since P2-K excludes shorter
periods. Scale that block by the common coefficient's $N$-th root.
Direct sums add the contributions. Pad by zero blocks to the next
power of two above or equal to the total dimension, at most
$2(M+K)$.

**⟨1⟩2.** Arbitrarily close to this pair of matrices are real pairs
for which the products of exactly $L=2b$ letters span all $D$ by $D$
matrices over $\mathbb C$.

**Proof.** The determinant testing linear independence of the
$2^{2b}=D^2$ products in matrix coordinates is a real polynomial.
To exhibit a nonzero value, take the basis of binary strings of
length $b$ and for $\epsilon=0,1$ use
$$
 A_\epsilon|t_1\ldots t_b\rangle
   =(-1)^{\epsilon t_1}|t_2\ldots t_b\epsilon\rangle .
$$
For each chronological sequence $u$ of $b$ applications, the product
is $|u\rangle\langle h_u|$ with $h_u(t)=(-1)^{u\cdot t}$.
The rows $h_u$ are mutually orthogonal and nonzero by summing
characters on the binary cube. A second such product with word $v$
gives $|v\rangle\langle h_u|$ times a nonzero sign. These form a
basis as $u,v$ vary, irrespective of how products are enumerated.
A nonzero real polynomial cannot vanish on an open ball. This proves
density, including near pairs with zero padding.

**⟨1⟩3.** For each $N$ choose such a perturbation with normalized
periodic vector $\phi_N$ satisfying $\|\phi_N-\psi_N\|\le e^{-N}$.
It retains the conclusions about the readouts in P2-K.

**Proof.** The unnormalized coefficient map at fixed $N$ is polynomial
and nonzero at the original pair. Normalize continuously there and
apply ⟨1⟩2. Translation invariance follows from cyclic trace.
The degree-$n$ word variation is at most $2n e^{-N}$, and the
divisors lose only a fixed polynomial for each fixed order as in
P2-K ⟨1⟩4.

**⟨1⟩4.** A parent projector on $L+1$ sites has a one-dimensional
joint kernel on the ring for $N\ge2L+1$.

> **⟨2⟩1.** Write $G_l$ for the image of
> $X\mapsto(\operatorname{tr}(X A_{s_1}\cdots A_{s_l}))_{s_1,\ldots,s_l}$
> for the perturbed matrices. The map is injective for $l\ge L$.
>
> **Proof.** The trace pairing on matrices is nondegenerate. Length
> $L$ products span by ⟨1⟩2. In particular the $A_i$ have no common
> kernel and their images span $\mathbb C^D$. The row spaces of all
> $A_i$ together span the dual by the common-kernel property. Thus
> $\sum_i M_D(\mathbb C)A_i=M_D(\mathbb C)$, proving the length
> extension inductively.
>
> **⟨2⟩2.** For $l\ge L+1$,
> $$
> (G_l\otimes\mathbb C^2)\cap(\mathbb C^2\otimes G_l)=G_{l+1}.
> $$
>
> **Proof.** One inclusion follows by absorbing an end matrix in
> $X$ and using trace cyclicity. For the other, equate coefficients
> with endpoints $i,j$ and intervening product $Q$ of length $l-1$.
> The two descriptions give
> $\operatorname{tr}(X_j A_i Q)=\operatorname{tr}(Y_i Q A_j)$.
> By ⟨2⟩1 this implies $X_j A_i=A_jY_i$ for all $i,j$.
> The prescription $X(\sum_i A_i v_i)=\sum_i Y_i v_i$ is well defined.
> Indeed a vanishing left input puts the right side in the common
> kernel of the $A_j$. The input spans all vectors. Hence $Y_i=X A_i$,
> $X_j=A_j X$ and the coefficient has the required form.
>
> **⟨2⟩3.** Put $P$ equal to the orthogonal projector onto
> $G_{L+1}^\perp$. The sum $H_N$ of its $N$ periodic translates
> has joint kernel spanned by the periodic vector.
>
> **Proof.** The vector belongs to every local kernel by the trace
> formula. The projector is nonzero since $\dim G_{L+1}=D^2<2^{L+1}$.
> For open intervals the common kernel is $G_l$ by ⟨2⟩2 and induction
> from $l=L+1$. Thus a periodic ground vector has coefficients
> $\operatorname{tr}(X A Q)$ with $A,Q$ products of lengths $L,N-L$.
> Cutting the ring after $L$ instead gives
> $\operatorname{tr}(X' Q A)$ for the same entries. By ⟨2⟩1 and
> linearity $XA=A X'$ for every matrix $A$. Taking $A=I$ gives
> $X=X'$, then $X$ is scalar.
>
> **⟨2⟩QED.** The positive projectors have joint kernel as in
> ⟨2⟩3, so the normalized vector is the unique ground state up to phase.
> The size constraint holds eventually by ⟨1⟩1.

**⟨1⟩5.** There is an orthogonal test state with exponentially small
energy.

**Proof.** Let $\chi$ be the equal-amplitude normalized sum over the
$M$ string labels of P2-K ⟨1⟩3. Give each rotation number $j$ in
each orbit the phase $e^{2\pi i j/N}$ to form $\chi'$. It has a
nontrivial translation eigenvalue, so $\chi'\perp\phi_N$. In any
term $P_l$ of $H_N$ the complement of the support contains a
contiguous interval of length $\lceil 10\log_2 M\rceil$. Distinct
strings differ there, giving
$\langle\chi',P_l\chi'\rangle=\langle\chi,P_l\chi\rangle$ exactly.
Write the unnormalized original superposition of P2-K as
$\xi+\sqrt w\,\chi$, where $\xi$ is the first group and $w\to1$.
Each matrix element across these groups is bounded by
$(\sqrt3/2)^{N-L-1}$ by the product overlap outside the support
and $\|P_l\|=1$. The sum of cross terms is at most
$2\sqrt{KM}(\sqrt3/2)^{N-L-1}$ in modulus by Cauchy–Schwarz.
Since $\langle\xi,P_l\xi\rangle\ge0$, the original sum has norm
tending to one, and
$\langle\psi_N,P_l\psi_N\rangle=\|P_l\psi_N\|^2\le e^{-2N}$
by ⟨1⟩3–4, we get
$$
 w\langle\chi',P_l\chi'\rangle
 \le (1+o(1)) e^{-2N}
       +2\sqrt{KM}(\sqrt3/2)^{N-L-1}.
$$
Summing over $N$ terms and using $\log M,L=o(N)$ gives the asserted
upper bound by the variational principle. Uniqueness in finite
dimension gives a positive gap at each such size.

**⟨1⟩6.** A logarithmic range suffices for any fixed requested
accuracy exponent $A>0$.

**Proof.** In P2-K replace $M$ by $N\lceil N^{b'}\rceil$, where
the exponent $b'>0$ is fixed so that $3(1+b')>\gamma+A$.
The added mass is
$O(N^\gamma/M^3)=o(N^{-A})$. The errors of the polar comparison
are still smaller than every inverse polynomial. The fourth-root
sum gives the same ideal divisor exactly, and the normalized moment
error in it is $o(N^{-A})$ for each fixed order. The substring
and parent lengths are now $O(\log N)$. All other estimates in
⟨1⟩1–5 continue to hold.

**⟨1⟩QED.** Steps ⟨1⟩1–4 construct the unique parents, ⟨1⟩5
bounds their gaps, and ⟨1⟩6 gives the fixed-accuracy variant.

## Scope

The construction uses arbitrary precision in the perturbation. It
provides no uniform bound on the conditioning of a parent projector
and no single size-independent interaction. In particular a finite-size
gap tending to zero and a translation-invariant unique ground state
cannot by themselves identify a conformal cylinder spectrum from
rectangles.
