# P1-UNIFORM · What uniformity follows without a growing-word estimate?

[Register](../../dag.md#p1-uniform) · Proposed

**Inputs.** Let $R_N(L)=W_N(L)/W_4^m$ for all index-$m$ sublattices
of the marked square in [P3-periods](../../glossary.md#p3-periods).
Use [P2-T](../phase-02/rows.md) (2) and
[R1](../replicas.md). Suppose the pointwise conclusions (1)–(2)
of [P1-THERM](thermal.md) hold. In fact for the first assertion it
suffices to know all the rectangular limits and to have a limit
$R(L)$ for each fixed skew word. Write
$T_{N,k}=\operatorname{Tr}\Omega_N^k$, $T_k=\operatorname{Tr}\omega^k$,
$p=\|\omega\|$ and $p_N=\|\Omega_N\|$. Assume the largest thermal
weight is simple, as in [circle](../../glossary.md#circle).
For the relative rectangular assertion no skew limits are needed.
See [P2-R](../phase-02/rectangles.md) for a more general spectral
inversion. Only elementary eigenvalue bounds are used here.

**Output.** For **every** $q>p$,
$$
 \sum_{m\ge1} q^{-m}\!\sum_{[\mathbb Z[i]:L]=m}
                   |R_N(L)-R(L)|\longrightarrow0 .                \tag{1}
$$
In a nontrivial theory $p<1$, so this includes exponentially weighted
uniform additive convergence, even counting repeated isomorphism
classes. Step 3 gives finite error budgets. For any integers
$M_N\to\infty$ the exact relative criterion is
$$
 \sup_{1\le k\le M_N}\left|T_{N,k}/T_k-1\right|\to0
    \quad\Longleftrightarrow\quad M_N|\log(p_N/p)|\to0 .          \tag{2}
$$
Fixed-word hypotheses alone cannot improve (1) to $q=p$ or force
(2) for *any prescribed* divergent schedule.

**⟨1⟩1.** One has $p_N\to p$ and the second weights are eventually
bounded by a common $r<p$.

**Proof.** Pad spectral lists with zeros. For $k>1$,
$T_{N,k}^{1/(k-1)}\le p_N\le T_{N,k}^{1/k}$ by
$p_N^k\le T_{N,k}\le p_N^{k-1}$. Take limits at fixed $k$
then $k\to\infty$, using the same inequalities for $\omega$.
If $s_N$ and $s$ are the respective second entries, then
$\limsup s_N\le(T_k-p^k)^{1/k}$ for all $k$ since
$s_N^k\le T_{N,k}-p_N^k$. This bound tends to $s<p$ by
$s^k\le T_k-p^k\le s^{k-1}(1-p)$. Use any $r\in(s,p)$.

**⟨1⟩2.** Uniformly in every sublattice at index $m=ad$,

$$
 |R_N(L)|\le p_N^{m-\sqrt m},\qquad |R(L)|\le p^{m-\sqrt m}.
                                                                    \tag{3}
$$

**Proof.** By P2-T the finite absolute value is at most
$\min(T_{N,d}^{a},T_{N,a}^{d})$. Use the larger of $a,d$
as the moment order and the power bound of step 1. The exponent
is $m-\min(a,d)\ge m-\sqrt m$. Take the fixed-word limit.
In particular the bound one holds at **every** finite size
without continuous torus data.

**⟨1⟩3.** Equation (1) holds with a tail estimate using only
one fixed rectangular order.

**Proof.** For $p<1$ choose $p<r_0<\min(q,1)$, and for $p=1$
use $r_0=1$. At sufficiently large $N$, $p_N\le r_0$ by step 1.
For a finite certificate when $p<1$, find a fixed $k>1$ with
$T_k+\delta_k\le r_0^k$ and $|T_{N,k}-T_k|\le\delta_k$.
Such an order exists for sufficiently small error by step 1.
Then both top weights have the required bound. There are
$\sum_{d\mid m}d\le m^2$ sublattices in the Hermite parametrization,
so the total tail for $m>K$ is at most
$$
      2\sum_{m>K}m^2(r_0/q)^m r_0^{-\sqrt m}.                   \tag{4}
$$
This series converges and its tail vanishes by the root test.
For the first $K$ indices sum any finite bounds from P1-THERM
(3), with the corresponding weights. At fixed $K$ convergence
follows directly by the pointwise hypotheses. Now send $K$ to
infinity.

**⟨1⟩4.** Equation (2) holds.

**Proof.** For sufficiently large $N$, $p_N\ge r'>r$ from step 1.
Both lists have
$T_{N,k}=p_N^k(1+\theta_{N,k})$ and $T_k=p^k(1+\theta_k)$
with $0\le\theta_{N,k},\theta_k\le (r/r')^{k-1}/r'$ by summing
the tail probabilities. At $k=M_N$ the correction factor in the
ratio tends to one, proving necessity by taking logarithms.
For sufficiency the leading ratio is within
$\exp(M_N|\log(p_N/p)|)-1$ of one on the whole range.
The corrections are uniformly small above any large fixed order,
and below it use the given finitely many convergences.

**⟨1⟩5.** The two stronger inferences in the output fail in general,
even using only pure spin states with the same fixed-word limits.

**Proof.** Tensor any instance with a ring of ancillary qubits in
$$
 \sqrt{1-\epsilon_N}\,|0\rangle^{\otimes N}
                 +\sqrt{\epsilon_N}\,|1\rangle^{\otimes N},
 \qquad 0<\epsilon_N<1/2,\qquad \epsilon_N\to0 .
$$
Each connected word of degree $n$ on the ancillary ring gives
$(1-\epsilon_N)^n+\epsilon_N^n$ because the spin labels must be
constant on each component. Thus each fixed raw word is multiplied
by a scalar tending to one, and so is each fixed normalized ratio.
By taking roots of its rectangular power sums the ancillary top
weight is
$p_N'=(1+(\epsilon_N/(1-\epsilon_N))^4)^{-1}$.
The new largest rectangular weight is $p_Np_N'$ by factorization.
For large $N$ choose $-\log p_N'$ to be either $1/M_N$ or $3/M_N$
so that $M_N|\log(p_Np_N'/p)|\ge1$. At least one choice works
by the separation, and both are realized by such $\epsilon_N$.
Equation (2) fails for the new sequence. At each such $N$ with
$p_Np_N'<p$, $p^{-k}$ times the rectangular absolute difference
tends to one as $k\to\infty$. If $p_Np_N'>p$ it diverges instead.
So (1) at $q=p$ fails even on the rectangles. This is a fixed-limit
counterexample. It does not preserve independently imposed
quantitative estimates or a prescribed interaction.

**⟨1⟩QED.** Steps 1–3 give the weighted limit and its finite
certificate, step 4 characterizes relative rectangular convergence,
and step 5 proves sharpness. With a family of arc triples, uniform
convergence for each fixed word to the same target implies the
uniform version of (1) by the same suprema and (4). In (2) one
then takes the supremum also over the triples on both sides.
At skew zeros no relative statement follows.
