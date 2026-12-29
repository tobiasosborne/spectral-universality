# P7-X · What does a charged replica lift require?

**Standing.** Proposed. This is a distinction between measurements, independent
of a Hamiltonian. See [X1](../../dag.md#x1), [KR](../../glossary.md#kr) §5.3
and [BC](../../glossary.md#bc) (2.19) for the physical question and the
free-state comparison. Neither formula is imported as a statement about an
interacting reduced state.

**Inputs.** Let $K$ be a positive trace-class contraction on a separable
one-particle Hilbert space, with eigenvalues $\lambda_j$ including
multiplicities. Let $R(K)$ be the [independent occupation
state](../../glossary.md#p7-product). Let $\rho_t$ be positive trace-one
operators on arbitrary separable Hilbert spaces graded by nonnegative integer
charge, commuting with that charge. Use [charge](../../glossary.md#charge),
$0^0=1$, and $t\to\infty$ along any sequence. In charge $q$ order the
positive eigenvalues decreasingly and pad finite lists by zeros. Write
$p_{qj}(t)$ for these values and $p_{qj}$ for those of $R(K)$. Nullspaces
are immaterial. There are no imported result IDs.

**Output.** The following are equivalent.

1. For each fixed integer $n\ge1$ and each $|\zeta|<1$,
   $Z_n(\zeta)\to D_n(\zeta)=\det((I-K)^n+\zeta K^n)$.
2. $\delta_t=\sum_{q,j}|p_{qj}(t)-p_{qj}|\to0$.
3. After graded isometric embeddings into a common space (allowing extra
   nullspaces), the states approach $R(K)$ in trace norm. The embeddings
   may depend on $t$.

Under 2 the error is at most $n\delta_t$ on the closed unit disc. One-copy
counting even supplemented by the parity-weighted second moment need not
imply 1. Even 1 need not identify a quasifree state in the original modes.

**⟨1⟩1.** The comparison state exists, and its charged moments are $D_n$.

**Proof.** Independent Bernoulli occupations have finite expected total
$\sum_j\lambda_j$, hence a finite occupied subset almost surely. The
probabilities $w_S$ of these finite subsets sum to one. In the occupation
basis their $n$th powers give the trace coefficients. Multiplying the
one-mode factors gives $\prod_j[(1-\lambda_j)^n+\zeta\lambda_j^n]$.
For instance truncate by requiring all further modes empty, then remove
that restriction using summability, with the corresponding tail product
tending to one. The factors differ from one by an absolutely summable
sequence locally uniformly in $\zeta$. This is the Fredholm determinant,
since its argument differs from identity by a trace-class operator.

**⟨1⟩2.** Under 1, each fixed charge block has convergence of all positive
integer power sums, including its mass.

**Proof.** On $|\zeta|<1$ the power series are bounded by one. On any
fixed circle of radius strictly between zero and one, integrate against
the appropriate Fourier character and apply dominated convergence.
The resulting coefficient is $\sum_j p_{qj}(t)^n$.

**⟨1⟩3.** For fixed $q$ the ordered coordinates converge individually.

**Proof.** The measures $\sum_j p_{qj}(t)\delta_{p_{qj}(t)}$ on $[0,1]$
converge weakly to their target by ⟨1⟩2 and polynomial approximation.
At any positive threshold $h$ avoiding target atoms, integration of
$1_{\{x>h\}}/x$ gives convergent integer counts. These stabilize.
Thresholds arbitrarily close on the two sides of each positive ordered
value squeeze that coordinate. For a zero target value only upper
thresholds are needed.

**⟨1⟩4.** Statement 1 implies 2, which implies 3 and the error bound.

**Proof.** Use ⟨1⟩3 on a finite set of coordinates carrying arbitrarily
close to unit target mass. Total mass one bounds both remaining tails.
For 3 align eigenvectors on the ordered positive lists, keeping infinitely
many spare null directions in each charge for any unmatched kernels.
Finally $|a^n-b^n|\le n|a-b|$ on $[0,1]$ proves the bound termwise.

**⟨1⟩5.** Statement 3 implies 1.

**Proof.** On the common space telescope the difference of $n$th powers.
All other factors, including $\zeta^N$, have norm at most one for
$|\zeta|\le1$. The trace difference is bounded by $n$ times the trace
distance in the unhalved convention. Apply ⟨1⟩1.

**⟨1⟩6.** The one-copy law constrains only the mass in each charge.

**Proof.** The preceding coefficient argument with $n=1$ sees no other
information. For a stronger example assume that $R(K)$ has a nonzero
one-particle block $B$ and a projection $P$ on that sector with
$PB(I-P)\ne0$. Replace $B$ by $PBP+(I-P)B(I-P)$ and leave all other
blocks fixed. The $n=2,\zeta=-1$ value increases by precisely
$2\|PB(I-P)\|_2^2$, with $\|\cdot\|_2$ Hilbert–Schmidt. The reference
value is $D_2(-1)=D_1(-1)$ by ⟨1⟩1. If $P$ is a position projection
the entire diagonal point process is unchanged. For the weighted Airy
kernel at fixed $\kappa>0$ the block is
$B=\det(I-K)K(I-K)^{-1}$, nonzero and trace class. Indeed $K$ is
dominated by the ordinary Airy contraction and its quadratic form is
strictly smaller on vectors with positive Airy quadratic form, by the
weight at $r>0$. Compactness then gives $\|K\|<1$. Some half-line
position projection works, since otherwise the square-integrable kernel
of $B$ would vanish across every rational cut, hence off the null
diagonal. Here the ordinary contraction follows also from Plancherel,
since the full Airy transform is reflection and a unit-modulus cubic
Fourier multiplier followed by inverse transformation.

**⟨1⟩7.** Adding the one parity test still does not determine the lift.

**Proof.** In any one sector with three distinct strictly positive
eigenvalues, vary that triple along the intersection of its constant-sum
plane and constant-sum-of-squares sphere. The intersection is a circle
and a small open arc stays positive. The sum of cubes varies locally,
since its gradient at three distinct entries is independent of the two
constraint gradients by the Vandermonde determinant. Thus every
second-moment coefficient is unchanged while a third-moment coefficient
changes. This applies to the weighted Airy one-particle block in ⟨1⟩6.
Its rank is infinite, since a finite range for $K$ would contain
$\operatorname{Ai}(\cdot+r)$ for almost every $r>0$ by the positive
Gram integral and separability. Distinct translates are linearly
independent by the [positive-axis Airy asymptotic](../../glossary.md#p7-ai) (successively divide by
the slowest decaying term). Infinite rank and compactness give infinitely
many distinct positive eigenvalues. All these states admit purifications
with a compensating charge by pairing eigenvectors with orthogonal
auxiliary vectors of charge $-q$. This argument imposes no XXZ dynamics.

**⟨1⟩8.** Charged moments are insensitive to some non-Gaussian changes.

**Proof.** For two modes with distinct occupations in $(0,1)$, add a
third with occupation also distinct and in $(0,1)$. Exchange the
eigenvectors of two unequal weights in charge two only. The vacuum
and one-particle blocks are unchanged. Any gauge-invariant quasifree
state with nonzero vacuum weight has its one-particle odds operator
fixed by the ratio of these blocks, and hence all higher blocks fixed
by exterior powers, by diagonalizing the covariance as in ⟨1⟩1.
So the new state fails this property while preserving every charged
moment.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the equivalence and quantitative bound.
Steps ⟨1⟩6–8 give the stated obstructions. Testing the dynamics requires
additional observations or identities controlling coherences.
