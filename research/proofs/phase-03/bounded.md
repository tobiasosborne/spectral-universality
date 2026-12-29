# P3-BOUNDED · Can one remove thin geometry without changing conformal class?

**Inputs.** Let $X$ be a connected compact conformal surface with any
finite ordered set of distinct marks $P$. Use the intrinsic cost
[P3-size](../../glossary.md#p3-size) and the thin regions described
in [P3-LOW](lower.md) ⟨1⟩3. This is a geometric change of representative.
There is no assertion of invariance of a physical partition function
under this change.

**Output.** One can construct a smooth conformal metric $h$ on the
**compact** $X$ of area $A$ satisfying
$$
1\le A\le 10^{42}\mathscr L(X,P).
$$
Different marks have distance at least ten. At every centre there is
an embedded holomorphic coordinate disc $|w|\le 10$, centred at zero,
in which $h=e^{2u}|dw|^2$ with
$$
u(0)=0,\qquad |u|,\ |Du|,\ |D^2u|\le10^{-6}.                          \tag{1}
$$
The norms use Euclidean operator norms. The area dependence is additive
in **all** reciprocal lengths. This avoids applying the smallest
injectivity radius everywhere.

**⟨1⟩1.** Suppose $b=2g-2+\#P>0$. Inside each thin region of P3-LOW
write the line element before the change as
$c(y)|dz|$, $z=x+iy$, $x\bmod1$.

**Proof.** In a hyperbolic collar use $dy=du_0/c$ with
$c=\ell\cosh u_0$ in (4) of P3-LOW, reversing the angular variable
if necessary to make the chart holomorphic. For a cusp use $c=1/y$
with $y$ increasing towards the puncture. In either case
$|c'|\le c^2$ and $|c''|\le2c^3$ by differentiation. At each finite
outer end $c>0.009$ by the explicit threshold $1/100$ of P3-LOW.

**⟨1⟩2.** One can replace the metric in these charts by a smooth
conformal metric $h_0$ on $X$ of area $\le7\mathscr L(X,P)$.

**Proof.** Take $a=10^{-3}$. Use a smooth increasing cutoff $\eta$
from zero on $(-\infty,0]$ to one on $[1,\infty)$ with derivatives
bounded by $4,100$ in orders one, two. For instance integrate a
nonnegative tent of area one supported in $[1/8,7/8]$ after smoothing
by a unit-mass kernel of radius $1/16$. Replace $c$ by
$$
\mu=a+(c-a)\eta((c-a)/a).
$$
This agrees with $c$ for $c\ge2a$ and equals $a$ for $c\le a$.
At a cusp additionally replace the constant tail for $y\ge T+1$,
$T=1/a$, by
$$
\mu=a\exp[-2\pi(y-T-1)\eta(y-T-1)] .
$$
Beyond $T+2$ the new line element is
$(a/2\pi)|d\xi|$ in $\xi=\exp(2\pi i z+2\pi(T+1))$, extending across
the puncture. Use $\mu|dz|$ in these charts and leave the metric
unchanged outside them. The added collar area is bounded by
$a^2\int_{\mathbb R}du_0/(\ell\cosh u_0)=\pi a^2/\ell$, needed only
for $\ell<a$. The transition with $c\ge a$ adds no area. A cusp
costs at most $3a^2$ beyond $T$, by the exponential tail. Start with
$2\pi b$ by P3-LOW and use $\#P\le3b$ to obtain the bound.

**⟨1⟩3.** In $h_0$ there is at every point a centred coordinate
$w_0$ of radius $10^{-18}$ with log density zero at zero, gradient
bounded by $10^{12}$ and second derivatives in norm by $10^{22}$.

> **⟨2⟩1.** In the portion with $c\le3a$, excluding the deep caps
> $y\ge T+5/2$ at cusps, take $w_0=\mu(y_p)(z-z_p)$.
>
> **Proof.** One has $\mu(y_p)\ge a e^{-3\pi}>10^{-8}$.
> A $z$-disc of radius $1/100$ embeds there in the periodic chart
> since $|(1/c)'|\le1$ and the outer boundary has $c>0.009$.
> On that disc $c<4a$. Before the extra cusp modification the
> function of $c$ defining $\mu$ has first and second derivatives
> bounded by $5,108/a$. Together with ⟨1⟩1 and $\mu\ge a$
> this bounds the first and second $y$ derivatives of $\log\mu$
> there by $10^4,10^6$ respectively. On the extra cusp part these
> same bounds follow directly from the displayed exponent, since
> the differentiated cutoff is supported on a unit interval.
> Divide these bounds by $\mu(y_p)$ and its square, respectively,
> to get the claimed estimates.
>
> **⟨2⟩2.** In a deep cap use the flat coordinate
> $a(\xi-\xi_p)/(2\pi)$.
>
> **Proof.** The margin to the outer flat boundary is at least
> $a(e^{-2\pi}-e^{-3\pi})/(2\pi)>10^{-7}$. This includes the mark.
> Such cap discs about distinct marks are disjoint.
>
> **⟨2⟩3.** Elsewhere the original hyperbolic metric supplies the
> coordinate.
>
> **Proof.** The original injectivity radius is at least $0.0014$
> in this region. Indeed off the thin parts it is at least $0.005$,
> and within them the two displacement formulas in P3-LOW give at
> least $\operatorname{arsinh}(c/2)$ for $c\ge3a$.
> Where a change was made, $c<2a$ gives original injectivity radius
> at most $0.0011$ by the same formulas. Injectivity radius is
> 1-Lipschitz by the triangle inequality for deck displacements.
> Thus the original disc of radius $10^{-4}$ remains unchanged.
> Twice the centred hyperbolic disc coordinate has log density
> $-\log(1-|w_0|^2/4)$, satisfying the estimates.
>
> **⟨2⟩QED.** The three regions cover $X$. All coordinates are
> conformal and the asserted bounds hold on the common smaller radius.

**⟨1⟩4.** A constant scaling finishes the construction.

**Proof.** Set $h=10^{40}h_0$ and $w=10^{20}w_0$. The derivative
bounds on the resulting radius ten imply (1), including the bound on
$u$ by integration from zero. The flat cap margins ensure the mark
separation. The area upper bound follows from ⟨1⟩2 and the lower
bound from any one such chart.

For $g=1$ without marks first multiply the area-one flat line element
by the reciprocal of its systole, giving injectivity radius $1/2$ and
area $\operatorname{sys}^{-2}$. For a sphere with at most two marks
choose a round identification putting them at poles when present.
There are centred round coordinates of line element
$|dw_0|/(1+|w_0|^2/4)$. Use the same final scaling in both cases.
The bounds also hold since the unscaled sphere has area $4\pi$.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the bounded charts with controlled
unscaled area, and ⟨1⟩4 gives the universal version.

## Boundary

The metric depends on the punctured conformal structure but is smooth
on the filled surface. In particular a marked collision enters through
the surrounding thin cylinders. A conformal field theory with anomaly
needs its specified Weyl law to move amplitudes between these metrics
and the physical reference metrics.
