# P6-GAP · Can a uniformly gapped spin vacuum realize a nontrivial thermal table?

**Inputs.** Finite spin rings with unit pure states and three consecutive
arcs $A,B,C$ whose lengths **all** tend to infinity along any common
size sequence. Split $C$ into three consecutive blocks $U,V,W$ with
lengths tending to infinity. $W$ without an argument will denote this
last block. Use [P6-FIVE](five.md), the [replica](../../glossary.md#replica)
convention and [R1](../replicas.md). Consider either of the following
sets of hypotheses.

* **State.** Each of the five block entropies is at most $s<\infty$ in
  nats, independent of size. For each of the six pairs $(F,G)$ of
  P6-FIVE (7) require
  $$
  \sup_{\|X_F\|,\|Y_G\|\le1}
  |\langle X_F Y_G\rangle-\langle X_F\rangle\langle Y_G\rangle|
  \longrightarrow0.                                             \tag{9}
  $$
  The supremum includes operators on the whole indicated blocks.
* **Interaction.** A uniform bound on the site dimensions and Hamiltonians
  $H_N=\sum_Z h_Z$ with self-adjoint local terms, each supported in at most
  $R+1$ consecutive sites and $\sup_{N,i}\sum_{Z\ni i}\|h_Z\|\le J$
  for fixed $R\ge1,J>0$. The states are their unique ground lines with
  unscaled gaps at least $\gamma>0$. No translation invariance, commuting
  local terms or frustration freeness. Use the open-chain area law of
  [Hastings, theorem (2)–(4)](https://arxiv.org/pdf/0705.2024#page=1).
  For the clustering method see
  [Nachtergaele and Sims, §§3.1–3.2](https://arxiv.org/pdf/math-ph/0506030#page=5).
  We give the needed large-region estimate directly.

**Output.** The interaction hypotheses imply the state hypotheses for
a uniform $s$. Under either, every subsequence has a further subsequence
with the following **simultaneous** limiting raw table for three probability
lists $p^{AB},p^{BC},p^{CA}$, finite or countable. For each fixed replica
word $g=(g_A,g_B,g_C)$,
$$
  W_N(g)\ \longrightarrow\
  \prod_{JK\in\{AB,BC,CA\}}\ \
  \prod_{\sigma\in\mathrm{Cycles}(g_J^{-1}g_K)}
           \sum_i(p_i^{JK})^{|\sigma|}.                            \tag{10}
$$
In particular on the **original** sequence
$$
 \liminf_N W_{4,N}\ge e^{-5s},\qquad
 \forall m\ge1:\quad W_{4m,N}/W_{4,N}^m
       =\operatorname{Tr}\Omega_N^m\longrightarrow1.                \tag{11}
$$
The second moment alone rules out any thermal target with more than
one state. No quantitative speed for (10)–(11) or growing order is
claimed. The proof does not identify a gapless theory from a violation.

**⟨1⟩1.** The interaction assumptions imply a uniform entropy bound on
any contiguous block.

**Proof.** Fold the ring about the midpoint of the chosen block and its
opposite point. Order the layers by increasing distance from that
midpoint along the ring. A layer consists of one or two original sites.
The chosen block is a prefix and adjacent original sites have layer
indices differing by at most one. Group successive layers in lots of
$R+1$ starting from the first layer, keeping a possibly short last lot.
Every original interaction now meets at most two consecutive lots,
and the sum of norms incident to one lot is at most $2(R+1)J$.
Absorb single-lot terms into neighbouring bonds. If desired pad all
lots to the same fixed dimension with extra spins pinned by decoupled
on-site penalties of gap one. Ground uniqueness and a gap of at least
$\min(\gamma,1)$ persist. Apply the stated open-chain area theorem at
the last complete lot of the prefix. The remaining at most $2(R+1)$
sites increase its entropy by at most a constant by subadditivity.
An empty prefix of complete lots needs only this latter bound.

**⟨1⟩2.** Under the interaction hypotheses, (9) holds even for two
arbitrarily long intervals whose separation tends to infinity.

> **⟨2⟩1.** For $X,Y$ contractions on disjoint $F,G$ with $F$ an
> interval, at graph distance $d>0$, write $X(t)=e^{itH_N}Xe^{-itH_N}$.
> Then
> $$
> \|[X(t),Y]\|\le C e^{-d}(e^{v|t|}-1),
> \qquad v=2(R+1)Je^R,\quad C=4/(1-e^{-1}).
> $$
>
> **Proof.** Fix $Y$ and let $c(F,t)$ be the supremum of the commutator
> norm over $X$ on $F$. Differentiation for fixed $X$ and Jacobi give
> $$
> c(F,t)\le c(F,0)+2\!\!\sum_{Z\cap F\ne\varnothing}\!\!
> \|h_Z\|\int_0^{|t|}c(Z,\operatorname{sgn}(t)u)\,du .
> $$
> Indeed the commutator with the time-evolved sum of terms initially
> meeting $F$ generates a norm-preserving homogeneous evolution. The
> inhomogeneous terms contain $[h_Z(t),Y]$. Iterate to chains of $j$
> intersecting supports ending on $G$, with coefficient
> $2(2|t|)^j/j!$ times the product of the norms. The residual tends
> to zero at fixed size and time by $c\le2$ and the factorial.
> For a first site $i$ in $F$ on the first support the total weight
> at length $j$ is at most $J((R+1)J)^{j-1}$. A contributing chain
> satisfies $\operatorname{dist}(i,G)\le jR$. Insert the upper factor
> $e^{jR-\operatorname{dist}(i,G)}$ and sum first in $j$, then over
> $i$. A shortest path to $G$ exits at one of the two ends of $F$,
> hence $\sum_{i\in F}e^{-\operatorname{dist}(i,G)}
> \le2e^{-d}/(1-e^{-1})$. This removes any growth with the length of $F$.
>
> **⟨2⟩2.** The gap converts this into a bound on the connected expectation.
>
> **Proof.** Expand $f(t)=\langle[X(t),Y]\rangle$ in frequencies
> $e^{it\nu}$. Its total coefficient variation is at most two by
> Cauchy–Schwarz over the energy projections. The vacuum terms cancel,
> all remaining $|\nu|\ge\gamma$, and the negative-frequency sum equals
> $\langle XY\rangle-\langle X\rangle\langle Y\rangle$. Replace its
> indicator by
> $$
> \frac12-\frac1\pi\int_0^\infty e^{-\alpha t^2}
>                    \frac{\sin(t\nu)}{t}\,dt
>       =\frac12\operatorname{erfc}\!\left(\frac{\nu}{2\sqrt\alpha}\right).
> $$
> Differentiate the Gaussian integral to verify the identity.
> The replacement costs at most $e^{-\gamma^2/(4\alpha)}$ by the
> Gaussian tail bound. The constant term gives zero since $f(0)=0$.
> The integral on $[0,T]$ is bounded by
> $C e^{-d}(e^{vT}-1)/\pi$ using ⟨2⟩1 for
> $(f(t)-f(-t))/(2i)$ and $(e^{vt}-1)/t\le ve^{vt}$.
> The rest is at most $e^{-\alpha T^2}/(\pi\alpha T^2)$ using
> $|f|\le2$. Put $T=d/(2v)$ and $\alpha=\gamma/(2T)$.
>
> **⟨2⟩QED.** The three bounds in ⟨2⟩2 tend to zero uniformly in both
> contractions. Each pair of (7) has diverging separation.

**⟨1⟩3.** Under the state hypotheses every subsequence has a further
subsequence with a pure norm limit in five fixed separable factors,
after single-block isometries.

**Proof.** Diagonalize each of the five marginal densities in decreasing
order and embed those bases in $\ell^2$. Eigenvalues beyond rank $D$
are at most $1/(D+1)$, hence their total mass is at most
$s/\log(D+1)$ by entropy. The squared norm outside the first $D$
coordinates in each of the five factors together is at most
$5s/\log(D+1)$ by the union bound. Take a diagonal subsequence using
finite-dimensional compactness at each $D$. The tails imply norm
convergence to a unit vector. Each limiting marginal still has entropy
at most $s$ by convergence of the diagonal entries and Fatou's lemma.
No continuity of entropy with growing dimension has been used.

**⟨1⟩4.** This vector has exactly the three independent pairs of
P6-FIVE on grouping the last three blocks.

**Proof.** For every fixed pair of bounded operators on the limiting
blocks, pull them back by the chosen isometries. These are admissible
in (9) after rescaling. Norm convergence passes all the expectations to
the limit. Product matrix units determine a density, so the six
reductions are products. Apply P6-FIVE, with the finite entropies
from ⟨1⟩3.

**⟨1⟩5.** The limiting table is (10).

**Proof.** For a fixed $n$, replacing one unit vector by another
changes the permutation coefficient by at most $2n$ times the vector
norm difference, by telescoping. Arc isometries intertwine the replicated
actions. For an independent pair in Schmidt bases, indices coincide
along each relative permutation cycle and contribute the corresponding
power sum of its Schmidt weights. The local pure factors contribute one.
Multiply over the pairs in ⟨1⟩4.

**⟨1⟩6.** On each such further subsequence the base limit is
$P^{AB}_4 P^{BC}_4 (P^{CA}_2)^2$, where $P^{JK}_a=\sum_i(p^{JK}_i)^a$.
The long rectangle limit is its $m$th power.

**Proof.** For [rectangle](../../glossary.md#rectangle) the first
relative permutation has $m$ cycles of length four. The second advances
the second slot by one with shifts of zero sum over the four positions,
also giving $m$ four-cycles. The third advances by two with cancelling
opposite shifts, giving $2m$ two-cycles. Apply (10). For each pair
$\log P_a^{JK}\ge -(a-1)S(p^{JK})$ by Jensen. By ⟨1⟩4, writing $s_{JK}=S(p^{JK})$, we have
$3s_{AB}+3s_{BC}+2s_{CA}=S_A+2S_B+S_C$. This is at most $5s$
by ⟨1⟩3, purity and $S_C=S_{AB}\le S_A+S_B$. The asserted base
bound follows. If $S_C\le s$ independently, the exponent improves
to $-4s$.

**⟨1⟩QED.** Steps ⟨1⟩1–2 supply the state conditions and ⟨1⟩3–6 the
subsequential result and positive lower bound. Every subsequence has
a further subsequence with the same limiting ratio one, proving (11)
on the original sequence. R1 supplies the finite identity in (11).
If the target heat density has at least two positive eigenvalues, its
purity is strictly below one.

## Scope of the obstruction

For the interaction class, a nontrivial limiting second moment thus
forces loss of uniform gap or uniqueness. If the lines remain unique
and the moment converges below one, the gaps must tend to zero, since
a subsequence bounded below would still give (11). Fixed positive arc
fractions suffice. Single-site clustering without (9) is not used as
a substitute for the block test. A fusion space with shared boundary
labels is not a spin tensor product without a separate construction.
