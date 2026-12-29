# P4-WEAK · Spacelike exchange and local preparation on the core

**Inputs.** Use [P4-SMEAR](smearing.md) with its exact cylinder
coordinates and both position variables, [P4-WARD](ward.md),
[P4-OPE](products.md), [P4-JET](jets.md) and
[P4-MOBIUS](mobius.md). Let $f,g$ be smooth compactly supported
functions on $\mathbb R\times S^1$, with every pair of support
points obeying
$$
      |t_1-t_2|<\operatorname{dist}_{S^1}(\theta_1,\theta_2)
$$
in the circumference-$2\pi$ metric. Let $u,v,a,b$ be finite-energy
states. Denote the common algebraic core by $\mathcal D_0$.

**Output.** One has spacelike commutation as forms on all external
core states,
$$
 \langle\Phi(v^\star,\bar f)a,\Phi(u,g)b\rangle
      =\langle\Phi(u^\star,\bar g)a,\Phi(v,f)b\rangle .           \tag{38}
$$
In addition, for every nonempty open set $O$, the complex span of
$\Phi(v,f)\Omega$ with $\operatorname{supp}f\subset O$ and
$v\in\mathcal D_0$ is dense. This is a statement on smeared columns.
It does not identify a product on the common domain of two unbounded
closures.

**⟨1⟩1.** With the second event fixed at $(0,0)$ and homogeneous
external states, the two ordered Euclidean expansions give functions
in the opposite half-planes of a complex variable $\zeta$ for the
first event. Write $V=Y(B_{\exp}v,1)$, $U=Y(B_{\exp}u,1)$ and
$V_{aj}=\langle a,V e_j\rangle$, and similarly for the other entries.
The functions at fixed real relative angle $\theta$ are
$$
 \begin{aligned}
 F_+(\zeta,\theta)&=\sum_j
  V_{aj}U_{jb}\,e^{(\delta_a-\delta_j)\zeta+i(s_a-s_j)\theta},
                              &&\operatorname{Re}\zeta>0,\\
 F_-(\zeta,\theta)&=\sum_j
  U_{aj}V_{jb}\,e^{(\delta_j-\delta_b)\zeta+i(s_j-s_b)\theta},
                              &&\operatorname{Re}\zeta<0.
 \end{aligned}                                                   \tag{39}
$$

**Proof.** For real nonzero $\zeta$ the two orders give the same
specified sphere four-point prescription on their respective sides,
using centred exponential charts for the two cylinder insertions
at $e^{\zeta+i\theta}$ and $1$, with spectators at zero and infinity.
Apply P4-OPE (11) in radial order and P4-SMEAR ⟨1⟩4. On either side
the sum of absolute products of the coefficients in any unit shell
of $\delta_j$ is polynomially bounded in its index, by Cauchy–Schwarz
and (35a)–(35b) on the two fixed external vectors. This proves normal
convergence in the open half-plane, locally uniformly there and
uniformly in real $\theta$.

**⟨1⟩2.** At every fixed $\theta\ne0$ modulo $2\pi$ the two functions
have one common holomorphic extension across the imaginary segment
$|\operatorname{Im}\zeta|<\operatorname{dist}_{S^1}(\theta,0)$.

**Proof.** Let $d=\operatorname{dist}_{S^1}(\theta,0)\le\pi$.
For any $r<d$ the chart $\xi\mapsto e^{i\theta+\xi}$ on a slightly
larger disc is univalent and misses $0,1,\infty$. Translating the
insertion within it by $x$ gives its actual cylinder chart at real
$x=\zeta$. By P4-WARD ⟨1⟩1 the power series in $x,\bar x$ converges
absolutely on smaller polydiscs up to any such $r$. Substitute
$x=\bar x=\zeta$ in that complexified series. Its holomorphic function
agrees with (39) on the appropriate positive and negative real segments,
hence throughout both overlapping half-discs by the identity theorem.
Let $r$ increase to $d$. This argument uses a disc in the logarithmic
coordinate. Merely continuing around the other insertion in the plane
would not specify the needed branch.

**⟨1⟩3.** This agreement passes to ordinary boundary distributions
tested in both spacetime variables away from the light cone on the
spacelike side.

