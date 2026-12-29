# P3-ACTION · Which actions on dessins respect the observations?

**Inputs.** Use ordered, possibly disconnected covers and
[P3-TRIPLE](triples.md). Consider a permutation of their isomorphism
classes, with a stated action on any extra labels. For a finite
identity fix equal degrees and test **all** complex spin tensors with
all arc dimensions at least that degree. For local calibration allow
independent nonzero scalar factors per sheet and per junction and
cycle length as in [P3-LIFT](lifts.md). For absolute calibrated data
use an oriented unpointed scalar of [P4-frame](../../glossary.md#p4-frame),
depending in the reference metric only on the source, multiplicative
and conjugated on reflection. Universality over probes includes the
families of [P3-PRODUCT](products.md) at arbitrarily high rank. For
the arithmetic conclusions use [SV](../../glossary.md#sv), Propositions
1.2 and 1.4 and Theorem 1.6, and [P3-JOINT](joint.md). Fix an embedding
of the algebraic closure into $\mathbb C$.

Use one convention throughout a tested action. The linear convention
asks for equality, the antilinear convention for complex conjugation
of the scalar. These are assertions about **values**, not merely
equality of the sets of allowed values. No action on arbitrary complex
numbers by a field automorphism of $\overline{\mathbb Q}$ is presumed.

**Output.** The following are exact tests, with the data indicated.

| Data tested | Linear preservation criterion |
|---|---|
| Every finite overlap at fixed degree in the stated range | Same ordered cover class |
| Formal sheet and cycle monomials | Same degree and ordered passport |
| Every calibrated closed scalar including the probe families | Same multiset of oriented positive-genus source classes |
| Every product ratio of those scalars where defined | Same signed multiplicity vector of positive-genus classes |

For antilinear preservation compare to the **reflected** class instead,
using reflection-compatible local factors for a statement about values
rather than the exponents. A symmetry of the projected transfer problem
must also transport the projections and flag weights, or the claimed
identities of weighted sums must pass the coefficient test in ⟨1⟩3.

All absolute Galois elements pass the formal cycle and covering-functor
tests. On a nonconstant continuous closed amplitude at **any fixed genus**
only identity and possibly ordinary conjugation can act by either scalar
rule on every dessin. Under the universal probes the only linear Galois
element is identity, and the only antilinear one is conjugation. This
last restriction already holds testing only unramified lift ratios.
Step ⟨1⟩7 gives an explicit eight-sheet failure under a single positive
central charge trace law.

**⟨1⟩1.** The first two criteria hold.

**Proof.** By P3-TRIPLE ⟨1⟩1,6,8 the finite functions for distinct
classes are independent, with reflection exactly conjugating the
value. Independent multiplicative variables detect their exponents
by varying one positive real variable at a time. This gives the
passport including fixed points, which are also determined from
degree and nontrivial cycles if their factors are fixed to one.
For arbitrary complex factors formal equality under reflection does
not conjugate numerical phases unless the frame says so.

**⟨1⟩2.** The last two criteria hold.

**Proof.** The stated class equality suffices by multiplicativity and
the reference metrics. P3-PRODUCT ⟨1⟩3–4 shows necessity, even allowing
a proportionality constant independent of the target metric and skew
coupling at each sufficiently high fixed probe rank. A connected
degree-$m$ lift ratio with positive-genus base has vector $[Y]-m[X]$.
For $m>1$ this determines both oriented isomorphism classes. Neither
this ratio nor an absolute unmarked value chooses a particular
projection or a basis of cycles.

**⟨1⟩3.** For a finite weighted sum of product ratios with coefficients
independent of the probe, equality for all such probes is equivalent
to equality of the total coefficient at each formal signed vector.

**Proof.** Clear the monomial denominators. They are nonzero on a
common nonempty open parameter set at each rank by (1) of P3-BOSON
at $B=0$. Group equal products and use P3-PRODUCT at a sufficient
rank. Conjugate the coefficients as well under an antilinear rule.
For a weighted pushforward on the full covering category, transporting
projections and their automorphisms gives these equalities whenever
the source data are respected. Without a marked category the scalar
criterion need not detect permutations among equal vectors.

**⟨1⟩4.** Coefficient conjugation by any
$\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$ preserves
the algebraic covering operations here.

**Proof.** By SV use Belyi pairs over the algebraic closure and their
maps over the ordered sphere. Applying $\sigma$ is an equivalence with
inverse $\sigma^{-1}$. It preserves degrees, local orders, disjoint
unions, arrows, deck groups, all intermediate factorizations and which
of them are unramified. In particular it transports the finite sets
counted in P3-LIFT (3) and all their nested versions. An unramified
lift of a Belyi map is again Belyi, and the projection is an arrow of
these pairs. Ordinary conjugation $c_\infty$ is precisely reflection
in the real decomposition. Conjugation of the unmarked algebraic
source is well defined up to complex isomorphism as well. A complex
isomorphism of smooth projective curves is algebraic, and its rational
functions and those of its inverse involve only finitely many complex
coefficients. The equations for the maps and their mutual inverse
relations, with nonzero denominators as open conditions, have a
solution over the algebraic closure by the Nullstellensatz. The rational
inverses extend on smooth projective curves.
Positive real local factors depending only
on the cycle data are unchanged. This says nothing about isometries of
the source metrics, the value of the Weyl integral, or the renormalized
amplitude.

**⟨1⟩5.** Suppose a fixed genus has a nonconstant continuous amplitude
$Z$ of the oriented source. For $\sigma\notin\{1,c_\infty\}$ the
assignment $X\mapsto Z(\sigma X)$ on algebraic source classes has no
continuous extension even at one point of moduli.

**Proof.** By P3-JOINT with embeddings $1,\sigma$, approach that point
by sources whose conjugates approach either of two curves with distinct
values. Moduli is first countable here, or take the shrinking parameter
neighbourhoods in P3-JOINT ⟨1⟩3. This gives different limits.
In particular neither $Z(X)$ nor $\overline{Z(X)}$ can be that
assignment on every algebraic curve. Even the relation of choosing
either value separately at each curve would force the entire range
to lie in a two-point set by joint density. For continuous amplitudes
on the connected moduli spaces that forces constancy.

**⟨1⟩6.** Under the universal probes, the stated linear and antilinear
Galois groups reduce to the respective single elements, also for
lift ratios. Even requiring a Galois action merely to commute with
dessin reflection leaves only $1,c_\infty$.

**Proof.** For $\sigma$ outside that pair, P3-JOINT gives an algebraic
torus whose $\sigma$-image is isomorphic neither to it nor to its
reflection. Use disjoint neighbourhoods of the relevant classes.
Conjugation itself moves some algebraic tori to different oriented
classes. For instance a torus with periods $1,\tau$ with
$0<\operatorname{Re}\tau<1/2$ and $\operatorname{Im}\tau>1$ is not
equivalent to its reflected modulus $-\bar\tau$. A modular transformation
preserving this height has denominator $c\tau+d$ of norm one, hence
$c=0$ and it acts by an integer shift. The strict conditions describe
an open set and one uses single-slot density. Steps ⟨1⟩1–2 now give
the assertion. For ratios alone take multiplication by two on an
algebraic elliptic curve with an algebraic origin, followed by any
of its Belyi maps. The degree-four projection survives under $\sigma$.
Its vector is $-3[X]$ and still distinguishes the oriented class.

This also proves faithfulness of the action on dessins. Consequently
commuting with reflection on dessins implies commuting with $c_\infty$
in the Galois group. The real algebraic subfield is then preserved.
Every field automorphism on this subfield preserves order because
positives are exactly nonzero squares. Fixing the dense rationals it
fixes the subfield pointwise, leaving only the choice of sign of $i$.
The converse is immediate.

**⟨1⟩7.** There is an explicit strict inequality for a conjugate pair
without varying the theory.

> **⟨2⟩1.** Take
> $$
> X_\pm:\ y^2=x(x-1)(x\mp\sqrt2),\qquad f_\pm=x^2(2-x^2)
> $$
> on the smooth compact completions. Their common ordered passport is
> $(4\,2\,1^2,\ 4\,2^2,\ 8)$ in cycle notation.
>
> **Proof.** The double cover by $x$ branches at $0,1,\pm\sqrt2,\infty$
> with the chosen sign. The rational polynomial has derivative
> $4x(1-x^2)$ and $1-f_\pm=(1-x^2)^2$. Multiply local indices at the
> preimages of $0,1,\infty$ to get the passport. The double cover has
> genus one by Riemann–Hurwitz. The two pairs are exchanged by extending
> the nontrivial embedding of $\mathbb Q(\sqrt2)$.
>
> **⟨2⟩2.** The two sources have rectangular periods with heights
> $y_+>y_->1$.
>
> **Proof.** Permuting the four points of a Legendre double cover
> changes the fourth coordinate by the six cross-ratio transforms.
> Equivalently apply $x\mapsto 1-x/\sqrt2$ to the first set and
> $x\mapsto 1/(1-x)$ to the second. The new fourth coordinates are
> $t_+=1-1/\sqrt2$ and $t_-=1/(1+\sqrt2)$, with
> $0<t_+<t_-<1/2$. For the branch set $0,t,1,\infty$, lift the intervals
> $[0,t]$ and $[t,1]$ out and back on opposite sheets. At their unique
> intersection $t$ they are transverse by the square-root chart, so
> give an integral homology basis. Integrate
> $dx/\sqrt{x(x-1)(x-t)}$ on it. The two periods have real and imaginary
> directions and absolute values $4K(t)$ and $4K(1-t)$, by substituting
> $x=t\sin^2\theta$ in the first integral and
> $1-x=(1-t)\sin^2\theta$ in the second, where
> $K(t)=\int_0^{\pi/2}(1-t\sin^2\theta)^{-1/2}\,d\theta$.
> This nonvanishing holomorphic differential identifies the torus with
> the quotient by its period lattice by integration (the map is locally
> unramified and surjects on integral homology, hence has degree one).
> The positive height $K(1-t)/K(t)$ decreases strictly by the integrand.
>
> **⟨2⟩3.** Assume [circle](../../glossary.md#circle), $c>0$,
> scalar inversion $Z(iy)=Z(i/y)$ and the flat trace law in the stated
> frame. Then $Z(X_+)>Z(X_-)>0$.
>
> **Proof.** At $y=1$ the first derivative is zero by inversion.
> The second derivative is strictly positive by the heat sum, since
> each contribution is nonnegative and the vacuum has energy $-c/12$.
> Differentiation is justified locally by an earlier finite heat time.
> Apply ⟨2⟩2.
>
> **⟨2⟩QED.** The conjugate passports in ⟨2⟩1 have different real
> calibrated values by ⟨2⟩2–3. Even their multiplication-by-two
> ratios, the inverse cubes, differ.

**⟨1⟩QED.** The exact criteria are ⟨1⟩1–3. The algebraic action in
⟨1⟩4 and the obstructions in ⟨1⟩5–7 prove the remaining assertions.

## Scope

All obstructions concern specified fixed frames or ratios. A given
theory can be parity invariant, or constant on a restricted set of
sources. Relabelling an experiment and relabelling a theory are different
questions. A multiplier allowed to depend arbitrarily on the unknown
amplitudes would not be a normalization test. No arithmetic transformation
of dynamical data, metric uniformizations or arbitrary complex spins
is used.
