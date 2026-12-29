# P8-SPIN · How many copies resolve signed spins at a fixed cutoff?

[Register](../../dag.md#p8-spin) · [Interface](INTERFACE.md)

**Inputs.** Use the ordinary integral-spin [P2-trace](../../glossary.md#p2-trace)
with zero momentum shift, $h,\bar h\ge0$, simple vacuum and
$Z_\square=Z(i)>0$. Every state has a total weight
$p_j=e^{-2\pi(\Delta_j-c/12)}/Z_\square$ and an integer spin
$s(j)=h_j-\bar h_j$. Supply a certified total-spectrum grouping
through $E\ge0$ (including descendants) with exact multiplicities
$g_\alpha$ and disjoint windows isolating the distinct weights.
The endpoints needed for counts below are positive rationals avoiding
all weights, and the grouping is exhaustive through the cutoff. For a
window at the top use zero as the count above 1 without a cut.
[P8-COUNT](count.md) with a gap or [P8-SEP](separated.md) can
provide such data. Put $S=\lfloor E\rfloor$. For $S=0$ every
requested spin is zero. Otherwise fix a positive integer $D$ and
take the denominators $1\le d\le D$ (submenus specified below).

For $1\le k\le M$, $0\le b<d$, require complex enclosures of the
[P2-sample](../../glossary.md#p2-sample) data
$$
 U_{d,b,k}=Z(b/d+ik)/Z_\square^{d^2 k}
$$
including a positive zero-twist reference per pair $(d,k)$.
[P3-TORUS](../phase-03/torus.md) steps 4 and 6 give the word at
$a=dk$ on $4d^2 k$ copies. The trace identification, orientation,
frame and finite-size errors are separate inputs. One can instead
supply enclosures of the ratios used in step 1. Also supply the total
rectangular moments $s_k$ in [P8-box](../../glossary.md#p8-box).
All enclosures are simultaneous, including arithmetic errors.

**Output.** Steps 1–3 give a finite certificate for all
$g_{\alpha,s}$ through $E$. Even an unrestricted high-energy tail
is allowed. The number of additional grid words is at most
$M D(D+1)/2$, with no more than $4D^2 M$ copies at once.
Set $\varphi(1)=1$ and
$$
 B_D=\sum_{d\le D}\varphi(d),\qquad
 L_D=\operatorname{lcm}(1,\ldots,D).
$$
For unrestricted level totals the optimal maximum denominator for
exact angular separation is the first $D$ with $B_D>2S$.
For totals at most $G$ one can instead stop at $L_D>2(1+S)^G$,
using only the largest powers of the primes up to $D$.
The necessary condition $L_D>2S$ is sufficient for $G=1$.
Thus for **fixed** $G$ the optimal denominator is of order
$\log(S+1)$, versus $\sqrt S$ for unrestricted totals. Step 5
gives the precise scope of these copy lower bounds. The stable
decoder uses integer residues without exponential separation losses
from a single twist.

**⟨1⟩1.** With flags $0\le l<d$, define
$$
 T_{d,l,k}=\frac{s_k}{d}\sum_{b=0}^{d-1}
            e^{-2\pi i bl/d}\frac{U_{d,b,k}}{U_{d,0,k}}
          = \sum_{j:\,s(j)\equiv l\bmod d}p_j^k.                \tag{1}
$$
For one $(d,k)$ let the respective centre errors be
$\epsilon_k$ on $s_k$ and $u_b$ on $U_{d,b,k}$, and write hats
for centres. For $\widehat U_0\ne0$, one may use the common radius
$$
 \epsilon_k+\frac{|\widehat s_k|}{d}
    \sum_{b=1}^{d-1}\frac{u_b+u_0}{|\widehat U_0|}
       + e_{\rm arith}                                        \tag{2}
$$
on the real estimates of all $T_{d,l,k}$ at that pair. The last
term is a certified error on evaluating the finite expression.

**Proof.** The common power of $Z_\square$ cancels. Multiplying
by $s_k=Z(ik)/Z_\square^k$ and using finite character orthogonality
gives (1). Each true ratio has modulus at most one by the trace
triangle inequality. Its error is at most
$(u_b+u_0)/|\widehat U_0|$ by subtracting at the estimated denominator.
The ratio at $b=0$ is exactly one. Use the true ratios on the moment
error and the estimated moment on the ratio errors. Projection onto
the real part cannot enlarge the bound. This also explains why no
absolute square calibration or prior $c$ is needed for this step.
Use [P8-RAW](raw.md) for a raw sign protocol with the required bias
bounds. A valid bound $L_q$ there may be obtained from the positive
reference and the bias, or from the raw modulus and divisor floor.

**⟨1⟩2.** For each $(d,l)$ apply [P8-WIND](wind.md) at the window
endpoints to the box (1)–(2). Differences of accepted counts give
exact integers
$$
 N_{\alpha,d,l}=\sum_{s\equiv l\bmod d}g_{\alpha,s}.            \tag{3}
$$
This works with a finite $M$ and sufficiently small positive errors
for every fixed finite list of isolated windows.

**Proof.** Each residue spectrum is a sublist of the actual one,
with trace at most one. Its **first** power sum is part of the
transform and need not equal one. No state outside the window
contributes to the count difference. In particular high-energy
angular aliases in (1) cause no residual rounding error after the
spectral count. For an explicit uniform choice take a common floor
$a>0$ at or below all tested endpoints, $K=\lceil2/a\rceil$, and
a lower bound $\delta\le\min(1,a/2)$ on their distances to every
weight. With strict slack, $2D_*<e^{-2/a}\delta^K$ suffices for
each transformed box, by P8-COUNT step 3 with $h=1,r=K$ and
P8-WIND step 2. First choose $M$ for the factorial remainder and
then the finite errors for the strictly positive remaining budget.
Without numerical $\delta$, each accepted test is still valid.
No simultaneous physical limit over $k$ or $d$ was taken.

**⟨1⟩3.** For a given level, restrict columns to $s=-S,\ldots,S$.
If $B_D>2S$ the integer linear system (3) has full column rank.
If $L_D>2(1+S)^G$ and $g_\alpha\le G$, the multiset is recovered
by its elementary symmetric functions modulo prime powers.

**Proof.** For the first assertion multiply a Laurent polynomial
in the kernel by $z^S$. The result vanishes at every root of
unity of order $\le D$ by applying each discrete Fourier transform
to the residue sums. There are $B_D$ distinct roots, exceeding its
degree. Use rational linear elimination. For the second assertion
the monic polynomial $\prod_s(x-s)^{g_{\alpha,s}}$ is known modulo
each selected prime power $d$ by taking
$\prod_{l=0}^{d-1}(x-l)^{N_{\alpha,d,l}}$ there. Combine its
coefficients modulo $L_D$ by the Chinese remainder theorem. The
absolute coefficient sum is at most $(1+S)^G$, so the signed
representatives are unique. Extract its integer roots with repetitions.
For $G=1$ use the representative of the spin itself in $[-S,S]$.
This procedure does not choose a matching of residue labels across
different moduli. It recovers that matching as an unordered multiset.

**⟨1⟩4.** These conditions give the claimed denominator orders.
The integer decoding after (3) costs polynomial bit work in
$D,S,\log(1+\max g_\alpha)$ per level for the first method.
For the second method it is polynomial in $D,G,\log(S+1)$.

**Proof.** Trivially $B_D\le D(D+1)/2$. At least $D^2/4$ ordered
pairs of integers from 1 to $D$ are coprime, since the noncoprime
count is at most $D^2\sum_{j\ge2}j^{-2}\le3D^2/4$. Counting the
lower triangle gives $B_D\ge D^2/8$. Also
$2^{D-1}\le L_D\le4^{2D}$. Indeed the integral of
$x^k(1-x)^{D-1-k}$ on $[0,1]$ is
$1/(D\binom{D-1}{k})$ by integration by parts. Its denominator
divides $L_D$ by expansion. Use the largest binomial coefficient.
For the other direction $L_{2m}/L_m$ divides $\binom{2m}{m}$
by the prime valuations of the factorials. Each new prime power
in $(m,2m]$ contributes one to the binomial valuation. Double
from one to the next power of two.

The first matrix has $O(D^2)$ rows of zeros and ones. Reduced
elimination entries are ratios of minors with polynomial bit sizes.
For the second, trial division through $D$ suffices and
$\log L_D=O(D)$. Polynomial products, modular inverses and lifting
are polynomial in the indicated sizes. To extract roots, bisect the
integer search range at half-integer cuts. Count distinct real roots
above a cut $t$ by
$(S(1;f)+S(x-t;f))/2$ in P8-WIND step 3 for the lifted polynomial
$f$, whose roots are known integral. Recurse only into occupied
ranges. There are $O(G\log(S+1))$ nodes, and divide out each
integer root repeatedly. The arithmetic bound follows as in
P8-WIND step 5. All these counts exclude the cost of obtaining the
original enclosures.

**⟨1⟩5.** The angular lower bounds hold even with exact pure-level
amplitudes and all heights for the prescribed denominators. For
all square Hermite samples restricted to height $y\ge Y$ for a
fixed integer $Y\ge1$, the optimal maximum **index** for this
pure-level separation problem is $Y D_{\min}^2$, where $D_{\min}$
is the optimal maximal denominator for that class with all grids
through it. This statement concerns $S\ge1$, with the total known
and the angular class requiring at least one nontrivial denominator.

**Proof.** [P2-A](../phase-02/angles.md) step 3 gives precisely the
degree condition for unrestricted totals. Explicitly
$\prod_{d\le D}\Phi_d(z)$ has degree $B_D$, is integral, vanishes at
one and gives two distinct vectors of equal total from its positive
and negative coefficients after the shift if $B_D\le2S$.
For any $G\ge1$, $L_D\le2S$ leaves spins $-S,-S+L_D$ indistinguishable
at every such angle. Place the ambiguous level at dimension $S$,
keep all other levels and the vacuum identical, and use P2-A step 4.
The resulting spectra satisfy the abstract spin trace convention,
without requiring modular invariance. A Hermite sample of index $m$
and height $y$ has $m=d^2y$ for a period denominator $d$ divisible
by the reduced angular denominator. If the index is below
$Y D_{\min}^2$ the revealed angles therefore cannot separate.
At height $Y$ the full distinguishing grids are available at that
index cap, proving equality for isolated angular values. Additional
heights used to isolate the levels cost separately as in steps 1–2.
Allowing smaller heights, different markings or modular relations
changes this menu. No matching lower bound for all such probes is
implied.

**⟨1⟩6.** For the full distinguishing grids at an isolated level of
known total, the minimum pairwise distance of the complex angular
data in maximum norm lies in $[\sqrt2,2]$ whenever two different
spin choices are allowed with a common padding to the given total.

**Proof.** Some grid has nonzero integer residue difference with
zero sum, hence squared Euclidean norm at least two. The mean square
of its unnormalized Fourier transform is that norm squared.
The upper bound follows by moving a single occurrence between
two spins. Consequently maximum absolute error below $1/\sqrt2$
suffices for nearest-vector uniqueness at the pure angular stage.
The simple decoder can instead round each Fourier residue if its
absolute error is strictly below $1/2$. This noise statement
precedes thermal mixing and raw normalization.

**⟨1⟩QED.** Steps 1–4 certify the finite inverse. Steps 5–6
give aliasing and noise bounds for the stated angular model.
Repeated levels retain their **joint** counts. The weights
$(h,\bar h)=((\Delta+s)/2,(\Delta-s)/2)$ inherit half the dimension
error after the spin decision. Primary counts additionally need
the hypotheses of [P2-N](../phase-02/null-walls.md). No field basis
has been reconstructed.
