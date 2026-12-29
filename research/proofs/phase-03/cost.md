# P3-COST · What is the sharp dependence on topology and degeneration?

**Inputs.** Let $X$ be **any** connected compact conformal surface with
an oriented topological marking and any finite ordered set $P$ of distinct
points. Require those points to be vertices over the three ordered
junctions. Use [P3-size](../../glossary.md#p3-size) and tolerance $r>0$
in [P3-distance](../../glossary.md#p3-distance). Let $n_{\min}$ be the
least degree admitting such an approximation, allowing arbitrary
ramification and retaining a marking of the source. Use
[P3-LOW](lower.md), [P3-BOUNDED](bounded.md), [P3-CORRECT](correction.md),
the finite local test of [P3-PEAK](peaks.md) ⟨1⟩3–4,
the power-disc argument of [P3-THICK](intrinsic.md) ⟨1⟩1–3,
[P3-NET](net.md), and [P3-GRAPH](graph.md) for the word.
No physical premise. Step ⟨1⟩6 specifies the effective presentation.

**Output.** Simultaneously in genus, marks and distance to the boundary,
$$
\boxed{\quad \tfrac14 e^{-2r}\mathscr L(X,P)
       \ \le\ n_{\min}\ \le\
       10^{1828}\,\frac{\mathscr L(X,P)}{\tanh^2 r} .\quad}              \tag{1}
$$
In the upper bound one can even prescribe the junction of every marked
point, keep its holomorphic germ, use only lengths $1,2,4$ and require
the common passport (2) of P3-NET at a fixed genus and common upper
budget for $\mathscr L$. The upper construction keeps the distortion
bound of P3-NET on the **whole** surface. At fixed accuracy this gives
the correct order up to universal factors in all the moduli and
topological parameters, including simultaneous pinches. It does not
assert optimal dependence on $r\downarrow0$. The large numeric constant
is a proof bound. Actual local data can use much smaller degrees.

**⟨1⟩1.** A positive line bundle of degree proportional to the intrinsic
cost admits approximate peak sections of bounded support in scaled charts.

**Proof.** Write $L_0=\mathscr L(X,P)$ or take any upper bound $L_0$
for this quantity. Choose the integer
$d=\lceil 10^{66} L_0/\pi\rceil$. Use P3-BOUNDED and P3-CORRECT, so
$d\ge10^{24}A/\pi$ and $H=(\pi d/A)h$ has the latter's charts.
Take a maximal $0.4$-separated net in $H$. A ball of radius up to
$1700$ lies in its centred chart of radius 2000, since reaching the
coordinate boundary costs at least $2000 e^{-10^{-12}}$.
Such balls have area between $0.99\pi R^2$ and $1.01\pi R^2$ at
radius $R$, by the length and area comparisons in that chart. The
disjoint radius-$0.2$ balls give fewer than $2\cdot10^7$ net points
within 800 and fewer than $10^8$ within 1600 of any point.
Every point lies in $|v|\le1/2$ of some net chart, and marks are
at mutual distances exceeding ten.

At each centre in its own frame $e$ of P3-CORRECT take
$$
s_a=\chi(v/1000)\,v^a e,\qquad a=0,1,2,
$$
extended by zero. The smooth radial cutoff of P3-NET is one at radii
through $1/4$, zero from $3/4$, and has derivative norm at most four.
Each section has norm at most two since the frame norm differs from
$e^{-|v|^2/2}$ by a factor at most $e^{0.00005}$. The support lies
within scaled distance 751. Its $\bar\partial$ has norm below
$10^{-13000}$, using the same Gaussian for $250\le |v|\le750$,
the derivative bound $4/1000$ and $|v|^a\le750^2$ on the transition.
No transition regions must be disjoint.

**⟨1⟩2.** For every linear combination $s_0$ of these sections with
coefficients of modulus at most one, a holomorphic correction changes
its value in bundle norm by less than $10^{-12000}$ at every point.

**Proof.** The number of terms active at a point is at most
$6\cdot10^7$. Apply P3-CORRECT (2) to $\eta=\bar\partial s_0$ and
subtract the solution. This is a linear choice of correction independent
of the number of net points elsewhere on the surface.

**⟨1⟩3.** A pair of these holomorphic sections can be chosen to
satisfy all the jet conclusions of P3-PEAK in the new charts.

> **⟨2⟩1.** The finite tests can use only coefficients within distance
> $800$ even though the holomorphic corrections are global.
>
> **Proof.** Form two independent sums as in ⟨1⟩2 with independent
> coefficients uniform in the unit disc. In each test chart take
> the **uncorrected** coefficient function $f_0$ in that chart's
> frame and form
> $$
> \widehat f(v)=\frac{1}{2\pi i}\int_{|z|=2}\frac{f_0(z)}{z-v}\,dz,
> \qquad |v|<2.
> $$
> Only the indicated nearby centres enter, by ⟨1⟩1. The contribution
> of the centre itself is exactly its quadratic polynomial. On the
> integration circle the inverse frame norm is less than eight, hence
> $|f_0|<10^9$ by ⟨1⟩1. Derivatives of $\widehat f$ through order
> three are bounded by $12\cdot10^9$ on $|v|\le1$ by differentiating
> the kernel. For the actual corrected coefficient $f$ Cauchy's
> formula holds on the same circle. Thus the difference from
> $\widehat f$ through derivative three there on the unit disc is
> below $10^{-1000}$ by ⟨1⟩2. This estimates holomorphic jets without
> differentiating the correction estimate.
>
> **⟨2⟩2.** The simultaneous lower bounds follow.
>
> **Proof.** Apply P3-PEAK ⟨1⟩3 to the two local Cauchy projections.
> Its inputs are precisely an independent quadratic contribution
> per centre and section, the derivative bound $10^{12}$ and at most
> one mark per test disc. The probability of a failed finite test
> is below $10^{-20}$. By ⟨1⟩1 there are fewer than $10^8$ neighbours
> sharing variables, since sharing requires distance at most 1600.
> Apply P3-PEAK ⟨1⟩4 and the same error margins with ⟨2⟩1.
>
> **⟨2⟩QED.** The resulting corrected sections obey (1) of P3-PEAK
> on the new unit discs, including the individual mark tests.

**⟨1⟩4.** Their ratio gives a degree-$d$ map with a certificate
$\rho=10^{-880}$ of P3-NET.

**Proof.** The common-zero, critical and mark exclusions are exactly
the local argument of P3-PEAK ⟨1⟩5. The line bundle here has degree
$d$, so a fibre has that degree. Apply the coordinate estimates in
P3-THICK ⟨1⟩3, substeps ⟨2⟩1–2, which only use (1) of P3-PEAK
and the radius-one charts. For substep ⟨2⟩3 replace the hyperbolic
length bounds there by $0.99|dv|$ and $1.01|dv|$ in $H$. Leaving a
coordinate disc of radius $R_1=10^{-345}$ about a required point
costs at least $0.99 R_1$, and the smaller radius-$R_1/4$ discs
lie within distance $1.01 R_1/4$ of their centres. They are disjoint
by the same exclusion of other critical points and the mark separation.
The Rouché and flat quotient calculations of P3-THICK are unchanged.

**⟨1⟩5.** The upper and lower bounds in (1) hold.

**Proof.** Take the least even $M\ge4$ with
$M\ge 2\sqrt2\cdot10^{880}/\tanh r$. Then $M\le4\cdot10^{880}/\tanh r$,
and $d\le10^{66}L_0$ since $L_0\ge1$. P3-NET gives $dM^2$ sheets
and all the upper properties. Use $L_0=\mathscr L$ for (1) or a
common $L_0$ for the class assertion. The distortion is measured on
conformal classes and so is unaffected by using $H$ to find the
patches. The lower bound is P3-LOW (2), valid even when arbitrary
other ramification is permitted.

**⟨1⟩6.** The existence proof permits a finite certificate search that
does not require a numerical global correction or random choices.

**Proof.** One sufficient input model supplies a rational upper bound
$L_0$, the compact surface with a computable finite atlas, named
marks, a point $p$ and a computable basis of
$H^0(X,\mathcal O(d p))$ with certified local holomorphic evaluations
and derivatives on compact subcharts. Here computable atlas includes
finite refinement, transition and enclosure operations, and a finite
cut presentation or path lifting for the resulting meromorphic
functions as in P3-NET ⟨1⟩7. Use a rational upper rounding of $d$
within $10^{66} L_0$ meeting the same lower requirement.

Enumerate pairs of sections with rational complex coefficients in this
basis. Test absence of common zeros on the compact atlas, simple zeros
of the Wronskian in disjoint small discs by the argument principle,
and nonvanishing off them by interval refinement. Equivalently stop
isolating after $2d+2g-2$ certified simple points by Riemann–Hurwitz.
Require the marked-point exclusions. For the patch test one may
enumerate disjoint coordinate discs containing just the relevant centre,
with the boundary image outside the closed ordinary output disc of
radius $10^{-871}$ about that centre's image, in the chosen ordinary
target chart. Require the number of preimages inside, with multiplicity,
to equal the central index (compute a winding or argument-principle
count in a pole-free chart). Test clearance from the three cone points.
These are strict tests after shrinking the discs slightly if necessary.
They imply the desired flat certificate by P3-THICK ⟨1⟩2. Discs may
also be represented by piecewise smooth Jordan boundaries in a chart
subdivision, approximating the boundaries constructed in ⟨1⟩4.
Dovetail the tests to avoid waiting on equality cases. Steps ⟨1⟩1–4
give a pair with slack at the smaller ordinary radius. The strict
conditions persist in a neighbourhood of it by simplicity, compactness
and the argument principle. Thus a rational pair and finite certificates
will be found. Read transports as in P3-GRAPH to obtain the permutations.
A slight slack in mesh size permits interval rounding.

**⟨1⟩QED.** The localized construction and Cauchy projections in
⟨1⟩1–3 remove dependence on the worst injectivity radius. The power
patches, degree estimates and search in ⟨1⟩4–6 give the result.

## Consequences and limits

At fixed $r$ the lower and upper orders agree even when many disjoint
curves degenerate at different rates. For a finite list use a common
upper budget, or the sum of the individual costs if each measurement
is counted. For a continuous calibrated scalar a separate modulus of
continuity determines how small $r$ must be. The shape-only cost
does not estimate the cost of obtaining the input atlas, the linear
system, the Weyl factor, the precision of overlaps or the required
spin size. The punctured metric in $\mathscr L$ is an accounting
device. The final surface is smooth and compact, with the marked
points filled.
