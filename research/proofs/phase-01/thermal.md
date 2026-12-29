# P1-THERM · When is the three-arc operator thermal?

[Register](../../dag.md#p1-therm) · Proposed for [T1](../../dag.md#t1)

**Inputs.** Let $\psi_N$ be finite spin unit vectors and use
[rectangle](../../glossary.md#rectangle),
[operator](../../glossary.md#operator) and
[circle](../../glossary.md#circle). Fix three positive arc fractions.
Assume the microscopic tests C, M and E of [P1-SEW](sewing.md) for
the square and rectangular words at each fixed $m\ge1$. Use common
scales at a given cut and length. The only required local lengths
are $1,2,4$. For the skew conclusions require the same tests for
the indicated words of [P3-periods](../../glossary.md#p3-periods).
For any separate class meeting the output of P1-SEW by a different
argument the same implication applies.

Assume ordinary circle sewing also for closing a flat cylinder to a
torus, by the Hilbert contraction of two positive-length pieces. A
circumference-$2\pi$ cylinder of height $2\pi y$ acts by
$e^{-2\pi yH}$. For a skew closure with periods $1,x+iy$ in this
order, use top angle $\theta+2\pi x$ identified with bottom angle
$\theta$, implementing the insertion $e^{2\pi i xJ}$ with
$J=L_0-\bar L_0$ of integral spin commuting strongly with $H$.
This signed convention is the ordinary specialization of
[P2-trace](../../glossary.md#p2-trace). Reversing the marking
conjugates the value. No extra multiplier is admitted. No skew
insertion is needed for the rectangular formula. Geometry and finite
algebra are [G1](../cover.md), [P3-TORUS](../phase-03/torus.md)
and [R1](../replicas.md). For normalization use [P1-LIFT](lifts.md).
The [dated question](../../2026-12-29/replicas.tex) supplies no premise.

**Output.** For every fixed positive integer $m$,

$$
 \operatorname{Tr}\Omega_N^m=\frac{W_{4m}}{W_4^m}
 \quad\longrightarrow\quad
 \frac{Z(im)}{Z(i)^m}
 =\operatorname{Tr}\omega^m,\qquad
 \omega=\frac{e^{-2\pi H}}{Z(i)}.                               \tag{1}
$$

For $L=\langle d,b+ai\rangle$, $a,d\ge1$ integral, $b\in\mathbb Z$,
$m=ad$, its $4m$-copy word instead gives
$$
 \frac{W_N(L)}{W_4^m}\longrightarrow
     \frac{Z((b+ai)/d)}{Z(i)^m}.                                \tag{2}
$$

The result is a statement on moments and closed traces. No map of
microscopic eigenvectors or operator algebras is asserted. Step 4
gives finite-size inputs for [P8-RAW](../phase-08/raw.md).
Step 5 states the extra conditions on raw decay.

**⟨1⟩1.** The smooth scalar of a flat torus in the specified frame is

$$
 Z(x+iy)=\operatorname{Tr}(e^{-2\pi yH}e^{2\pi i xJ}),\qquad
 |Z(x+iy)|\le Z(iy),\qquad Z(i)\ge e^{\pi c/6}>0 .
$$

**Proof.** Split the cylinder into halves. Each heat operator on
a half is Hilbert–Schmidt because the full positive-time trace is
finite. Closing with the unitary rotation gives the displayed
trace, absolutely convergent in a joint eigenbasis. The triangle
inequality proves the upper bound. The vacuum contribution gives
the lower bound at $i$. Rescaling the flat metric by a constant
does not change the Weyl factor, and $\chi=0$ so the sphere factor
also drops out.

**⟨1⟩2.** All the stated words are unramified degree-$m$ lifts
of the square word.

**Proof.** P3-TORUS identifies the word on
$(\mathbb Z[i]/L)\times\mathbb Z/4$ with the projection from
$\mathbb C/L$ to the square torus followed by the quarter-turn
quotient. The first map is an unramified local isometry in the lifted
flat metric. For $L=m\mathbb Z+i\mathbb Z$ this is G1, with modulus
$i/m$ equivalent to $im$ by exchanging the oriented periods.
Each original four-cycle over each of the first two junctions and
both two-cycles over the last lift independently $m$ times.
A change of the three positions does not change the conformal class
of the cover, by the ordered Möbius normalization in P3-TORUS.
The same positions and local data must be used on both sides.

**⟨1⟩3.** Equations (1) and (2) hold.

**Proof.** Apply P1-LIFT (1) with step 1 and step 2. In (1)
the change of basis is a biholomorphism of flat tori up to a
constant scale, so the scalar law from step 1 suffices. R1 identifies
the finite ratio and proves $W_4=\operatorname{Tr}X^4>0$.
Functional calculus for $H$ gives
$\omega^m=e^{-2\pi mH}/Z(i)^m$. This proves (1), including $m=1$.
For (2) one uses the signed closure itself. An orientation change
sends $x$ to $-x$ in the trace and conjugates the result.

**⟨1⟩4.** For a finite query list let $e_\square,e_L$ denote the
absolute normalized errors of P1-SEW (1). Given bounds
$0<B\le Z(i)$, $|Z((b+ai)/d)|\le U_L$ and
$0<A_-\le L_\square G_\square$, take any common size with
$e_\square<B$. Valid deterministic certificates are
$$
\begin{aligned}
 w(N)&=A_-(B-e_\square)\le W_4,\\
 b_L(N)&=\frac{e_L}{(B-e_\square)^m}
    +\frac{U_L}{B^m}\left[(1-e_\square/B)^{-m}-1\right],\\
 L_L^{\rm upper}&=\frac{U_L+e_L}{(B-e_\square)^m}.
\end{aligned}                                                     \tag{3}
$$
The last two quantities bound respectively the bias against (2)
and the absolute finite ratio. In (1) one may use $1$ for the last.

**Proof.** Substitute the lower bounds in P1-LIFT (1). For the
finite ratio bound the normalized numerator and denominator separately
after cancellation. Positivity and trace one give the better
rectangular bound. For $B$ one may use step 1 with known $c$,
and for $U_L$ a heat bound at $a/d$. A lower bound $A_-$ follows
from the actual local scales and positive geometric factor, or
from [P1-CAL](calibrate.md) step 4, multiplying the calibrated
product for the square by $G_\square e^{-4v}$ with its stated
hypotheses and allowance for readout error. Size thresholds require
estimates for those inputs. Fixed-word convergence alone does not
give them.

**⟨1⟩5.** Suppose additionally that
$\lambda_{p,k,N}/\lambda_{p,1,N}^k$ is bounded above and below by
positive constants times $N^{-x_k}$ at the required lengths.
Then $W_4=\Theta(N^{-7c/8})$ and, for each fixed $m$,
$W_{4m}=\Theta_m(N^{-7cm/8})$.

**Proof.** This hypothesis holds, for example, in
[P1-RADIAL](radial.md) (4) with log-width
$T=\log N+O(1)$ and the stated bounded positive prefactor.
There are two four-cycles and two two-cycles, so
$2x_4+2x_2=7c/8$. The square has a fixed positive metric
conversion, and P1-SEW gives its positive nonzero leading limit
by step 1. Apply (1), whose limiting right side is strictly
positive, for the remaining powers. If the local constants converge
after rescaling, the rescaled raw square and rectangle also converge.
Unknown bounded constants or subpower drift by themselves do not
give a limiting prefactor.

**⟨1⟩6.** The rotated index-two square determines $Z(i)$ and hence
the central charge when coupled to the exact moment limits.

**Proof.** The sublattice $(1+i)\mathbb Z[i]$ has $d=2,a=b=1$.
It is homothetic to the square, so the limit in (2) is $1/Z(i)$.
For $p_0=\|\omega\|$ and $T_m=\operatorname{Tr}\omega^m$ the bounds
$p_0^m\le T_m\le p_0^{m-1}$ give $T_m^{1/m}\to p_0$.
The simple vacuum has $p_0=e^{\pi c/6}/Z(i)$, so
$c=(6/\pi)\log(p_0 Z(i))$. This observation uses raw **ratios**
at identical cuts, without first knowing any Weyl coefficient in
their calibration. The common frame and absence of multipliers
are still essential hypotheses.

**⟨1⟩QED.** Steps 1–3 prove the [moments](../../glossary.md#moments)
input and oriented torus samples. Steps 4–6 give finite-budget data,
conditional power laws and the calibration order. First take the
lattice limit at each fixed word. Only after these limits does
step 6 take $m\to\infty$.

## Scope of the physical statement

The result applies to interacting theories meeting the ordinary
sewing and microscopic tests. It does not show that a particular
fixed finite-range Hamiltonian meets them. The estimates permit
cut-dependent factors, including independent positive end
renormalizations, and do not require a separate microscopic
convergence proof on each genus-one surface.
