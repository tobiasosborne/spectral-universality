# P2-N · Does a gap in dimensions stabilize primary counts?

**Inputs.** Use the [P2-modes](../../glossary.md#p2-modes) representation
class with a [P2-trace](../../glossary.md#p2-trace) and an actual unitary
action. Import [P2-V](virasoro.md). For the positive certificate suppose
a finite cutoff $E$ has a complete list of joint blocks of dimensions
$\Delta_j\le E$ with exact integral spins and total **joint** counts
$G_j$, and enclosures for each $\Delta_j,c_L,c_R$. The enclosures
may be correlated. The supplied cutoff decision and grouping of
coincident levels are part of the input. All claims concern true
parameters inside these enclosures. There is no microscopic limit here.

**Output.** A finite test using only ranks and interval exclusions
certifies primary counts through $E$. Without control of null relations,
even a uniform positive separation of distinct total dimensions, fixed
charges, uniformly bounded positive-time heats and an exact list of
spin counts per level do not suffice with arbitrarily small nonzero
dimension errors. This obstruction already occurs for $c_L=c_R=1$
with a simple vacuum in the unitary representation class.

**⟨1⟩1.** The following procedure, if successful, certifies every
claimed count.

**Proof.** Order blocks by distinct total dimensions, with ties known
or ordered by the enclosures when disjoint. Process from below. For
each earlier primary block $i$ and $(a,b)\in\mathbb Z_{\ge0}^2$ with
$1\le a+b\le E$, determine whether
$$
 \Delta_i+a+b\le E
$$
by the enclosures, or use supplied inclusion information. For an
included shift require exact ranks of both Gram matrices at the
possible top weights $((\Delta_i+s_i)/2,(\Delta_i-s_i)/2)$ and
charges, constant on the allowed set. Such a rank $k$ is certified
by a nonvanishing $k$-minor and vanishing of every $(k+1)$-minor
there, using the empty minor for rank zero. Exact parameter equations
can enforce the vanishings. If either rank is zero discard the shift.
Otherwise an actual descendant must occur. Require exactly one target
block whose spin is $s_i+a-b$ and whose dimension enclosure intersects
that of $\Delta_i+a+b$. Require the target to be ordered strictly
after $i$. Charge its multiplicity by the product of the two ranks
and the already determined number of primaries at $i$. Subtract all
incoming charges from $G_j$ at each block $j$. Under the input action
the true shift always has a target when the rank product is positive.
Thus unique matching is correct even when neighbouring nonmatching
intervals alone could not prove an equality. By induction the result
is (1) of P2-V. Ambiguous tests can be left undecided. This is a
sufficient certification rule on realized data.

**⟨1⟩2.** There is a continuously parametrized unitary chiral family
with ground weight $u\ge0$, charge one and partition-number dimensions
at all integral grades.

**Proof.** On the polynomial Fock space use creation operators
$a_{-n}$ given by multiplication by $x_n$ and
$a_n=n\partial_{x_n}$ for $n>0$. Orthogonal monomials have squared
norms $\prod_n n^{k_n} k_n!$ at occupancies $k_n$. Set
$a_0=\sqrt{2u}$ and
$$
 L_j=\tfrac12\sum_{n\in\mathbb Z}:a_{j-n}a_n: ,
$$
moving negative indices to the left. The sums are finite on each
polynomial. One has $L_j^*=L_{-j}$ on this domain,
$L_0=u+\sum_{n>0} n x_n\partial_{x_n}$, and
$[L_j,a_n]=-n a_{j+n}$ by the oscillator relations. In particular
the constant is highest and the grade counts are partitions.
The construction is in the oscillator convention of
[P2-Gra](../../glossary.md#p2-gra), §8.

**⟨1⟩3.** The central term in ⟨1⟩2 is $(j^3-j)/12$.

**Proof.** By the Jacobi identity
$[L_j,L_k]-(j-k)L_{j+k}$ commutes with every $a_n$. Such a map on
polynomials is scalar, since it takes the constant to a joint kernel
of all derivatives and commutes with multiplications. Grading forces
zero unless $k=-j$. For $j>0$, apply the commutator to the unit constant
and take its expectation. The squared norm of
$$
 L_{-j}1=\sqrt{2u}\,x_j+\tfrac12\sum_{n=1}^{j-1}x_n x_{j-n}
$$
is $2uj+\tfrac12\sum_{n=1}^{j-1}n(j-n)$, including the doubled
factorial when $2n=j$. Subtract $2ju$ and sum to get the claimed
central term. Antisymmetry handles negative $j$.

**⟨1⟩4.** There is a jump in the number of primaries at grade two
without a jump in the grade counts.

**Proof.** The level-one Gram entry is $2u$. At grade two in the
order $(L_{-2},L_{-1}^2)$ the Gram matrix at charge one is
$$
 \begin{pmatrix}4u+1/2&6u\\6u&4u(2u+1)\end{pmatrix},
 \qquad \det=2u(4u-1)^2 .
$$
This follows by commuting modes, also [P2-Gra](../../glossary.md#p2-gra)
(4.4a). For $u>0$ the single grade-one state descends from the top.
The two grade-two states include a one-dimensional primary complement
at $u=1/4$ and none at nearby different $u$.

**⟨1⟩5.** The jump persists for the full bosonic trace class claimed
in the output.

**Proof.** Write $F_u$ for ⟨1⟩2 and form the orthogonal sum
$$
 (F_0\otimes\bar F_0)\ \oplus\ (F_u\otimes\bar F_u),
 \qquad |u-1/4|<1/40.
$$
Only the first summand has a vacuum. The dimension levels are
$\mathbb Z_{\ge0}$ and $2u+\mathbb Z_{\ge0}$, always separated by at
least $9/20$. Within each summand the spins are grade differences,
so the spin counts per level are independent of $u$. At each fixed
$y>0$ the unshifted heat is bounded by
$2\prod_{n\ge1}(1-e^{-2\pi y n})^{-2}<\infty$ uniformly in $u$.
All finite collections of normalized torus readouts converge as
$u\to1/4$, even locally uniformly for real twists and positive heights
at fixed index, by the oscillator formula. At spin two and dimension
$2u+2$ only grade $(2,0)$ of the second summand contributes. Step
⟨1⟩4 gives a different simultaneous primary count at the central
parameter than at every nearby different parameter.

**⟨1⟩QED.** Step ⟨1⟩1 supplies a finite conditional certificate.
Steps ⟨1⟩2–5 show why a level gap cannot replace knowledge of
Gram ranks. For instance $E=11/4$ keeps the affected level strictly
inside the window with a uniform gap to the cutoff.

## Scope

The counterexample is a unitary graded representation. No local CFT,
modular turn or microscopic vacuum realization is asserted for this
direct sum. The discontinuity concerns primary multiplicities, while
the observed joint spectra move continuously.
