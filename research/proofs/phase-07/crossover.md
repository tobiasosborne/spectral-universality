# P7-FLOW · An exact nonlinear scale equation for the XXZ crossover

**Standing.** Proposed. This gives two transfers between a KdV wave and
the spin probes, and a uniqueness condition that retains exponentially
small data at the free endpoint. The scale variable below belongs to
the continuum crossover, after the time limit. Its derivative is not
a derivative through a lattice cutoff.

**Inputs.** Use [P7-X1](xxz.md) at filling one, [P7-KDV](kdv.md),
[P5-AENT](../phase-05/airy-growth.md) and
[P5-AIRY](../phase-05/airy-inverse.md). For $\gamma=4\kappa^2>0$
write
$$
 f(s,a,\gamma)=\det(I+a K),\qquad
 K=L_{\mu,s},\quad d\mu(r)=1_{r\ge0}e^{-\gamma r}dr,\qquad
 q=\partial_s^2\log f .
$$
Here $a=\zeta-1$ and the Airy coordinate has the fixed origin,
orientation and scale of [P7-front](../../glossary.md#p7-front).
Principal parts in this module include all multiplicities. No unknown
coupling rescaling is allowed.

**Output.** The function $f$ extends to an entire function of
$s,a,\gamma$. For every fixed $a$, $q$ is a meromorphic solution of
$$
 4\gamma q_\gamma+q_{sss}+(12q-4s)q_s-2q=0 .
 \tag{1}
$$
Under $\gamma\mapsto e^\eta\gamma$ (an additive scale group in
$\eta$), this is exactly KdV in the variables
$$
 s=-x\tau^{-1/3},\quad \gamma=\gamma_0\tau^{-2/3},\quad
 U(x,\tau)=\tau^{-2/3}\big(q(s,a,\gamma)-s/2\big).
 \tag{2}
$$
The following data suffice for prediction.

1. For one known $a_*\ne0$, one positive wave time and known spatial
   coordinates, give all complex pole principal parts of $U$ there,
   or its exact values on an interval free of poles. Within the stated
   Airy class these determine the spectral measure, test its exponential
   form, recover $\gamma_0$, determine the normalized waves for every
   positive time and give all P7-X1 charged limits and the signed
   subleading parity coefficient. This is a prediction from a distinct
   nonlinear evolution at a single time.
2. Alternatively generate the crossover from the endpoint
   $\gamma=0$ by the scalar hierarchy in ⟨1⟩3. Besides the decaying
   free solution, each linearized order has its exponentially small
   normalization fixed by a **one-particle** Airy integral. The
   hierarchy with those data has at most one solution on a sufficiently
   far right interval at each order. It recovers the entire normalized
   determinant. No growing- or decaying-sector normalization constant
   is fitted from interacting replicas.

## Proof

**⟨1⟩1.** Equations (1)–(2) hold including the extension to complex
parameters.

**Proof.** On each compact parameter set use the vertical contour
of P5-AENT ⟨1⟩1 with positive real part exceeding
$1+\sup|\Re\gamma|$. It bounds the rank-one integral and its
derivatives locally uniformly in trace norm. This gives joint
entireness of $f$. In [P7-wave](../../glossary.md#p7-wave) use
$d\sigma(r)=a\mathbf{1}_{r\ge0} e^{-\gamma_0 r}dr$. The Jacobian of the
pushforward cancels the prefactor in $\mu_\tau$ and gives exactly
$f$ in (2). Apply P7-KDV (2). At fixed $x$, the scale derivatives are
$\tau s_\tau=-s/3$ and $\tau\gamma_\tau=-2\gamma/3$.
At fixed $\tau$, $\partial_x=-\tau^{-1/3}\partial_s$.
Substituting (2) and multiplying by $-6\tau^{5/3}$ gives (1).
The substitution is reversible for positive times and
$\gamma_0>0$. The identity extends meromorphically by clearing
powers of $f$. The scale action takes $\tau$ to
$e^{-3\eta/2}\tau$ and $x$ to $e^{-\eta/2}x$ at fixed $s$.

**⟨1⟩2.** The one-time inverse in item 1 holds.

**Proof.** At the stated time a zero of $f$ of order $m$ gives
principal part $-m/(x-x_*)^2$ in $U$, with no simple term.
All poles arise this way. Map to the $s$ coordinate by (2).
Interval values determine the same meromorphic function by the
identity theorem. P5-AIRY at coupling $-a_*$ recovers the full
measure from the divisor, with normalization at positive real
infinity. Within its range criterion, test that the recovered
measure has the indicated density on precisely the positive half-line.
Its rate is unique by equality almost everywhere and determines
$\gamma_0=\tau^{2/3}\gamma$. Reconstruct $f$ at all couplings and
scales by ⟨1⟩1 and the measure. P7-KDV (1), (3) then supply the
linear waves and their marked changes. Use P7-X1 (1)–(2) for the
physical predictions. This is exact identification. Stability of the
inverse under finite noise is a separate question.

**⟨1⟩3.** At fixed $a$ the coefficients $q_j=[\gamma^j]q$ near
the endpoint obey
$$
\begin{aligned}
 q_0'''+(12q_0-4s)q_0'-2q_0&=0,\\
 q_j'''+(12q_0-4s)q_j'+(12q_0'+4j-2)q_j
 &=-12\sum_{b=1}^{j-1} q_b q'_{j-b}\qquad(j\ge1).
\end{aligned}
\tag{3}
$$
For each fixed $j$, the required exponential normalization is
$$
 \partial_s^l(q_j-a B_j)=
 O_j\big((1+s)^{C_j}e^{-8s^{3/2}/3}\big),\quad 0\le l\le2,
 \quad s\to+\infty ,
 \tag{4}
$$
where
$$
 B_0=\operatorname{Ai}(s)^2,\qquad
 B_j=\frac{(-1)^j}{(j-1)!}\int_0^\infty
 r^{j-1}\operatorname{Ai}(s+r)^2\,dr\quad(j\ge1).
$$

**Proof.** The trace norm is small uniformly on any fixed compact
$\gamma,a$ set for sufficiently large positive $s$ by the vertical
line at $\sqrt s$. Derivatives through order four in $s$ and any
fixed order in $\gamma$ cost only polynomial factors multiplying
$e^{-4s^{3/2}/3}$. Indeed each cut derivative inserts a contour
variable, each scale derivative a power of $r$, and the half-line
integrals have exponential decay in $r$ and the translated coordinate.
Consequently in the log series all terms beyond the first, with
these derivatives, are bounded by a polynomial times
$e^{-8s^{3/2}/3}$, using trace ideal products and the convergent
geometric tail with fixed powers of its index. The first term is
$a\operatorname{Tr}K$. Its second cut derivative is
$a(\operatorname{Ai}(s)^2-\gamma\int_0^\infty
 e^{-\gamma r}\operatorname{Ai}(s+r)^2 dr)$ by integration by
parts. This proves (4). Expand (1) at zero to obtain (3).

**⟨1⟩4.** The normalization (4) makes the hierarchy unique.

**Proof.** For the first equation compare two normalized solutions.
Their difference $y$ satisfies
$y'''-4s y'=c_1(s)y'+c_0(s)y$ with $c_1$ exponentially decaying
and $c_0$ bounded. The same equation with those bounds results at
each $j\ge1$ after lower orders agree. On $s\ge S\ge1$ put
$Y=(y,y'/(2\sqrt s),y''/(4s))^T$. Then
$$
 Y'=\left[\sqrt s
 \begin{pmatrix}0&2&0\\0&0&2\\0&2&0\end{pmatrix}+O(1/s)\right]Y .
$$
The constant matrix has distinct eigenvalues $0,\pm2$. In its
fixed diagonalizing basis the backward evolution from $T$ to $S$
has norm at most
$C(T/S)^C\exp(4(T^{3/2}-S^{3/2})/3)$ by Gronwall.
Multiplying by the difference bound (4) at $T$ and sending
$T\to\infty$ gives $Y(S)=0$. This proof works also if the error
in (4) is relaxed to $O(e^{-c s^{3/2}})$ for any $c>4/3$.
It supplies no such uniqueness from algebraic decay alone.

**⟨1⟩5.** The hierarchy recovers $f$ at all finite complex scales.

**Proof.** On the common far right interval with small trace norm
for $|\gamma|\le1$, use the branch of $\log f$ tending to zero.
The $j$th log coefficient is
$\int_s^\infty (u-s)q_j(u)\,du$ by the normalization and the
derivative estimates of ⟨1⟩3. Exponentiate as a power series.
The resulting Taylor coefficients belong to the entire function
of ⟨1⟩1, so their series for $f$ converges locally uniformly in
$\gamma$ and can be continued in $s$. In particular no passage of
the log series across a zero is needed. An explicit Taylor tail on
$|\gamma|\le r<R$ is at most
$$
 \exp\left(|a|\int_0^\infty e^{R v}
 \|\operatorname{Ai}(s+\cdot+v)\|_2^2\,dv\right)
 \frac{(r/R)^{m+1}}{1-r/R}
$$
after degree $m$, by the trace norm bound and Cauchy's estimate.
Existence of the normalized solutions is given by the determinant.
For comparison at the free endpoint the choice $a=-(1+e^E)$ gives
$q_0=-q_E^2$ by [BE](../../glossary.md#be), with the ordinary Airy
compression. The hierarchy proof itself does not require that identity.

**⟨1⟩QED.** The wave time and scale operations agree by ⟨1⟩1,
the one-time prediction follows from ⟨1⟩2, and ⟨1⟩3–5 give the
independent recurrence and its normalization. These statements
concern a specified continuum flow. The microscopic joint regime
for an exponentially small signal uses [P7-RARE](rare.md), which
is separate from analytic continuation of (1).
