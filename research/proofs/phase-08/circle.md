# P8-CIRCLE · What finite experiment certifies the oriented spectrum through a cutoff?

[Register](../../dag.md#p8-circle) · [Interface](INTERFACE.md)

**Inputs.** Let the target have the ordinary [circle](../../glossary.md#circle)
and [P2-trace](../../glossary.md#p2-trace) conventions, $c\ge0$,
simple vacuum, integral spin $s=h-\bar h$, and the scalar modular turn
$Z(iy)=Z(i/y)$ at all $y>0$. Use oriented
[P2-sample](../../glossary.md#p2-sample) data under a fixed
physical calibration. In particular assume identification of
the rectangles with $s_m=\operatorname{Tr}\omega^m$, of the rotated
square ratio $R_*$ with $1/Z(i)$, and of the skew grids with the
values of [P8-SPIN](spin.md). See [P3-HECKE](../phase-03/hecke.md)
(3),(6) for the corresponding **conditional** lift argument.
The measurement input for each finite list is a valid joint box
of the requested accuracy. Alternatively provide an effective
size selection rule yielding the biases and positive divisor floors
of [P8-RAW](raw.md) at the tolerances specified below, with the
ability to repeat independent shots. The size rule can be word
dependent. Fixed-word convergence without a rate does not supply it.

Fix $E>\zeta>0$. All dimensions are $\le E-\zeta$ or
$\ge E+\zeta$. Distinct included dimensions differ by at least
$\delta>0$. Supply positive lower bounds $p_1\ge v$ and
$R_*\ge u$, or establish them in an initial measurement.
For a uniform bound take $v,u,\delta,\zeta$ fixed. For asymptotic
orders below the cutoff and all these bounds stay fixed.
Take accuracy $0<\varepsilon<1$ and failure budget
$0<\alpha\le1/4$. Arithmetic involving elementary functions uses
outward enclosures and strict slack. Numerical prior constants must
be effective to compute the bounds.

**Output.** A finite list of three-arc words with a joint certificate
for $c$, all included $\Delta,h,\bar h$ to absolute error
$\varepsilon$, exact signed spins and multiplicities of all joint
levels, including descendants. The full primary-count certificate
additionally requires the rank and assignment test of
[P2-N](../phase-02/null-walls.md) step 1 with an actual unitary
Virasoro pair. The algorithm also bounds $Z(i)$ and the thermal
entropy. Steps 2–5 specify copy, precision, preparation and site
budgets. The improved maximum-order bound in step 6 uses modular
heat, without a degeneracy exponent. There is no matching lower
bound here for the class of local modular CFTs.

**⟨1⟩1.** The following bounds hold, with $A_0>0$ any upper bound
on $\pi c/6$ and $U=1/u$:
$$
 \begin{aligned}
 p_1 &= e^{\pi c/6}R_* ,\qquad R_*\le p_1\le1,\\
 c&=(6/\pi)\log(p_1/R_*),\qquad
 -\operatorname{Tr}\omega\log\omega=\log Z(i)=-\log R_* ,\\
 \sum_j p_j^t &\le U\exp(A_0/t),\qquad 0<t\le1.              \tag{1}
 \end{aligned}
$$
In particular one may take $A_0\ge\log(1/u)$ positive.

**Proof.** The calibration and vacuum energy give the first line.
By [P2-R](../phase-02/rectangles.md) step 6 the modular turn forces
the mean shifted cylinder energy to vanish. Taking the expectation
of $-\log\omega$ proves the entropy identity. The heat sum is
$Z(i/t)/Z(i)^t$ by the turn. The unshifted heat at $1/t$ is at
most the unshifted heat at one. Thus
$Z(i/t)\le Z(i)\exp((\pi c/6)(1/t-1))$, and $Z(i)\ge1$.
This proves (1). In particular $u$ can itself serve as $v$.
One can also take $v$ from a positive lower bound on $s_2$
by P8-COUNT step 6. With successively shrinking boxes and summable
confidence allocations, strict positivity of $R_*$ eventually gives
a positive lower endpoint on the simultaneous success event.

**⟨1⟩2.** Set $q_-=e^{-2\pi(E-\zeta)}$ and
$q_+=e^{-2\pi(E+\zeta)}$. Use P8-COUNT at floor $vq_-/2$ to find
an interval $[l_1,u_1]\subset[v,1]$ for $p_1$ of width
$\le v(q_- -q_+)/4$. This costs a fixed finite list independent
of $\varepsilon$. Then all included weights are $\ge b$ and all
excluded ones $\le b-g$, with distinct included weights separated
by at least $g$, for example with
$$
 b=l_1 q_-,\qquad
 g=\min\{b/4,\ v(q_- -q_+)/2,\ v q_-(1-e^{-2\pi\delta})\}.
                                                               \tag{2}
$$

**Proof.** The largest weight is above the pilot floor, so clipping
it below cannot change it. Intersect its bracket with $[v,1]$.
Inclusion implies $p_j\ge p_1q_-$, exclusion $p_j\le p_1q_+$.
The difference $l_1q_--u_1q_+$ is at least
$3v(q_- -q_+)/4$. A distinct adjacent pair of included weights
has ratio at most $e^{-2\pi\delta}$ in decreasing-size order.
This proves (2). For rational parameters in later tests decrease
$b$ slightly and then $g$ if needed, retaining at least half the
displayed positive lower bounds and the exclusions.

**⟨1⟩3.** Use [P8-SEP](separated.md) (1) with these $b,g$ and
$$
 \eta\le\min\{g/32,\ b\varepsilon/16,\ v\varepsilon/16\}.
$$
Intersect weight estimates with $[b,1]$ by projection. Estimate $R_*$
to error $\le u\varepsilon/16$, projecting onto $[u,1]$.
The total levels, exact grouped multiplicities and central charge
are certified to the claimed accuracy. For the spin step it is
enough to use the **fixed** tolerance obtained by putting
$\varepsilon=1$ in the bound on $\eta$.

**Proof.** The log of a number in $[b,1]$ has derivative at most
$1/b$ and the vacuum and calibrator have the corresponding lower
bounds $v,u$ (also project the vacuum to $[v,1]$). Use
$\Delta_j=(2\pi)^{-1}\log(p_1/p_j)$ and (1). The two relative
log errors for $c$ cost at most $12\varepsilon/(16\pi)$.
The dimension cost is at most $\varepsilon/(16\pi)$.
An enclosure for $Z(i)$ is obtained by reciprocating the positive
calibrator interval and one for the thermal entropy by taking
minus its log. The reserve in the bounds permits outward rounding.

**⟨1⟩4.** Use windows of half-width $g/4$ at the coarse estimates
in step 3. Use endpoints above 1 only as trivial zero upper counts.
The remaining endpoints are at least $b-g/4$ and at distance
$\ge g/8$ from every weight. Hence a finite **fixed** $M_s$ in
P8-SPIN step 2 suffices. Use either denominator design of P8-SPIN,
e.g. the first $D$ with $\sum_{d\le D}\varphi(d)>2\lfloor E\rfloor$.
At height $k$ a lower bound for the grid's zero-angle reference is
$$
 U_{d,0,k}=s_k R_*^{(d^2-1)k}
     \ \ge\ v^k u^{(d^2-1)k}.                                 \tag{3}
$$

**Proof.** The endpoint estimates follow from (2) and step 3.
Apply (1)–(2) of P8-SPIN with (3), taking each reference
error below half its lower bound. This gives explicit strictly
positive input tolerances since there are finitely many cuts and
grids. The count method recovers the spin vector of every level.
Now divide each $\Delta\pm s$ by two for the weights. If
$E<1$ the angular step can be omitted. When primary counts
are sought, P2-N step 1 applies to the resulting joint boxes
under its additional rank and assignment hypotheses. Its counterexample
explains why the present dimension gap alone cannot justify that step.

**⟨1⟩5.** Let $M_p,M_f$ denote the largest rectangular orders
in the pilot and final (including coarse) passes. A simultaneous-copy
cap is
$$
 4\max\{2,M_p,M_f,D^2 M_s\}.                                 \tag{4}
$$
For each finite stage choose the moment and grid errors by the
strict inequalities of steps 2–4 and the calibration tolerance
of step 3. It suffices that each deterministic bias use at most
one third of its tolerance. After arithmetic allowances, apply
P8-RAW (1) and steps 1–3 there for each list, charging each
quadrature separately and its denominator once per size.

**Proof.** P3-HECKE (6) uses eight copies for $R_*$. The rectangles
use $4m$, and the spin word count is at most
$M_s D(D+1)/2$ beyond the rectangles. The ideal normalized grid
values have modulus at most one by (3) and the trace inequality,
as do the rectangular and calibrator values. Therefore $1+$ the bias
bound is a valid $L_q$ in P8-RAW. The inverse tolerances in the
determinant tests can be found by first making the power-series tail
smaller than half the desired determinant bound, then using
$S\le1$ and $2e^{1/a}S$ from P8-COUNT step 1 for the noise.
With $k_j$ shots on $n_j$ copies at size $N_j$ the costs are
$\max N_j,\sum_j n_j k_j,\sum_j n_j k_j N_j$ for maximum sites,
preparations and prepared sites. A union bound over stages, with
conditional failure allowances summing to $\alpha$, works for
stages chosen using earlier observations. To impose hard caps one
can precompute worst-case positive margins from $u,v,\zeta,\delta$
and stop with a failure flag if an earlier box violates the
promises. No estimated threshold at a later stage is selected by
testing unaccounted errors on its own data.

**⟨1⟩6.** Under the modular heat bound, for fixed positive $A_0$
and $L=\log(1/\varepsilon)$ large, it suffices to take
$$
 M_f=\left\lceil
 \frac{4A_0 L}{(\log L)^2}
 \left(1+\frac{4\log\log L+C_0}{\log L}\right)
 \right\rceil                                                \tag{5}
$$
in the fine rectangular pass for a sufficiently large fixed $C_0$.
A common rectangular absolute precision with
$\log(1/e)=L+O(L/(\log L)^2)$ suffices. If (1) of
[P8-COST](cost.md) holds also for the other finitely many words
with the same exponents (using the corresponding complex bias
and divisor bounds), one can achieve
$$
 \log N\le (L+O(L/(\log L)^2))/\lambda,\qquad
 \log T\le (8\gamma A_0/\lambda+o(1))L^2/(\log L)^2             \tag{6}
$$
for maximum sites and total preparations at fixed confidence.

**Proof.** For $n$ sufficiently large put $\sigma=2A_0/\log n$.
The heat bound in (1) and P8-COUNT step 1 give
$$
 \log e_n \le
 \frac{n\log U+nA_0/\sigma-\log n!}{\sigma}
 \le-\frac{n(\log n)^2}{4A_0}
          +\frac{(1+\log U)n\log n}{2A_0},
$$
where $e_n$ here denotes the exact elementary symmetric coefficient.
The radius $1/(b-4\rho)$ in P8-SEP stays bounded. As in P8-LOW
steps 1–2, summing the decreasing majorant gives an exponent
$-M(\log M)^2/(4A_0)+O(M\log M)$ and (5) makes the tail
$o(\varepsilon M^{-D'})$ for any fixed $D'$ by taking $C_0$ large.
P8-SEP step 6 now uses $e$ a sufficiently small fixed multiple
of $\varepsilon b^{M_f} M_f^{-D'}$ for a fixed sufficiently large
$D'$. The pilot, coarse multiplicity and grid stages have bounded
orders. The fine calibrator has order two and needs error proportional
to $\varepsilon$. Use the construction of P8-COST step 1 with common
size above the bias threshold, rounding up by a bounded amount on
the size progression there. Its estimate (3) yields (6).

**⟨1⟩QED.** Steps 1–5 give the conditional finite experiment and
step 6 supplies the modular rates. The entropy in (1) belongs to the
continuum thermal law. Finite-size entropies need separate tail
control even when the moments converge. No product of fields is
determined here by a torus trace.
