# P8-COUNT · Which poles are forced by finitely many noisy moments?

[Register](../../dag.md#p8-count) · [Interface](INTERFACE.md)

**Inputs.** Use a [spectral box](../../glossary.md#p8-box) of order
$M\ge1$. Its nonempty feasibility is a hypothesis, or a confidence
event to be supplied by a measurement model. Order the eigenvalues
$p_j$ decreasingly with repeats, padding by zeros. Write $s_k=\sum_j p_j^k$,
$|s_k-y_k|\le\epsilon_k$ for $1\le k\le M$. In the trace-one case
take $y_1=1,\epsilon_1=0$. Fix a rational floor $0<a<1$, $R=1/a$.
A possible extra input is $\sum_j p_j^\sigma\le H_\sigma$ for one or
more $0<\sigma\le1$. Always use $H_1=1$ as an upper bound. An empty
tail beyond a known rank $M$ is also admissible. Use the product
and series convention of [S1, steps 1 and 5](../spectrum.md) and
[P5-FRED, (3.4)](../../glossary.md#p5-fred). The proof below derives
the needed estimates directly. It assumes no lattice limit.

**Output.** A polynomial of degree $M$ with an explicit truncation and
noise certificate gives exact integer counts for **every** feasible
spectrum at each successful threshold. For any requested
$0<\eta<1$, (4) below suffices uniformly to enclose all ordered
$\max(a,p_j)$ in intervals of length $\eta$, including coincident
levels. Only positivity, trace and the optional stated bounds enter.
Steps 6–7 give dimension and degeneracy certificates in the
[circle](../../glossary.md#circle) convention. No isolated fitted
pole is assumed physical.

**⟨1⟩1.** Set $d_0=1$ and compute
$$
 d_n=\frac1n\sum_{k=1}^n(-1)^{k-1}y_k d_{n-k},\qquad
 P(x)=\sum_{n=0}^M(-1)^n d_n x^{M-n}.                         \tag{1}
$$
With $D(z)=\prod_j(1+zp_j)$ and $S=\sum_{k=1}^M\epsilon_k R^k/k$,
for $|x|\ge a$ one has
$$
 |x^{-M}P(x)-D(-1/x)|\le E_M=T_M+e^R(e^S-1).                 \tag{2}
$$
One may use $T_M=e^R R^{M+1}/(M+1)!$, zero at known rank $\le M$,
or any smaller certified upper bound for
$\sum_{n>M}[z^n]D(z) R^n$. In particular use the tail of
$\sum_{n\ge0}R^n(H_\sigma^n/n!)^{1/\sigma}$ where available.
A common rational upper bound for (2) when $S\le1$ is
$3^{\lceil R\rceil}(R^{M+1}/(M+1)!+2S)$.

**Proof.** The product converges locally uniformly by summability.
Its coefficients $e_n$ are nonnegative elementary symmetric functions,
with $e_n\le1/n!$. Subadditivity of the $\sigma$ power on nonnegative
numbers gives $e_n^\sigma\le H_\sigma^n/n!$. The ratio of consecutive
terms in the latter tail bound is $R(H_\sigma/(n+1))^{1/\sigma}$,
so a first omitted term times a geometric factor often suffices.
Formally modulo $z^{M+1}$, $\sum d_nz^n$ is $D$ times the exponential
of $\sum_{k\le M}(-1)^{k-1}(y_k-s_k)z^k/k$ by logarithmic
differentiation. Taking absolute coefficients weighted by $R^n$ gives
the error $e^R(e^S-1)$ through degree $M$. Bound the remaining true
coefficients separately. Use $e^S-1\le2S$ for $S\le1$.

**⟨1⟩2.** For $a\le t\le1$ let $\Gamma_t$ denote the positively
oriented boundary of $[t,2]+i[-1,1]$. Accept the cut if
$$
 |P(x)|^2>\widehat E^2|x|^{2M}\qquad(x\in \Gamma_t),                \tag{3}
$$
where $\widehat E\ge E_M$ is the chosen bound, allowing the refined
version in step 1. The winding number of $P(\Gamma_t)$ about zero then
equals $\#\{j:p_j>t\}$ for every feasible spectrum. None has $p_j=t$.

**Proof.** The straight homotopy from $P(x)$ to $x^M D(-1/x)$ has
no boundary zero by (2)–(3). Both functions are holomorphic inside
and near the closed rectangle. The second has just the indicated zeros
there, with multiplicities, since the nonzero product tail converges
absolutely off its factors' zeros. Apply the argument principle.
Differences of accepted counts therefore certify spectral windows.
The change of variable gives poles $-1/p_j$ of the logarithmic
derivative in [the determinant convention](../../glossary.md#pole).

**⟨1⟩3.** Write $K=\lceil 2/a\rceil$. For the uniform bound assume
each interval $[t-h,t+h]$, $a\le t\le1$, contains at most $r$ entries
$p_j\ge a/2$, counting repetitions, with $0<h\le1$ and $1\le r\le K$.
The default $h=1,r=K$ needs no prior. If $0<\delta\le\min(h,a/2)$
and the distance from $t$ to every $p_j\ge a/2$ exceeds $\delta$,
then on $\Gamma_t$,
$$
 |D(-1/x)|\ \ge\ e^{-2/a} h^K\delta^r .
$$

**Proof.** On $x=t+iy$ each factor has modulus at least
$\min(1,|t-p_j|/t)$ by comparing the squared distances. The product
over $p_j<a/2$ is at least $\exp(-2\sum p_j/a)$ by
$\log(1-u)\ge-2u$ for $0\le u\le1/2$. Of at most $K$ remaining
factors at most $r$ require the local bound $\delta$, and the others
are at least $h$. On the right edge use $p_j/2\le1/2$ and the same
estimate. On either horizontal edge
$\log|x-p_j|-\log|x|\ge-p_j$ by integration along a line at
distance one from the real axis. These also give the stated bound.

**⟨1⟩4.** For $\delta=\min(h,a/2,\eta/(12K))$ it suffices to have
$$
 2\widehat E < e^{-2/a}h^K\delta^r .                           \tag{4}
$$
There is an algorithm using at most
$K(K+1)\lceil\log(1/\eta)/\log(3/2)\rceil$ tests (3)
to enclose all clipped entries as claimed.

**Proof.** For rank $1\le j\le K$ maintain a bracket for
$\max(a,p_j)$, starting with $[a,1]$. When its length exceeds
$\eta$, test $K+1$ equally spaced cuts including the endpoints
of its middle third. Their spacing exceeds $2\delta$. At most $K$
are within $\delta$ of any heavy eigenvalue of the true spectrum.
At a remaining cut step 3 and (2),(4) force (3). Use **any** passing
cut. The count from step 2 is at least $j$ exactly when the clipped
entry is above the cut. Keep that side, with the cut as an endpoint.
The new length is at most $2/3$ of the old one. Higher ranks
clip to $a$ automatically. In the absence of (4), a failed search
can report an unresolved bracket without compromising any accepted
count.

**⟨1⟩5.** The certificates are effective on rational data even without
a uniform bound. Rational upper bounds may be used on the left of (4)
and rational lower bounds on the right, e.g. $3^{-\lceil2/a\rceil}$
in place of $e^{-2/a}$. For fixed $a,h,r,\eta$, the sufficient
condition holds eventually as $M\to\infty$ with
$\sum_{k\le M}\epsilon_k R^k/k\to0$, taking the bounds of step 1.

**Proof.** Parametrize each edge affinely over $[0,1]$. Condition
(3) is strict positivity of a univariate rational polynomial and can
be decided by endpoint signs and real-root counting. Winding can
likewise be found by signed crossings of a generic ray. The factorial
tail tends to zero at fixed $R$. These statements give a joint error
requirement, without exchanging any physical limits.

**⟨1⟩6.** In the trace-one thermal specialization let $p_1$ be the
vacuum weight, assume $p_1\ge v>0$ and choose a dimension cutoff
$E\ge0$, $q=e^{-2\pi E}$. Take $a<qv$ and $\eta<qv-a$.
For each returned interval $[l_j,u_j]$, entries with $l_j>a$
are genuine, and satisfy
$$
 \frac1{2\pi}\log(l_1/u_j)\le\Delta_j^{\rm ord}
 \le\frac1{2\pi}\log(u_1/l_j).
$$
Here $\Delta_j^{\rm ord}$ counts repetitions. Each bracket has width
at most $\eta/(\pi a)$. All levels $\Delta_j^{\rm ord}\le E$ occur
in these brackets. Discard entries with $u_j<q l_1$ and include those
with $l_j\ge q u_1$. Any remaining cutoff ambiguity disappears under
$|p_j-q p_1|>(1+q)\eta$ for genuine candidates. For the known vacuum
one uses $\Delta=0$ directly.

**Proof.** The ratio of any two ordered weights cancels the scale
in [circle](../../glossary.md#circle). Use monotonicity and the log
derivative bound $1/a$ on $[a,1]$. A clipped entry with $l_j=a$
has $p_j\le a+\eta<qv$. A candidate difference $p_j-qp_1$ varies
over an interval of length at most $(1+q)\eta$. The lower bound
$v$ can itself be taken as any positive lower bound on $s_2$ since
$\sum p_j^2\le p_1\sum p_j$. If the dimension cutoff is exactly
occupied the gap assertion is inapplicable.

**⟨1⟩7.** Conditioned on a certified minimum distinct weight gap
$g>2\eta$ among the included entries, connected components of their
overlapping closed intervals give exact multiplicities. Without this
hypothesis one obtains counts with multiplicity in the windows and
enclosures for the ordered levels, which may remain clustered.

**Proof.** Equal entries share a point in all their intervals.
Two intervals meeting would force the corresponding weights to
differ by at most $2\eta$. The gap excludes such a meeting for
distinct included entries. One may also apply the same test to
dimension brackets with the corresponding width bound.

**⟨1⟩QED.** Steps 1–2 certify the counts, steps 3–5 give uniform
resources, and steps 6–7 establish the stated spectral interpretation.
All assertions hold simultaneously on a **single** spectral box.
The count test does not certify that the box is realizable by a CFT.
If the box describes a finite spin density alone the conclusions
concern its own spectrum. Transferring them to a continuum needs a
finite-size error for each requested moment.
