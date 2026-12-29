# P8-RAW · Which sizes and precisions suffice for a normalized overlap?

[Register](../../dag.md#p8-raw) · [Interface](INTERFACE.md)

**Inputs.** In [the replica convention](../../glossary.md#replica) a
query $q$ at an admissible size $N$ asks for one quadrature of a word on
$n_q$ copies. Use the [sign experiment](../../glossary.md#p8-readout).
Shots use fresh preparations and have the indicated conditional law
given the past. No coherent access to the preparation map is assumed.
For a finite nonempty list at a common size put
$$
 D=W_4,\qquad A_q=W(q),\qquad R_q=A_q/D^{m_q},\qquad
 |R_q|\le L_q,\quad |R_q-Y_q|\le b_q(N),\quad 0<w(N)\le D\le1.
$$
Here $m_q\ge1$ is integral, $Y_q$ is the target, and $w,L_q,b_q$
are supplied deterministic bounds. Use only a single real quadrature
when the scalar is known real. For rectangles $n_q=4m_q$ and
$L_q=1$ by [R1](../replicas.md). No rate or value of $Y_q$ follows
from R1. For a known exact divisor one can omit its measurement.

**Output.** For $0<\alpha\le1/4$ and requested errors $e_q>b_q(N)$,
steps 1–3 give simultaneous confidence at least $1-\alpha$, raw bits,
maximum copies, preparation and site costs. Steps 4–6 give matching
minimax bounds up to absolute factors for a single real query in a
specified additive bias model, including adaptive size selection. Step
7 treats a noisy denominator separately. All logarithms are natural
unless a base is displayed.

**⟨1⟩1.** With $J$ scalar quadratures in the list including one common
real denominator, to enclose each true raw quadrature within $t_j>0$
of its recorded estimate it suffices to take
$$
 k_j=\left\lceil 8t_j^{-2}\log(2J/\alpha)\right\rceil
$$
shots and round the empirical mean with error $\le t_j/2$. One may
take $\max(0,\lceil\log_2(2/t_j)\rceil)$ fractional bits.

**Proof.** The controlled permutation on a superposition of applying
the identity and the permutation gives control density matrix with
off-diagonal entries $\bar W/2,W/2$. Measuring Pauli $X$ or $Y$ gives
the stated real or imaginary mean. This is the interferometer in
[P8-EK, Fig. 1 and (1)](../../glossary.md#p8-ek) with the bra-to-ket
permutation fixed to give $W$. For a sign $S$, the second derivative
of $\log\mathbb E e^{uS}$ is a tilted variance $\le1$. Taylor's
formula and exponential Markov in both directions give
$\Pr(|\bar S-\mathbb E S|>s)\le2e^{-k_js^2/2}$. Take $s=t_j/2$ and
sum failure probabilities. With exact integer counts and no rounding
one may replace 8 by 2.

**⟨1⟩2.** Write $r_q=e_q-b_q(N)$, $w=w(N)$. Allow total complex
numerator errors $u_q$ and real denominator error $v$, chosen so that
$$
 u_q/w^{m_q}+L_q[(1+v/w)^{m_q}-1]\le r_q.                 \tag{1}
$$
For example take $u_q=r_q w^{m_q}/2$ and
$v=w\min_q\{\min(1,r_q/(4L_q))/m_q\}$, interpreting division by zero
here as infinity. Use $t_j=u_q/2$ per complex component or $u_q$ for
a real numerator, and $t_D=v$.

**Proof.** Project the denominator estimate onto $[w,1]$, calling
it $\widehat D$. Then $|D/\widehat D-1|\le v/w$. In
$\widehat A_q/\widehat D^{m_q}-R_q$ bound the numerator error at fixed
$\widehat D$, then use the binomial theorem on $R_q$ times the change
of scale. This gives (1). For $0\le x\le1$, $e^x-1\le2x$, proving
the allocation. Add $b_q(N)$ by the triangle inequality. If calibration
and arithmetic require a separate budget, reduce $r_q$ by that budget
before (1). Every bound is additive, including at a zero.

**⟨1⟩3.** Simultaneous copies, preparations and total sites prepared are
$\max_j n_j$, $\sum_j n_j k_j$ and $N\sum_j n_j k_j$, respectively,
with $n_D=4$. For different sizes repeat the construction with a
denominator per size and one union bound over all quadratures.

**Proof.** Each shot consumes one replica block. One running counter per
quadrature takes $\lceil\log_2(k_j+1)\rceil$ bits plus loop control.
The empirical means are rational. With $B$ bits bounding the lengths
of their numerators, denominators and the rational endpoints used for
clipping, exact ratios need $O((m_q+1)B)$ bits per component and
$O((m_q+1)^2B^2\log(2m_q))$ bit operations by binary powering and
school arithmetic, besides the streaming counts. This charges no
state-synthesis or gate costs.

**⟨1⟩4.** For two sign oracles with conditional means $\mu_j,\nu_j$
on a countable menu (including sizes) and independent fresh draws, an
adaptive, almost surely terminating procedure distinguishing them with
both errors at most $\alpha$ satisfies
$$
 \sum_j\mathbb E_\mu K_j\,\frac{(\mu_j-\nu_j)^2}{1-\nu_j^2}
 \ \ge\ h_\alpha=(1-2\alpha)\log((1-\alpha)/\alpha).             \tag{2}
$$
Here $K_j$ counts draws. Equal means contribute zero, even at deterministic
signs. A nontrivial singular comparison has infinite per-draw bound.

**Proof.** For a finite time horizon, condition successively on the past.
The algorithm uses identical action kernels under both laws, so the
expected log likelihood ratio adds the per-action binary relative
entropies. The log-sum inequality bounds this below by the binary
relative entropy of any decision event. Use the event of having stopped
by the horizon and selected the first law. Let the horizon increase.
The count sums increase, the event probabilities converge and binary
relative entropy is lower semicontinuous. Its minimum for probabilities
$\ge1-\alpha$ and $\le\alpha$ is $h_\alpha$ by differentiation.
Finally $\log x\le x-1$ gives the displayed upper bound on one sign's
relative entropy. This proves the version needed here of the finite-arm
change of measure in [P8-KCG, Lemma 1](../../glossary.md#p8-kcg).

**⟨1⟩5.** Consider now a single real output $\theta\in[-1/2,1/2]$
with known positive scale $w_N^m\le1$. At each allowed integer size
$N$ a sign has mean $w_N^m(\theta+\xi_N)$, with arbitrary fixed
$|\xi_N|\le b_N$ subject to a valid mean. Each shot costs $c_N\ge1$.
For accuracy $0<e<1/2$ and failure $\le\alpha$ uniformly, put
$$
 I(e)=\sup_N\frac{w_N^{2m}(e-b_N)_+^2}{c_N}.
$$
The worst-case expected cost is at least $3h_\alpha/(16 I(e))$ and,
for $I(e)>0$, at most $[4\log(2/\alpha)+2]/I(e)$ using a size with
score at least $I(e)/2$. For zero score no finite worst-case expected
cost suffices. A deterministic raw oracle with adversarial errors
$\le t_N$ permits recovery from a single size if
$b_N+t_N/w_N^m\le e$. It cannot give uniform accuracy $e$ even using
all sizes if $\inf_N(b_N+t_N/w_N^m)>e$.

**Proof.** For the upper bound divide an exact sign average at that
size by its scale. Use step 1 with statistical tolerance
$w_N^m(e-b_N)$ and $J=1$, charging at most one extra shot. For the
lower bound take $\theta=\pm(e+\delta)$ for any
$0<\delta<1/2-e$ and cancel $\min(b_N,e+\delta)$ toward zero in
each oracle. Accuracy $e$ distinguishes signs. In (2) the numerator
is $4w_N^{2m}(e+\delta-b_N)_+^2$, the denominator at least $3/4$.
Divide by cost and take the supremum. As $\delta\downarrow0$ the scores
converge uniformly since $w_N^{2m}/c_N\le1$. This proves the bounds.
For deterministic errors the same pair can return zero everywhere
under the strict impossibility condition. The positive assertion is
the triangle inequality. The borderline infimum need not be attained.

**⟨1⟩6.** If $w_N=aN^{-\gamma}$, $b_N=B N^{-\beta}$ and
$c_N=c_* N^\lambda$ with $0<a\le1$, $B,\beta>0$, $c_*\ge1$ and
$\gamma,\lambda\ge0$, let $k=(2m\gamma+\lambda)/\beta$. For $k>0$
the continuous optimum has
$$
 b_N=e\,k/(k+2),\qquad
 I_{\rm cont}(e)=\frac{a^{2m}}{c_*}(e/B)^k e^2
       \frac{4 k^k}{(k+2)^{k+2}}.                             \tag{3}
$$
Use the nearest admissible predecessor and successor of that size,
including a boundary if constrained. For $k=0$ take the largest available
size or approach the supremum along unbounded sizes.

**Proof.** On $0<x=b_N/e<1$ the score is proportional to
$x^k(1-x)^2$. Differentiation gives unimodality and (3). A size budget
with $b_N\ge e$ everywhere has zero score by step 5. Thus the raw
preparation penalty can grow with the moment order even when all
normalized errors have the same polynomial size law. The powers in
(3) are hypotheses, independent of the fit in the dated note.

**⟨1⟩7.** At a single size a separate denominator readout can itself
cost order $m^2/(w^2e^2)$ at fixed confidence, for $0<w\le1/4$,
$m\ge1$ and $0<e\le1/32$, even with a noiseless numerator. This is a
scalar ratio model with independently variable denominator and bound
$L=1$.

**Proof.** Hold the numerator at $w^m$. Take denominators $w$ and
$w(1+8e/m)$. Both are below $1/2$. The ratio change is at least
$8e/(1+8e)>2e$ by Bernoulli's inequality. Apply (2) to denominator
observations only, and use (1) for the corresponding upper order.

**⟨1⟩QED.** Steps 1–3 establish the simultaneous estimate and costs.
Steps 4–7 establish the stated scalar lower and upper bounds. The
models of steps 5 and 7 allow more independent variations than a
specific spin chain. They give no lower bound for coherent algorithms,
a direct normalized oracle, additional words, or a smaller physical
class without a realizing pair. A list bound need not be optimal in
the number of different queries.