**Proof.** Evaluating (39) at $\pm\epsilon+it$ and letting
$\epsilon\downarrow0$ gives distributions in $(t,\theta)$ with the
respective real-time Fourier coefficients. Indeed integrate by parts
arbitrarily often in the time variable against smooth compact tests.
The polynomial shell bounds from ⟨1⟩1 dominate the resulting series
uniformly in $0<\epsilon<1$. On a compact subset of $|t|<d$
the holomorphic continuation of ⟨1⟩2 is locally uniform in angle.
To see this at $(t_0,\theta_0)$, keep the same chart at $\theta_0$
with $|t_0|<r<d(\theta_0,0)$. For $\theta=\theta_0+\beta$ insert
$x=\zeta+i\beta$, $\bar x=\zeta-i\beta$ in its convergent series.
For $\zeta$ near $it_0$ and small real $\beta$ both arguments remain
strictly inside the chosen radius. On the real segments this is the
original prescription; uniqueness identifies the two half-plane
restrictions for nearby angles too. A finite cover of the compact
test support now gives the same distribution on both sides.

**⟨1⟩4.** Equation (38) follows with arbitrary external core states.

**Proof.** For homogeneous spectators translate the second event
to $(0,0)$, using the common factor
$e^{it_2(\delta_a-\delta_b)+i\theta_2(s_a-s_b)}$ from (37a).
The resulting test in relative variables is smooth with compact
support in the open spacelike set. Apply ⟨1⟩3 and integrate over
the second event. The two resulting Fourier sums are exactly the
two Hilbert inner products in (38) by (35b) and (37a), with conjugate
linearity in their first slots. Summation is legitimate by the shell
bound and time smearing or by Cauchy–Schwarz on the smeared vectors.
Extend to all core spectators by linearity.

**⟨1⟩5.** The stated local vacuum columns are total.

> **⟨2⟩1.** Suppose $w$ is orthogonal to all these columns in an
> open rectangle $I\times J_0$ inside $O$. Fix $v$ and a smooth angular
> test supported in $J_0$. The resulting scalar distribution in time
> vanishes everywhere.
>
> **Proof.** By (37a) its series is $\sum_\delta c_\delta e^{it\delta}$
> with nonnegative frequencies, aggregated at equal $\delta$. The sum
> of absolute coefficients in each unit shell has polynomial growth,
> by (35a) and Cauchy–Schwarz with $w$. It vanishes on $I$ as a
> distribution. Choose $k$ so large that
> $\sum_{\delta>0}|c_\delta|\delta^{-k}<\infty$, possible by the
> bound and local finiteness. The function
> $$
>     c_0 z^k/k!+\sum_{\delta>0}c_\delta(i\delta)^{-k} e^{iz\delta}
> $$
> is holomorphic above the real axis and continuous up to it. Its
> boundary has zero $k$th distributional derivative on $I$ and is
> therefore a polynomial of degree less than $k$ there. Subtract
> that polynomial, reflect the zero boundary values and apply the
> identity theorem. The $k$th derivative is zero in the upper
> half-plane. Its boundary distribution is zero everywhere.
>
> **⟨2⟩2.** At every finite joint grade the corresponding vacuum
> coefficients of $w$ against all fields vanish.
>
> **Proof.** The zero holomorphic derivative in ⟨2⟩1 at $it$, $t>0$,
> gives a zero Laplace series. Extract its successive energy coefficients
> by increasing $t$ as in P4-PROJECT ⟨1⟩6. At fixed energy the angular
> sum is a finite trigonometric polynomial, and vanishes on $J_0$ by
> arbitrariness of the angular test. Thus all its spin coefficients
> vanish. Equivalently $w$ is orthogonal grade by grade to
> $T(1) B_{\exp} v$, where $T$ is the translation operator in (17).
>
> **⟨2⟩3.** These vacuum columns span every grade after projection.
>
> **Proof.** On the finite truncation $D\le M$, $B_{\exp}$ preserves
> the truncation and is invertible there by P4-JET ⟨1⟩1. The compression
> of $T(1)$ is unipotent triangular by P4-MOBIUS ⟨1⟩2. Their product
> on initial vectors of the truncation, projected back, is invertible.
> This proves the claim at every grade, allowing all $M$.
>
> **⟨2⟩QED.** The preceding two steps give $w=0$, proving totality.

**⟨1⟩QED.** Steps ⟨1⟩1–4 prove weak locality, and ⟨1⟩5 proves
preparation by linearly combined local smeared columns. The
positive-frequency proof is analogous to [P6-NET](../phase-06/net.md)
⟨1⟩5 but uses a distributional boundary and proves its own rank
condition. Arbitrary external finite-energy states matter in (38).
No appeal to a vacuum commutator alone or to a strong-commutativity
theorem has been made.
