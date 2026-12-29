# P3-PEAK · Can one choose an auxiliary pencil with uniform local control?

**Inputs.** Let $X$ be a closed oriented genus-$g$ surface, $g\ge2$,
with its hyperbolic metric of Gaussian curvature $-1$. Specify a finite
set of distinct points $P$. Give
$$
0<s\le\min(1,\operatorname{inj}(X),\min_{p\ne q\in P}d(p,q)),\qquad
k\in\mathbb N,\qquad k\ge10^{10}/s^2,
$$
where the last minimum is infinite if empty. Use compact uniformization
[P4-UNIF](../../glossary.md#p4-unif), the hyperbolic disc model, and
[P3-RR](../../glossary.md#p3-rr) Corollary 8.9 for $\deg K_X$.
The only probabilistic input is [P3-MT](../../glossary.md#p3-mt),
Theorem 1.2, with a finite family of independent coefficients. No
imported result IDs and no microscopic assumptions.

**Output.** There is a pair of global holomorphic sections of $K_X^k$
defining a meromorphic function of degree $k(2g-2)$. It is simply
ramified, regular at $P$, and avoids $0,1,\infty$ at all ramified
points and marks. Here are uniform **local** guarantees. Take a maximal
$1/\sqrt k$-separated net and centred oriented hyperbolic disc charts
$z$, with line element $2|dz|/(1-|z|^2)$. In each chart set
$u=\sqrt k z$ and write the two sections as $f(u)(2dz)^k$,
$h(u)(2dz)^k$. Define $W=f h'-h f'$ with primes in $u$ (a local
Wronskian, independent of the overlap notation). Put
$$
B=10^{12},\quad \alpha=10^{-40},\quad\beta=10^{-150}.
$$
Every point lies in at least one $|u|\le1/2$ chart. On **each**
$|u|\le1$ one has
$$
\begin{gathered}
 |f^{(a)}|,|h^{(a)}|\le B\quad(0\le a\le3),\qquad
 \max(|f|,|h|)\ge\alpha,\qquad
 \max(|W|,|W'|)\ge\beta,\\
 \max(|W|,|L|)\ge\beta\qquad (L=f,h,f-h).
\end{gathered}                                                        \tag{1}
$$
At each mark on that disc $|W|$ and all three $|L|$ are at least
$\beta$. The constants here are deliberately loose. The point is their
independence of genus, number of charts, positions of marks and $k$.
The construction has a finite local test with an explicit tail bound.

**⟨1⟩1.** There are three holomorphic sections localized at each net
centre with bounded total size, including all their lifts.

> **⟨2⟩1.** Work in the universal disc. At a chosen lift of a net
> centre use its centred chart to form
> $u^a(2dz)^k$, $a=0,1,2$. Transport it by deck maps to all lifts
> of that centre. At scaled hyperbolic distance $v=\sqrt k\,d$ the
> pointwise norm of each term is at most
> $$
> \exp\left[-\frac1{16}\min(v^2,\sqrt k\,v)\right].                   \tag{2}
> $$
>
> **Proof.** The norm in the displayed frame is
> $|u|^a(1-|u|^2/k)^k$. Its first half power absorbs $|u|^a$
> since $x^a e^{-x^2/2}\le1$ for $a=0,1,2$. The remaining factor is
> $\cosh(d/2)^{-k}$. For $d\le1$ use
> $\log\cosh(d/2)\ge\log(1+d^2/8)\ge d^2/16$.
> For $d\ge1$ use convexity of $\log\cosh(d/2)$ and its value at one.
>
> **⟨2⟩2.** All lifted centres together have scaled separation at least
> one. A scaled ball of radius $v$ contains at most
> $10(v+1)^2\exp((v+1)/\sqrt k)$ of them.
>
> **Proof.** For different centres use the projected distance, for
> different lifts of the same one use $2\operatorname{inj}(X)$ before
> scaling. Pack disjoint balls of scaled radius $1/2$ inside the ball
> of radius $v+1/2$. Integrating the disc metric gives area
> $4\pi\sinh^2(r/2)$ at unscaled radius $r$, between $\pi r^2$ and
> $\pi r^2 e^r$. Division gives the bound.
>
> **⟨2⟩3.** For each $a$, at every point the sum of the norm bounds
> from scaled distances at least an integer $m\ge64$ is at most
> $2e^{-3m}$. The sum from all centres is below $10^5$.
>
> **Proof.** For an integer $j\ge64$ the count in $[j,j+1)$ is at
> most $e^j$ by ⟨2⟩2, while (2) is at most $e^{-4j}$. Sum the geometric
> series and use ⟨2⟩2 also for the ball of radius 64.
>
> **⟨2⟩QED.** The sums over the lifts of each centre converge normally
> (on a compact set enlarge the distance cutoff by its diameter).
> They are deck invariant by construction, hence descend to the claimed
> holomorphic sections.

**⟨1⟩2.** Form each of the two sections as an independent linear
combination of these peaks, one coefficient per centre and $a$, uniform
on the complex unit disc. At a test chart truncate both sums to lifted
centres within scaled distance $R=1000$ of its lifted origin.
Both full and truncated coefficient functions obey the derivative bounds
in (1). Their differences through derivative three are $<10^{-1000}$.

**Proof.** For $|u|\le2$ the scaled distance to the origin is
$2\sqrt k\operatorname{artanh}(|u|/\sqrt k)<5$.
The coefficient in the chart is bounded by the section norm times
$(1-4/k)^{-k}\le e^8$. Use ⟨1⟩1 with three peaks per centre, and for
the tail use $m=995$. Apply Cauchy estimates on radius-one circles
about $|u|\le1$, with derivative factors at most six. For the covering
assertion in the output, maximality gives a centre at scaled distance
at most one, so $|u|\le \sqrt k\tanh(1/(2\sqrt k))\le1/2$.
The chart discs used here embed since $\sqrt k\,s\ge10^5$.

**⟨1⟩3.** In any one test chart the probability of failing a finite
set of tests sufficient for (1) is below $10^{-20}$.

> **⟨2⟩1.** At a fixed $u$ condition on all coefficients except the six
> at the centre of this chart. Each remaining local polynomial has
> coefficients independent and uniform in the unit disc. The conditional
> density of each jet $(f,f',f'')$ or $(h,h',h'')$ of the truncated sum
> is bounded by $1/(4\pi^3)$ on $\mathbb C^3$.
>
> **Proof.** No second lift of the centre lies in the truncation.
> The contribution is exactly $a_0+a_1 u+a_2 u^2$. The complex
> determinant from coefficients to jets is two. A single value,
> conditioning also on the two higher coefficients, has density at
> most $1/\pi$. These bounds are unaffected by translations.
>
> **⟨2⟩2.** For $\alpha$ use a finite $\alpha/(4B)$-net in the unit
> disc, requiring $\max(|f|,|h|)>3\alpha$ at its points. The failure
> probability is at most $10^5 B^2\alpha^2$.
>
> **Proof.** A maximal $\delta$-separated set in the unit disc has
> size at most $9/\delta^2$ by disjoint disc packing for $0<\delta<1$.
> At a point both independent constant terms must lie in discs of
> radius $3\alpha$. Multiply the bounds. Success gives
> $\max(|f|,|h|)>2\alpha$ throughout by ⟨1⟩2.
>
> **⟨2⟩3.** For the four paired tests involving $W$, use a
> $\beta/(16B^2)$-net and threshold $3\beta$. The probability of failure
> with the previous test successful is at most
> $10^8 B^6\beta^2/\alpha^4$.
>
> **Proof.** At a net point consider first $|f|\ge\alpha$ and fix
> the $f$ variables. In the $h$ jet replace $(h,h',h'')$ by
> $(h,W,W')$, of complex determinant $f^2$. The event that the last
> two are at most $3\beta$ has probability at most
> $81B^2\beta^4/(4\alpha^4)$ using the disc of radius $B$ for the
> first variable. For $(L,W)$ use coordinates $(L,W,h'')$ of
> determinant $\pm f$ when $L=h,f-h$. For $L=f$ failure is impossible.
> Use the same larger bound since $\alpha<1$. Reverse $f,h$ for the
> other case. This bounds intersections with the required value size,
> without conditioning on a successful net. Sum over cases, tests
> and net points as in ⟨2⟩2. Derivatives of $W,W'$ have modulus at
> most $4B^2$ since $W'=f h''-h f''$. Hence success gives the four
> lower bounds with threshold $2\beta$ throughout.
>
> **⟨2⟩4.** Require also $|W|>3\beta$ and $|L|>3\beta$ separately
> at marks on the chart. The probability of failure with the first
> net successful is at most $100B^4\beta^2/\alpha^2$.
>
> **Proof.** There is at most one mark here by the scaled separation.
> With $|f|\ge\alpha$ use $(h,W,h'')$ coordinates of determinant $f$
> and radius $B$ for both unrestricted entries. Reverse the roles if
> necessary. For each $L$ one free constant term gives probability
> at most $9\beta^2$.
>
> **⟨2⟩QED.** With the specified $B,\alpha,\beta$ the sum of the three
> bounds is less than $10^{-20}$. The tail estimate of ⟨1⟩2 and the
> product rule for $W,W'$ leave the thresholds in (1) for the full
> sums whenever the finite tests succeed.

**⟨1⟩4.** All test charts can pass simultaneously.

**Proof.** The failed-chart event uses only coefficients of centres
within scaled distance $R$. Two events with intersecting variable sets
have centres within $2R$. There are fewer than $10^8$ such neighbours
by the packing estimate. In P3-MT take every parameter $x=10^{-9}$.
Then $x(1-x)^{10^8}\ge 0.9\cdot10^{-9}$, larger than the bound in
⟨1⟩3. The resampling algorithm has a finite expected number of event
resamplings, at most $(x/(1-x))$ times the number of centres.
Equivalently the finite strict inequalities have a nonempty open
solution set inside the product of coefficient discs (the boundary
has probability zero). Enumerating rational coefficients with increasing
precision tests by dovetailing also terminates given computable finite
chart data and strict certificates. This latter method does not require
exact comparisons at a tie.

**⟨1⟩5.** The chosen sections give the indicated map to the sphere.

**Proof.** The first lower bound in (1) excludes common zeros. The
quotient is nonconstant since otherwise the pair would be proportional,
contradicting the $W,W'$ test. Therefore a fibre is the divisor of a
nonzero section of $K_X^k$ and has degree $k(2g-2)$. In a nonzero
denominator chart its derivative is $\pm W$ divided by the squared
denominator. All critical points are simple by (1). None lies over
$0,1,\infty$ by the three $L$ tests, and the extra tests at marks
give both required exclusions there.

**⟨1⟩QED.** Steps ⟨1⟩1–2 construct the localized sections and
effective truncation. Steps ⟨1⟩3–4 give simultaneous local estimates,
and ⟨1⟩5 converts them into the pencil.

## Access and uniformity

The proof counts neither charts nor coefficients as replica copies.
A computational presentation can supply a finite net in a hyperbolic
fundamental polygon, its lifted centres and disc isometries to the
needed radius (or a slightly larger cutoff). The resampling estimate
counts exact event tests. It is not a bit-complexity claim about the
input metric, the size of the test nets, or the effort to certify
each inequality. The next use of (1) must still produce disjoint
power patches in the target flat metric.
