# P8-POST · Can one certify a particular cluster without a global gap?

[Register](../../dag.md#p8-post) · [Threshold code](certify.py) · [Cluster code](cluster.py) · [Tests](test_cluster.py)

**Inputs.** Take the rational box, monic $P$ of degree $M$ and
rank option of [P8-WIND](wind.md), with feasible spectra as in
[P8-COUNT](count.md). Choose rational $0<2w<c\le1$ and tolerance
$\eta>0$. Use an error $D_*$ from P8-WIND step 1 with $t=c-w$.
Write $I=(c-w,c+w)$ and $\theta=\min(1/2,\eta/(4w))$.
The test assumes no count cap or minimum distinct-level gap.

**Output.** The following finite rational tests, if passed, give the
exact number $d$ of weights in $I$ counting repetitions and, if $d>0$,
their arithmetic mean with absolute error $\le\eta/d$.

1. Require $|P(x)|>(D_*/\theta)|x|^M$ on $|x-c|=w$.
2. Require $P$ to have no roots on the circles of radii $w/2,2w$
   centred at $c$ and the same count $d$ in their open discs.

A separate known distinct-level gap $\ge2w$ on $I$ implies a single
level of multiplicity $d$ when $d>0$. The code implements the count
and mean tests. Step 4 also gives a mathematical test for splitting.

**⟨1⟩1.** Put
$$
 Q_s(u)=(1+u)^M P\left(c+s\frac{1-u}{1+u}\right).
$$
Both tests reduce to rational Hermite signatures.

**Proof.** The leading coefficient is $P(c-s)$. For the first test
check its strict modulus inequality there at $s=w$. Then at $u=iy$
test strict positivity of
$$
 |Q_w(iy)|^2-(D_*/\theta)^2
 \big((c+w)^2+(c-w)^2 y^2\big)^M
$$
over real $y$. This covers the remaining circle. Use P8-WIND step 3.
For the disc tests reject a zero leading coefficient. The transformation
maps $\operatorname{Re}u>0$ onto the open disc, and $Q_s(-1)=(2s)^M$
since $P$ is monic. Divide by the leading coefficient and apply the
vertical-line count of P8-WIND steps 2–4 at zero with error zero
to this polynomial. The polynomial counting argument there needs
only a nonvanishing line. No determinant at $x=0$ is used.

**⟨1⟩2.** All feasible spectra have exactly $d$ weights in $I$ and
none at its endpoints. Write $z_j$ for the $d$ enclosed polynomial
roots and $p_j^I$ for the $d$ true enclosed weights. For each integer
$l\ge1$,
$$
 \left|\sum_j(z_j-c)^l-\sum_j(p_j^I-c)^l\right|
   \le 2\theta l w^l .                                      \tag{1}
$$

**Proof.** The first test gives $|f/P-1|<\theta$ on the central
circle for $f=x^M D(-1/x)$, whose zeros there and inside represent
the weights. The ratio has a single-valued log near the circle
of modulus $\le2\theta$ on it. Use the same homotopy as in
P8-COUNT step 2 for the count. Apply the log integration by parts
of [P8-SEP](separated.md) step 3 with $(x-c)^l$. It requires only
the ratio bound near that circle, without a gap among the enclosed
weights.

**⟨1⟩3.** For $J>l$ use the rational average
$$
 A_l=\frac1J\sum_{u^J=1}(wu)^{l+1}
                   \frac{P'(c+wu)}{P(c+wu)}.
$$
Its absolute error against $\sum_j(z_j-c)^l$ is at most
$2M w^l 2^{-(J-l)}$.

**Proof.** In P8-SEP step 4, replace the numerator power two by
$l+1$. The internal series selects exponents $l+kJ$ of the scaled
root for $k\ge0$. The external geometric series starts with an
inverse power $J-l$ after averaging. The second test bounds the
scaled moduli by $1/2$ inside and below by 2 outside. Take the
constant coefficient modulo $u^J-1$, as there. For $l=1$ choose
$2Mw\,2^{-(J-1)}\le\eta/2$. Add (1), giving mean estimate
$c+A_1/d$ with the promised error.

**⟨1⟩4.** For $d>1$ let $e_l$ be the sum of the two error bounds
for $l=1,2$ with $J>2$. A sufficient test for the existence of
at least two distinct enclosed weights is
$$
 A_2-e_2-(|A_1|+e_1)^2/d>0 .
$$
A corresponding upper bound on the sum of squared deviations from
the true mean is $A_2+e_2-(|A_1|-e_1)_+^2/d$.

**Proof.** The exact sum of squared deviations is the second centred
power sum about $c$ minus the square of the first divided by $d$.
The weights are real, and the rational averages are real by conjugate
symmetry. Apply the triangle inequality. A positive lower bound rules
out equality. A small positive upper bound gives a spread estimate
without identifying exact equality.

**⟨1⟩QED.** Steps 1–3 prove the effective window certificate.
Step 4 gives a one-sided splitting test. The gap conclusion uses that
the open interval has length $2w$. Empty windows and failed tests are
distinct outcomes. No hypothesized rank or gap is inferred by the
[implementation](cluster.py).
