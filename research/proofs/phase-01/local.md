# P1-LOCAL · How can small overlaps be controlled by local operators?

[Register](../../dag.md#p1-local) · [Conventions](INTERFACE.md) · Proposed

**Inputs.** Use [replica](../../glossary.md#replica) at finite $N$.
Fix a word $w$ on $n\ge1$ copies. Give each arc an isometric embedding
of its spin Hilbert space into its left end, middle and right end factors.
Empty factors mean $\mathbb C$. At $p=AB,BC,CA$ call the two adjacent
ends $X_p$ (previous arc) and $Y_p$ (next arc). These letters denote
Hilbert spaces here. Put $M=\bigotimes_D M_D$ for the middle factors,
$K=\bigotimes_p K_p$ for auxiliary Hilbert spaces, and supply one vector
$B\in M\otimes K$ and bounded maps $E_p:K_p\to X_p\otimes Y_p$.
All are independent of $w$. Set

$$
v=(I_M\otimes\bigotimes_p E_p) B\ne0,\qquad
\eta=\inf_{\theta\in\mathbb R}
  \|\psi_N-e^{i\theta}v/\|v\|\|.
$$

Here $\psi_N$ denotes the embedded vector in the same factor order. The
spaces may be separable. One may always take exact data with $\eta=0$,
for example by using identity maps on paired ends. Content enters in the
estimates below. The tensor $B$ can be obtained from a single wavefunction
or from an open cut of its preparation. An invertible change on an
auxiliary leg may be absorbed into the other tensor.

For $\ell\ge1$ write $P_\ell$ for the unitary whose *output* slot $t$
on the $Y_p$ factors uses *input* slot $t+1\bmod\ell$. It fixes all $X_p$
factors. Choose strictly positive numbers $\lambda_{p,\ell}$,
common to all uses of the same junction and length. Define the local tests

$$
J_{p,\ell}=\lambda_{p,\ell}^{-1}
 (E_p^{\otimes\ell})^* P_\ell E_p^{\otimes\ell},\qquad
L_w=\prod_{(p,\gamma)}
 \frac{\lambda_{p,|\gamma|}}{\lambda_{p,1}^{|\gamma|}} .
$$

Here $\gamma$ runs over all cycles of
$g_p=\sigma_{\rm prev}^{-1}\sigma_{\rm next}$, including fixed points.
Neither a twisted lattice limit nor a continuum amplitude is an input.
No result IDs are imported. The spin convention is the one in
[the original definition](../../2026-12-29/replicas.tex).

**Output.** For any bounded comparison operators $J^\circ_{p,\ell}$
and vector $B^\circ$ on the same spaces, the scalar $W(w)/L_w$ is
approximated by a contraction of $B^\circ,J^\circ$ with the explicit
bound (3) below. In particular strong convergence of the single-copy
vectors and bounded weak operator convergence at each *one* end pair
suffice, provided the reference norm is nonzero and $\eta=o(L_w)$.
Errors in these vector and operator tests need only be $o(1)$ for fixed
inputs. All estimates are additive, including at a zero.

**⟨1⟩1.** Each entry of $J_{p,\ell}$ is a trace of a product of $2\ell$
single-copy matrices divided by $\lambda_{p,\ell}$.

**Proof.** In fixed orthonormal bases reshape $E_p u$ as a matrix $A_u$
with $X_p$ rows and $Y_p$ columns. In a product bra with entries $b_t$
and ket with entries $a_t$, summation over the $X_p$ label at $t$
gives $(A_{b_t}^*A_{a_t})_{y_{t+1},y_t}$. Thus the entry multiplied by
$\lambda_{p,\ell}$ is
$\operatorname{Tr}[(A_{b_\ell}^*A_{a_\ell})\cdots(A_{b_1}^*A_{a_1})]$.
For infinite bases approximate the Hilbert–Schmidt matrices by finite
ones. Tensor contraction is continuous in their Hilbert norms, as is
the trace by trace and operator norm bounds. In particular equal unit
test vectors on all legs give $\|A_u\|_{2\ell}^{2\ell}$ before division,
with the Schatten norm. Mixed entries may be complex.

**⟨1⟩2.** Define $U_w(J)$ from $M^{\otimes n}\otimes K^{\otimes n}$ to
itself by the following ordering, with the canonical regroupings understood.

* Each middle output $D,j$ reads middle input $D,\sigma_D(j)$.
* For each cycle $(j_1,\dots,j_\ell)$ at $p$ apply $J_{p,\ell}$ with
  inputs $p,\sigma_{\rm prev}(j_t)$ and outputs $p,j_t$ in that order.
  Fix cyclic starting points once for all comparisons.

Put $F_w(B,J)=\langle B^{\otimes n},U_w(J)B^{\otimes n}\rangle$ and
$s=F_{\mathrm{id}_1}(B,J)$, where $\mathrm{id}_1$ is the one-sheet word.
Then $s=\|v\|^2/\prod_p\lambda_{p,1}>0$ and

$$
\left|W(w)/L_w-F_w(B,J)/s^n\right|\le 2n\eta/L_w.                 \tag{1}
$$

**Proof.** On an arc the same isometry on every copy intertwines any
permutation of those copies. In the contraction of $v$, bra copy $j_t$
at $p$ reads $X_p$ from $\sigma_{\rm prev}(j_t)$ and $Y_p$ from
$\sigma_{\rm next}(j_t)=\sigma_{\rm prev}(j_{t+1})$. Distinct cycles use
disjoint labels on both sides. Extracting one $\lambda$ per cycle
leaves exactly $F_w(B,J)$. The one-sheet calculation gives $s$.
Normalizing $v$ gives the quotient in (1). On two unit vectors the
difference of permutation expectations is at most twice their distance,
since the operator is unitary. Telescope their $n$th tensor powers
and optimize the phase.

**⟨1⟩3.** Let $Q_p$ be orthogonal projections on $K_p$, let
$Q=I_M\otimes\bigotimes_p Q_p$ and choose $R\ge\max(\|B\|,\|B^\circ\|)$.
For each occurrence $i=(p,\gamma)$ put $\ell=|\gamma|$ and set

$$
M_i\ge\max(\|J_{p,\ell}\|,\|J^\circ_{p,\ell}\|),\qquad
e_i=\|Q_p^{\otimes\ell}(J_{p,\ell}-J^\circ_{p,\ell})Q_p^{\otimes\ell}\|.
$$

With $t=\|B-B^\circ\|+2\|(1-Q)B^\circ\|$ one has

$$
|F_w(B,J)-F_w(B^\circ,J^\circ)|\le
D_w:=2n R^{2n-1}t\prod_i M_i+
R^{2n}\sum_i e_i\prod_{j\ne i}M_j .                            \tag{2}
$$

**Proof.** Each auxiliary label is used exactly once on each side.
Consequently $U_w(J)$ is a tensor product between unitary reorderings
and has norm at most $\prod_i M_i$. Replace both vectors in the two
calculations by $QB^\circ$, telescoping all bra and ket factors.
Their combined cost is bounded by the first term. On those vectors
each test may be compressed on both sides. Telescope the compressed
operators one at a time for the second term. No dimension factor or
inverse $L_w$ occurs here.

**⟨1⟩4.** Write $s^\circ=F_{\mathrm{id}_1}(B^\circ,J^\circ)>0$,
$D_1=D_{\mathrm{id}_1}$, and assume $s_-=s^\circ-D_1>0$. Then

$$
\left|\frac{W(w)}{L_w}-\frac{F_w(B^\circ,J^\circ)}{(s^\circ)^n}\right|
\le \frac{2n\eta}{L_w}+\frac{D_w}{s_-^n}
 +\frac{nD_1 |F_w(B^\circ,J^\circ)|}{s_-^{n+1}} .              \tag{3}
$$

**Proof.** Use (2) also for the one-sheet word. The derivative of
$x^{-n}$ on $x\ge s_-$ is bounded in absolute value by $n/s_-^{n+1}$.
Apply (1), (2) and the triangle inequality. If needed replace the last
absolute value on the right by $R^{2n}\prod_i M_i$.

**⟨1⟩5.** Suppose the microscopic spaces at successive sizes embed
isometrically into fixed middle and auxiliary Hilbert spaces, extending
operators by zero. Suppose $B\to B^\circ$ in norm and each $J_{p,\ell}$
is uniformly bounded and converges on matrix elements of a dense set
of product test vectors to $J^\circ_{p,\ell}$. Then $D_w,D_1$ can
be made arbitrarily small for all sufficiently large $N$.

**Proof.** First take finite-rank $Q_p$ with ranges spanned by test
vectors from dense subsets of the individual legs, approximating
$B^\circ$ in norm. Equivalently extend matrix convergence by boundedness
and use arbitrary finite-rank projections. At fixed projections every
compressed matrix has fixed finite dimension and converges in norm.
Apply (2), taking the projection error to zero last.

**⟨1⟩QED.** Steps 1–2 establish the local normalization. Steps 3–5 give
the finite bound and convergence in the output. The same proof works
for any fixed finite list of words by using common maxima and minima.
For moving comparisons or growing $n$ use (3) itself and check vanishing
of its right side. Relative error requires a lower bound for the
absolute value of the reference scalar.

## Scope of the test

At a given end pair only one cyclic trace is needed per matrix entry,
irrespective of the genus elsewhere. It is essential to test the mixed
entries and the single-copy tensor in the same gauges. The estimate
tolerates slowly converging errors there even if $L_w$ is very small.
A residual specified only in unstructured Hilbert distance pays the
first term of (3). One can include residual columns in the exact
factorization and test their tails instead. The identity factorization
usually makes the *scaled* operator norms grow. It gives no automatic
criterion for quantum critical ground states.
