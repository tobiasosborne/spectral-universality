# P3-THICK · Can the degree be bounded from intrinsic data alone?

**Inputs.** Let $X$ be a connected closed oriented conformal surface
with any finite ordered set of distinct marks and a topological marking.
Use the canonical metrics of [P4-frame](../../glossary.md#p4-frame).
Choose $0<s\le1$ as follows.

* In genus at least one take $s$ at most the injectivity radius and the
  least pairwise distance of marks, in curvature $-1$ or flat area one.
* In genus zero fix a round identification with the unit sphere and
  take $s$ at most the least pairwise **chordal** distance, half the
  Euclidean distance in the unit sphere embedding.

An empty distance minimum is infinite. Fix $r>0$ in
[P3-distance](../../glossary.md#p3-distance) and put $t=\tanh r$.
Use [P3-PEAK](peaks.md), [P3-NET](net.md), [P3-TORUS](torus.md),
and compact [P4-UNIF](../../glossary.md#p4-unif). No sewing, CFT or
large-size limit. The universal constants below prioritize a transparent
bound. Use actual certificate radii in P3-NET when available.

**Output.** A marked replica surface within $r$, with all cycles of
length $1,2,4$ and the marks over chosen junctions, exists with degree
$$
n\le
\begin{cases}
10^{14}s^{-2}t^{-2},&g=0,\\
10^5s^{-2}t^{-2},&g=1,\\
10^{1780}(g-1)s^{-2}t^{-2},&g\ge2.
\end{cases}                                                          \tag{1}
$$
In genus $g\ge2$ every surface satisfying the same $s$ bound can use
exactly the same $d,M$ and passport in P3-NET. For $g=0$ the same
holds with $d=1$. The constructions preserve conformal germs at the
marks and admit smoothly converging metrics for a fixed input as
$r\downarrow0$. At $g\ge2$ all corresponding closed geodesic lengths,
including the systole, change by factors between $e^{-2r}$ and
$e^{2r}$. This is a count of copies per word, with separate access
requirements for constructing the charts.

**⟨1⟩1.** The quotient $P$ of P3-NET is $100$-Lipschitz from flat
torus distance to chordal distance on the sphere with ordered marks
$0,1,\infty$.

**Proof.** Model the torus by $y^2=x^3-x$, with the origin at infinity.
The automorphism $(x,y)\mapsto(-x,iy)$ acts on the nowhere-zero
differential $dx/y$ by $i$. Integration gives a square lattice because
a shortest period and its quarter-turn generate it (otherwise subtract
a nearest square-lattice point to shorten a nonzero period).
Normalize it to $\mathbb Z[i]$, writing $dx/y=A\,dz$. The order-four
quotient is $P=1/(1-x^2)$, with the origin over zero and the other
order-four fixed point over one. The order-two orbit is over infinity.
The real oval over $[1,\infty]$ gives a nonzero period of absolute
value
$$
2\int_1^\infty\frac{dx}{\sqrt{x^3-x}}
 =2\int_0^1\frac{du}{\sqrt{u}\sqrt{1-u^2}}\le 2\pi,
$$
so $|A|\le2\pi$. The spherical derivative for chordal distance is
$$
\frac{|P'|}{1+|P|^2}
 =\frac{2|A|\, |x|^{3/2}|x^2-1|^{1/2}}{1+|x^2-1|^2}.
$$
For $|x|\le2$ use $|x^2-1|\le5$ and denominator at least one. For
$|x|\ge2$ use $|x^2-1|\ge3|x|^2/4$ in the denominator after cancelling
the half power. Both bounds are below 100. Integrate along a shortest
path. This identifies the same labelled quotient up to the flat choices
of origin and direction in P3-TORUS.

**⟨1⟩2.** Suppose a target point lies in the ordinary coordinate
$z=P$ or $z=1/P$ with $|z|\le1$. An ordinary Euclidean disc there of
radius $0<\delta\le1/4$ avoiding the three cone points contains an
embedded flat quotient disc of radius $\delta/1000$ with the same centre.

**Proof.** Inversion preserves chordal distance. The chordal distance
from the centre to the Euclidean boundary is at least $\delta/4$ by
the formula $|z-z'|/(\sqrt{1+|z|^2}\sqrt{1+|z'|^2})$. Lift the centre to
the plane. By ⟨1⟩1 a flat ball of the claimed radius stays in the same
component over the Euclidean disc, where the covering is injective by
simple connectivity and avoidance of branch values. There are no
shortcuts introducing other points into that quotient ball, since
distances are infima over lifts. Restrict any power patch to the inverse
image of the smaller disc about its central preimage. This remains a
power patch of the same degree by the punctured-disc covering.

**⟨1⟩3.** For $g\ge2$ take $k=\lceil 10^{10}/s^2\rceil$.
The degree-$d=k(2g-2)$ map of P3-PEAK admits the P3-NET certificate
$\rho=10^{-880}$.

> **⟨2⟩1.** At any required centre $p$ take a P3-PEAK chart with
> $|u_p|\le1/2$. In the ratio $F=f/h$ or $h/f$ take the larger modulus
> as denominator at $p$ and write $v=u-u_p$. Then $|F(p)|\le1$,
> $|F(p)|,|F(p)-1|\ge10^{-162}$ and in $|v|\le R_0=10^{-54}$ one
> has $|F|\le2$.
>
> **Proof.** The denominator is at least $10^{-40}$ by P3-PEAK (1).
> All three linear tests at a mark or a zero of the Wronskian have
> size at least $10^{-150}$. Divide by at most $10^{12}$. The change
> in either section coefficient is at most $10^{12}R_0$, at most
> one hundredth of the central denominator. This also proves the local
> holomorphy and size bound.
>
> **⟨2⟩2.** Write $F-F(p)=a_e v^e+\cdots$ with $e=1$ at a mark and
> $e=2$ at a critical point. Then $|a_e|\ge10^{-175}$. For
> $0<|v|\le R_1=10^{-345}$ both the value difference and its derivative
> are within half of their leading terms in relative modulus.
>
> **Proof.** At a mark the first derivative has modulus at least
> $\beta/B^2$. At a critical point the same holds for the second
> derivative by the derivative of the Wronskian, with the extra
> Taylor divisor two for $a_2$. By ⟨2⟩1 the coefficient of degree
> $j$ has modulus at most $2R_0^{-j}$. For $|v|\le R_0/2$ the two
> remainder bounds are respectively
> $20R_0^{-3}|v|^{e+1}$ and $20R_0^{-3}|v|^e$, by summing the
> geometric series and its derivative for $e=1,2$.
> Use $20R_0^{-3}R_1<10^{-175}/2$.
>
> **⟨2⟩3.** The discs $|v|\le R_1/4$ in the possibly different centred
> charts are disjoint, and the map has a power patch onto the ordinary
> target disc of radius $10^{-870}$ at each centre.
>
> **Proof.** On $|u|\le1$ the line element lies between
> $2|du|/\sqrt k$ and $3|du|/\sqrt k$. By ⟨2⟩2 no further critical
> point occurs within $R_1$ of a mark or critical point in its chart.
> In hyperbolic distance exiting that radius costs at least
> $2R_1/\sqrt k$. Pairs of marks are already separated by $s$.
> The smaller discs lie within distance $3R_1/(4\sqrt k)$ of their
> centres. On the boundary of each smaller disc the image is at
> distance at least $10^{-175}(R_1/4)^2/2>10^{-870}$ from its central
> value. Rouché's theorem counts $e$ inverse images there for every
> value in the indicated target disc. The central component is proper
> over this disc, contains the whole multiplicity over the centre and
> has no other critical point. Its restriction off the centre is the
> connected degree-$e$ punctured-disc covering. The usual root chart
> extends it over the centre.
>
> **⟨2⟩QED.** The ordinary target discs avoid all cone values by
> ⟨2⟩1. Apply ⟨1⟩2 and shrink to the stated $\rho$.

**⟨1⟩4.** Formula (1) holds in genus at least two and in genus zero.

**Proof.** In the first case choose the least even $M\ge4$ with
$M\ge2\sqrt2/(\rho t)$. Then $M\le4\cdot10^{880}/t$ and
$d\le4\cdot10^{10}(g-1)/s^2$, which suffices by P3-NET. In genus
zero there are at most $4/s^2$ marks, since a chordal ball of radius
$a\le1$ has normalized spherical area $a^2$ and the $s/2$ balls have
disjoint interiors. A random rotation has probability at most
$3(4/s^2)(s/8)^2<1$ of putting some mark within $s/8$ of a cone value.
Choose a rotation avoiding this, with strict clearance. Its ordinary
target discs of radius $s/32$ in the charts of ⟨1⟩2 are disjoint and
avoid the cone points since chordal distance is at most coordinate
distance. Use $\rho=s/32000$, $d=1$ and the same rounding rule for $M$.
This gives (1). Both use fixed input patches as $r$ decreases.

**⟨1⟩5.** The genus-one case admits a direct pointed construction.

**Proof.** Write the unit-area torus as the quotient by the oriented
basis $u,v$ with $u>0$ a shortest vector and $|\operatorname{Re}v|\le u/2$.
The shortest vector is primitive, so extend it to a basis and reduce
the real part. Then $\operatorname{Im}v=1/u$, $2s\le u$, and
$|v|\ge u$ gives $u\le(4/3)^{1/4}$. Set $M=\lceil64/(st)\rceil$.
Round $Mu,Mv$ to Gaussian integers and divide by $M$ to get $u',v'$.
The linear map $A$ sending the first basis to the second has
$\|A-I\|\le4/(Ms)$ by multiplying the rounding matrix of norm at most
$1/M$ by the inverse basis matrix, whose norm is at most $|u|+|v|$.
The new torus maps to $Q$ by $z\mapsto P(Mz)$.

For each marked lift $p$ choose $\delta_p$ of modulus at most
$1/(\sqrt2 M)$ so $A p+\delta_p$ goes to the chosen junction, by the
shifted lattice argument of P3-NET. On each disc of radius $s/4$ change
$Az$ to
$$
Az+\chi(4(z-p)/s)\,[\delta_p+(I-A)(z-p)],
$$
using the cutoff of P3-NET and transporting the rule to all translates.
The supports are disjoint. The derivative differs from $I$ by at most
$6\|A-I\|+16/(Ms)\le t$. This smooth local diffeomorphism has degree
one by homotopy to $A$, hence is a diffeomorphism. It is a translation
near each mark. The stretch bound gives distance at most
$\operatorname{artanh}t$. The degree to $Q$ is $4M^2\det A\le
4M^2(1+t)^2\le10^5/(s^2t^2)$ and the cycles are those of P3-TORUS.
Pulling back the new flat metric gives smooth convergence at fixed
marks and $s$ as $M$ grows, also after area normalization.

**⟨1⟩6.** The length comparison holds in genus at least two.

**Proof.** For a nontrivial element of the fundamental group take the
covering cylinder given by the cyclic subgroup it generates. In an
upper-half-plane coordinate the generator is dilation by $e^\ell$
where $\ell$ is the corresponding translation length. The logarithm
identifies this cylinder with a rectangle of width $\ell$ and height
$\pi$ with vertical sides identified. Its core extremal length is
$\ell/\pi$, attained by the flat density and bounded above by integrating
along horizontal circles and applying Cauchy–Schwarz. The marked
diffeomorphism lifts with the same dilatation bound to each covering
cylinder. The density argument in P3-NET ⟨1⟩6 gives the two length
inequalities. Take infima for the systole.

**⟨1⟩QED.** Steps ⟨1⟩1–4 establish the uniform power certificates and
bounds outside genus one, ⟨1⟩5 gives the pointed flat case and ⟨1⟩6
controls degeneration.

## Reading the estimate

For any prescribed finite list, or a family with the same lower bounds,
(1) is independent of the conditioning of an initially supplied
meromorphic function. It uses a **new** choice of that function. The
large constants are upper bounds, far from feasible resource estimates.
For a given map the direct P3-NET certificate can be much smaller.
Construction from hyperbolic chart data uses P3-PEAK, followed by
locating its isolated simple points and reading the edge transports.
Strict slack and interval subdivision suffice with computable compact
charts, derivatives and transition maps, since all zeros are simple
and all grid incidences can instead be recorded by the local disc cuts
of P3-NET. This is not a complexity bound on uniformization or on finding
a presentation of a surface given by an abstract name.
