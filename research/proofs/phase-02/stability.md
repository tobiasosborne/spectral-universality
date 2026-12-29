# P2-STABLE · Is sparse oriented inversion continuous with a computable modulus?

**Inputs.** Take the ordinary integral-spin [P2-trace](../../glossary.md#p2-trace)
with $\lambda=0$, $\kappa\ge0$, allowing repeated vacua. Use
[P2-S](sparse.md) (1) with $m_j>y_j>1$ and mixed real projection
$\operatorname{Re}+\operatorname{Im}$ throughout. A finite initial
segment may be discarded to get the strict inequalities. For the
algorithm the triples are given by a computable sequence of rational
numbers and integers, and we take $\beta>0$ rational with
$\log Z_\square\le\beta$. Step ⟨1⟩1 obtains such a bound from any
one measured sample with certified nonzero magnitude. The only other
result import is [P2-F](finite.md) (1) for the obstruction.

Use [P2-distance](../../glossary.md#p2-distance). Put
$\xi=2\pi\kappa$, $b=\log Z_\square$, and sort the unshifted
weights $w_{s,k}=e^{-2\pi\Delta}$ decreasingly, with repetitions
and zero padding **separately at each integer spin**. The error
metric is the largest of the errors in $\xi$, $b$, and all the
$w_{s,k}$, with supremum over $s,k$. This metric permits levels to
split and coalesce.

**Output.** For every rational accuracy $\epsilon>0$ there is an
algorithm returning a finite prefix length $n$ and a positive
rational tolerance $\delta$. Any two spectra satisfying the bound
and agreeing with the same prefix measurements to absolute error
$\delta$ have distance $<\epsilon$. It also gives outer enclosures
from such measurements. No separation of levels or smaller-time
heat bound is required. No useful running time is claimed. Without
a bound or a nonzero reference the inverse is not uniformly continuous,
even on ordinary one-boson theories of fixed central charge.

**⟨1⟩1.** A positive lower bound $l$ on the magnitude of the true
mixed readout $u_j$ gives
$$
 b\le\frac{\log(\sqrt2/l)}{m_j-y_j}.
 \tag{1}
$$

**Proof.** Write $c_{j,s}=\cos(2\pi x_j s)+\sin(2\pi x_j s)$. Then
$$
 u_j=e^{\xi y_j-bm_j}\sum_{s,k}c_{j,s}w_{s,k}^{y_j}.
 \tag{2}
$$
Since $w_{s,k}\le1$, $\sum w_{s,k}=e^{b-\xi}$ and
$0\le\xi\le b$, the absolute value is at most
$\sqrt2 e^{-b(m_j-y_j)}$. This proves (1). P2-S ⟨1⟩2 ensures a
nonzero tail for each exact spectrum. With arbitrarily refinable
measurements, test the first $n$ samples to error $2^{-n}$ for
successively larger $n$ until an interval excludes zero.

**⟨1⟩2.** There is a compact enlarged space on which (2) is continuous
at every supplied index. Use
$$
 \begin{gathered}
 0\le\xi\le b\le\beta,\qquad
 1=w_{0,1},\qquad 0\le w_{s,k+1}\le w_{s,k}\le e^{-2\pi|s|},\\
 \sum_{s,k} w_{s,k}\le e^{b-\xi}.
 \tag{3}
 \end{gathered}
$$

**Proof.** The inequality allows missing mass, without requiring that
$b$ is the logarithm of the actual heat trace in the larger space.
All constraints are closed under coordinate limits, by finite partial
sums. Take an integer $C\ge e^\beta$ and use
$$
 w_{s,k}\le\min(C/k,e^{-2\pi|s|}).
$$
Thus any coordinatewise convergent subsequence converges in the
supremum metric, by uniform smallness outside a finite box. Diagonal
extraction gives compactness. Outside $|s|\le n,\ 1\le k\le C2^n$
the weights are at most $2^{-n}$ for $n\ge1$. The omitted part of
(2) is bounded by
$$
 \sqrt2\,C\,2^{-n(y_j-1)} .
 \tag{4}
$$
Here the exponential prefactor is at most one. Finite truncation
and (4) prove continuity at each fixed $j$, including at lists
with zero entries.

**⟨1⟩3.** Even on (3) the complete sampled sequence is injective.

**Proof.** Each positive entry gives a finite dimension and the
summability at time one suffices for the tail estimate of P2-S
⟨1⟩1 with $t=1$. The top is still a nonempty spin-zero block.
P2-S ⟨1⟩2 recovers $b,\xi$ from the leading asymptotic, independently
of equality in the last constraint of (3). Its ⟨1⟩3–5 recover the
individual entries by subtraction and Taylor extraction. The proof
requires no convergence at heights below one. This is why allowing
a deficit maintains both compactness and injectivity.

**⟨1⟩4.** For a rational $\epsilon>0$ the following finite-stage
search is sound.

**Proof.** At stage $n$ keep $\xi,b$ and the box of entries in
⟨1⟩2. Cover the corresponding finite rectangle by closed rational
boxes of side at most $h_n=2^{-4n}$, using $[0,\beta]$ for the
two scalar coordinates and $[0,1]$ for entries. Impose (3) on
the retained indices, truncating only the sum, together with the
individual bound $C/k$. Discard boxes on which any constraint
is impossible by interval comparison. Enclose (2) on every remaining
box for $j\le n$, adding (4) in both directions. Use outward rational
intervals. Each elementary endpoint evaluation may be enclosed to
absolute error at most $h_n$ before the finite sums and products.
This is computable by rational arithmetic, bisection for positive
rational powers including endpoint zero, and series bounds for
exponentials, sine, cosine and $\pi$.

For each pair of boxes, including equal boxes, use the largest
distance of coordinate endpoints and $2^{-n}$ as an upper bound
on their possible full distance. If that bound is at least
$\epsilon$, require some $j\le n$ for which the two output intervals
are separated by more than $2\cdot 2^{-n}$. If every required pair
passes, return $n,\delta=2^{-n}$. Otherwise increase $n$.
Every feasible spectrum survives, and any two agreeing within
$\delta$ of the same readings cannot be in a separated pair.
Keeping the boxes compatible with the measured intervals therefore
gives outer enclosures, including the omitted-entry bound from
⟨1⟩2.

**⟨1⟩5.** The search terminates.

**Proof.** If it failed forever, choose a failing pair at each stage.
Take their centres padded by zeros. By compact coordinate intervals
there is a subsequence on which both centres converge coordinatewise.
They satisfy the individual tail bounds up to $O(h_n)$ since their
boxes passed the comparisons. Thus convergence holds in the error
metric and the two limits have distance at least $\epsilon$.
The order and scalar constraints pass to the limits. Every fixed
partial sum satisfies (3) there, since even the errors in the whole
finite sum are $O((2n+1)C2^n h_n)=o(1)$. Both limits belong to (3).

For each fixed $j$, the output intervals converge to the respective
limit readings. To see this, on $[0,1]$ the derivative of $w^{y_j}$
is bounded by $y_j$. The widths in the finite sum therefore cost
$O_j((2n+1)C2^n h_n)$, the scalar factor is smooth on a fixed compact
rectangle, and (4) tends to zero. The same small-tail argument for
the centres uses their bounded sums and their individual bounds up
to $O(h_n)$. Hence the two limit readings coincide for each fixed
$j$, contradicting ⟨1⟩3. No effective rate for the asymptotic
conditions on the sequence was used.

**⟨1⟩6.** The metric yields a dimension and signed-cluster
certificate through any fixed cutoff $E$.

**Proof.** A level of dimension at most $E$ has weight at least
$p=e^{-2\pi E}$. If $\epsilon<p(1-e^{-2\pi h})$ for $h>0$, the
entry of equal spin and rank in the other list is positive and
differs in dimension by less than $h$ by taking logarithms.
The same is true with the lists interchanged. Supplied gaps to
the cutoff and between distinct dimensions, larger than $2h$ in
each list in the relevant enlarged window, therefore force exact
multiplicity matching through the cutoff. Without a separation
hypothesis this guarantees matching of the individual repeated
entries at the stated accuracy, allowing unresolved clusters.

**⟨1⟩7.** Uniform inversion fails on the unbounded class in absolute
sample norm even if the full infinite sequence is available.

**Proof.** Use P2-F with one compact boson at radii $R$ and $2R$
for positive integers $R\to\infty$. The square trace tends to
infinity in each case by counting momentum labels $|p|\le R$,
zero winding and no oscillators. Since $m_j-y_j\to\infty$
and each difference is positive, their infimum is strictly
positive. Thus (1)'s upper estimate drives both entire measurement
sequences uniformly to zero. In the spin-zero list at rank $2R+1$
the dimensions are respectively $1/2$ and $1/8$ for large $R$,
by counting the vacuum and pure momenta $1\le|p|\le R$.
Oscillators and winding modes start above these cutoffs.
The weight distance is at least $e^{-\pi/4}-e^{-\pi}>0$.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give an effective uniform inverse on
each bounded class and an a posteriori bound from the observations.
Steps ⟨1⟩6–7 explain the metric and the need for the scale control.

## Scope

The tolerance is for the normalized real projections **after** the
lattice limit, or for simultaneous error radii against those limits.
An actual copy or system-size cost needs the corresponding raw and
finite-size estimates. The finite search proves termination on an
exactly specified model. It does not certify that an arbitrary sequence
of spins is in that model, or that null ranks are stable.
