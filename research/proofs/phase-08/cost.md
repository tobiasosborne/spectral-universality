# P8-COST · What does rectangular inversion cost in sites and preparations?

[Register](../../dag.md#p8-cost) · [Raw normalization](raw.md) · [Sharp order](lower.md)

**Inputs.** Use the class, target, $r,a,A,\beta,L,F(L)$ and
$n_\pm$ of [P8-LOW](lower.md), including the optional fixed vacuum.
A size is any multiple of three above a fixed $N_{\min}$. At size
$N$ each rectangle of order $m\ge1$ has a real raw value $W_{4m}$,
with $D=W_4$ and
$$
 1\ge D\ge w_N=w_*N^{-\gamma},\qquad
 |W_{4m}/D^m-s_m|\le B N^{-\lambda},\qquad
 0\le W_{4m}/D^m\le1 .                                      \tag{1}
$$
Here $0<w_*\le1$ and $\gamma,B,\lambda>0$ are fixed. These **uniform**
bounds are hypotheses. For the upper design it is enough to have them
only at the selected size through its maximum order. Use either
[P8-readout](../../glossary.md#p8-readout) with both error probabilities
in a two-point comparison bounded by a fixed $0<\alpha\le1/4$, or a
deterministic raw oracle returning each $W_{4m}$ to common absolute
error $\chi$. Only rectangles may be queried, adaptively, with almost
sure termination for statistical protocols.

Two models are distinguished. The first is a scalar oracle satisfying
(1). The second requires every finite table at a size to be given by a
single pure qubit state on equal arcs via [R1](../replicas.md). No
Hamiltonian or smooth variation in size is assumed. For the lower bound
in this second model we impose the sufficient condition in step 6.

**Output.** For uniform clipped weight accuracy $\eta$, consider
separate optimal hard caps $4M_*$ on simultaneous copies and $N_*$
on sites, supremal deterministic raw radius $\chi_*$, minimum
worst-case expected preparations $T_*$ and prepared sites $V_*$
(infima allowed). With
$$
 G(L)=F(L)\left(1+\frac{\beta^2\log\log L+O(1)}{\log L}\right)
$$
where each occurrence may have its own bounded remainder,
$$
 \begin{aligned}
 M_* &=G(L),\\
 \log N_* &=\{rL+\log(1/a)G(L)\}/\lambda,\\
 \log(1/\chi_*) &=(\gamma r/\lambda)L G(L),\\
 \log T_* &=(2\gamma r/\lambda)L G(L),\qquad
 \log V_* =(2\gamma r/\lambda)L G(L).                         \tag{2}
 \end{aligned}
$$
The first two lines apply with noiseless access or with the sign
experiment. One upper design attains the stated asymptotics together.
Step 1 and steps 2–3 give explicit bounds before expanding logarithms.
The lower bounds do not assume that the protocol uses a common size.

**⟨1⟩1.** Put $M=n_+$, $e=c_0\eta^r a^M$ as in P8-LOW step 2.
Take $N_+$ the first admissible size $\ge(2B/e)^{1/\lambda}$.
For small enough $\eta$, common raw radius $\chi=e w_{N_+}^M/8$
suffices. For signs one can take
$$
 T\le 4\sum_{m=1}^M m\,\left\lceil
           8\chi^{-2}\log(2M/\alpha)\right\rceil,\qquad V=N_+T.   \tag{3}
$$

**Proof.** The deterministic bias is at most $e/2$. Apply
[P8-RAW](raw.md) steps 1–3 with $L_q=1$ and project the denominator
as there. At each $m\le M$ the numerator contributes at most $e/8$.
The denominator contributes at most $2M\chi/w_{N_+}\le e/4$ since
$M w_{N_+}^{M-1}\le1$ eventually. The first moment is known.
P8-LOW supplies the stated reconstruction. The factors 4 and $m$
charge each shot of the corresponding word.

**⟨1⟩2.** For the pair from P8-LOW steps 3–6 write $n=n_-$,
$d=n+r$ and let $e_-=C_2 d\eta^r a^n$ be the uniform difference
bound (5) there, for a sufficiently large fixed $C_2$. Put
$$
 N_-=(B/(2e_-))^{1/\lambda},\qquad
 \chi_-=e_- (w_* N_-^{-\gamma})^d.                            \tag{4}
$$
There are two oracles with identical replies in law for every
$N\le N_-$ or $m<d$ and raw means differing by at most $\chi_-$
on the entire menu.

**Proof.** Use $D=w_N$. For $N\le N_-$ give both oracles the first
target's normalized moments. The error is at most $B N^{-\lambda}/2$.
For larger sizes use each oracle's own target moments. By the
moment matching, a discrepancy can occur only for $m\ge d$, where
$w_N^m\le (w_*N_-^{-\gamma})^d$. Step 6 below replaces the common
small-size replies in the spin model.

**⟨1⟩3.** Every successful procedure needs $M_*\ge d$,
$N_*>N_-$ and $\chi_*\le\chi_-/2$. In the sign model
$$
 T_*\ge 4d\,(3/4)h_\alpha\,\chi_-^{-2},\qquad
 V_*\ge N_-\,4d\,(3/4)h_\alpha\,\chi_-^{-2},                  \tag{5}
$$
with $h_\alpha$ from P8-RAW (2).

**Proof.** Below either cap the two laws coincide. With deterministic
raw errors at least half the discrepancy, the oracles can give
identical midpoints. By the disjoint target balls in P8-LOW step 7
this is impossible for success probability $>1/2$ in both cases.
In the statistical experiment every distinguishing shot has mean
of modulus at most $1/2$ for small enough $\eta$, since $w_N\to0$
and $N>N_-$. Apply P8-RAW (2) to the events of recovering the
first target within $\eta$. At least $(3/4)h_\alpha\chi_-^{-2}$
such shots are required in expectation under the first law. Each
uses at least $4d$ copies at more than $N_-$ sites.

**⟨1⟩4.** Steps 1–3 imply (2) in the scalar model.

**Proof.** Both $\log(1/e)$ and $\log(1/e_-)$ equal
$rL+\log(1/a)G(L)$ since $\log n=o(F(L)/\log L)$.
Rounding sizes is negligible. The leading log raw cost is the
product of $\gamma$ times the maximum order with the log size.
All additive terms of size $O(L+F(L)^2)$ are
$O(LF(L)/\log L)$ since $\beta\ge1$. The square in (3),(5)
doubles the log cost, while multiplying by size contributes only
$O(L)$. This proves all expansions.

**⟨1⟩5.** Any finite probability list $p=(p_i)$ is realized as
the nonzero spectrum of the three-arc operator by a pure state,
and its divisor can be set independently to any
$0<D\le D_p=(\sum_i p_i^{1/4})^{-4}$. It suffices that each
arc have Hilbert dimension at least
$\#p\cdot\lceil(D_p/D)^{1/3}\rceil$, where $\#p$ is the list length.

**Proof.** Write $u_i=p_i^{1/4}/\sum_j p_j^{1/4}$. For
$\sum_i\sqrt{u_i}|i,i,i\rangle$ the reduced state on $AC$ is
diagonal with weights $u_i$ at $(i,i)$. The realignment in R1 has
singular values $u_i^2$ apart from zeros. Thus $W_4=\sum u_i^4=D_p$
and the normalized squared singular values are $p_i$. Tensor with
$\sum_j\sqrt{v_j}|j,j,0\rangle$ on auxiliary factors at the same
arcs. Its $C$ support is one-dimensional and its divisor is
$\sum v_j^4$. On a probability simplex of length $k$, the path
from uniform to a point mass realizes every value in $[k^{-3},1]$.
Take $k=\lceil(D_p/D)^{1/3}\rceil$. Realignment tensorizes up to
permutations of paired indices. The nonzero normalized spectrum
is unchanged and the divisor is multiplied by $D/D_p$. Local
isometric embeddings preserve all word values.

**⟨1⟩6.** The pair of step 2 exists in the pure spin model whenever
$N_{\min}$ is sufficiently large, $w_*$ sufficiently small at equality
in the following exponent condition, and
$$
 \begin{cases}
 \gamma\ge\lambda(4-A)/(2A-1)
       &\beta=1,\quad 1\le A<4,\\
 \gamma>0 &\beta>1\ \text{or}\ A\ge4 .
 \end{cases}                                                \tag{6}
$$
All these restrictions are independent of $\eta$.

**Proof.** Choose $A'=A$ when $\beta=1$ and $A'=5$ otherwise.
The sorted prior implies $p_j\le C'j^{-A'}$ uniformly. For $A'=1$
the trace alone suffices. Approximate a list by keeping its first
$k$ weights and spreading the residual mass equally over $k$
additional weights, leaving an already shorter list exact.
This has moment error at most $C_3 k^{1-2A'}$ simultaneously for
all $m\ge2$. Indeed the original tail mass is at most
$C_4 k^{1-A'}$, by integration for $A'>1$ or trace for $A'=1$.
Both tails have maximum weight at most $C_5 k^{-A'}$. Each tail
power sum therefore lies between zero and the claimed bound.
The first moment is preserved. Choose
$k=\lceil (2C_3 N^\lambda/B)^{1/(2A'-1)}\rceil$.

The sum of fourth roots is $O(k^{1-A'/4})$ for $A'<4$,
$O(1+\log k)$ for $A'=4$ and $O(1)$ for $A'>4$. Use the
power bound for the retained weights and the equal-tail formula
for the rest. By (6), the resulting $D_p$ is at least $w_N$ under
the stated constant choices. The dimension in step 5 grows only
polynomially in $N$ and fits $2^{N/3}$ beyond a fixed size.

At $N\le N_-$ give both families this same approximation of the
first target. It spends at most half the bias, leaving enough for
the difference of the targets by (4). For $N>N_-$ both target
lists have length $O(n)$, smaller than $k$ eventually, so step 5
applies exactly to the individual lists. In every case one state
gives **all** the moments at that size, with the common divisor.
The comparisons at $m<d$ and $N>N_-$ are exact.

**⟨1⟩QED.** The scalar proof is in steps 1–4. Steps 5–6 transfer
the hard pair to pure spin states with the specified access under
(6), so the same upper and lower bounds apply there. In particular
trace alone permits $\gamma\ge3\lambda$ and a stretched logarithmic
tail with $\beta>1$ permits any $\gamma>0$. This proves no necessity
of (6). The states are engineered separately by size. Arbitrary
permutations, collective state measurements, local Hamiltonian
constraints or relations between sizes can change the lower bounds.
The exponents in (1) must be justified independently in an application.
