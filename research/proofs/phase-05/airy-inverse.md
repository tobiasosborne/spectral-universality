# P5-AIRY · Can singularities at one coupling recover an entire spectral measure?

[Register](../../dag.md) · [Interfaces](INTERFACE.md) · Proposed

**Inputs.** In [P5-weight](../../glossary.md#p5-weight) fix the origin,
scale and orientation of the Airy coordinate. Fix **one known**
$a_*\in\mathbb C^\times$. The unknown is any complex measure $\mu$
with one finite positive exponential tilt, whose exponent need not be
known. The singularity input is the full complex zero divisor in $s$
of $D(s)=\mathcal D_\mu(s,a_*)$. Equivalently give all poles and
residues of $D'/D$. A second input option gives exact $D$ values at
any real cut set with a finite accumulation point. In either version
membership in the model is assumed for recovery and can be tested by
reconstruction and comparison.

Use [P5-AENT](airy-growth.md), [P5-GL](triangular.md),
[P5-POS](airy-positive.md), [P5-TILT](airy-transform.md) and
[P5-SPARSE](sparse.md). For the application only, compare
[KR](../../glossary.md#kr) §5.3, (5.39)–(5.42) with
[charge](../../glossary.md#charge). No scaling-limit theorem is a
premise.

**Output.** These data determine $\mu$ as a measure. Conversely $\mu$
constructs the normalized entire determinants for **all** $s,a$, their
singularities, and the triangular wave in (5) below. This includes
continuous weights, atoms and signed mixtures. There is no measure
gauge in the fixed coordinates. The inverse remains unique when two
candidate divisors disagree at $N(R)$ distinct sites in $|s|\le R$
satisfying either of the following bounds.

* With respective finite tilts $b_1,b_2>0$,
  $\limsup N(R)/R<\min(b_1,b_2)/(2\pi)$.
* With both supports bounded below,
  $\limsup N(R)/R^{3/2}<2/(3\pi)$.

Only the power $3/2$ in the second test is claimed sharp. Both are
uniqueness results for possible completions. No rate for decoding a
corrupted table is claimed.

**⟨1⟩1.** Recover $D$ and $h=D'/D$.

**Proof.** The log derivative of an entire function has a simple pole
of residue equal to the order at each zero. The order bound and
normalization $D(+\infty)=1$ in P5-AENT remove the unit. The value
option uses the identity theorem. A third equivalent option within
the model is the principal parts of $-(\log D)''$ at all its poles,
since a zero of order $k$ gives exactly $k/(s-p)^2$ there.

**⟨1⟩2.** On a sufficiently far right quadrant the kernel
$F=a_*L_\mu$ is uniquely determined by $h$.

**Proof.** The Airy equation gives
$$
 (\partial_x^2-\partial_y^2)F(x,y)=(x-y)F(x,y).
 \tag{1}
$$
In (2) of P5-AENT use $t=b/2$ and insert up to two powers of the
contour variable. This bounds all the required derivatives by
$C e^{-b(x+y)/2}$ and justifies (1) by dominated differentiation.
The symmetric kernel in unshifted coordinates satisfies P5-GL (1)
with $V(x)=x$ for every sufficiently large $S$. Its compressed
determinant is $D$ by translation. In particular P5-GL (5) becomes
$$
 U(p,d)=h(p)-2\int_0^d\!\int_p^\infty
 (e+h'(q-e))U(q,e)\,dq\,de ,
 \qquad K(x,y)=U((x+y)/2,(y-x)/2).
 \tag{2}
$$
Use its factorially convergent iteration and P5-GL (6). The iteration
itself uses only $h$ and the fixed background. If tail bounds are
unknown, take integer $S\to+\infty$ beyond the last real zero. Every
sufficiently large $S$ gives the same answer on overlaps after
reconstruction. For comparison of two measures choose $S$ large for
both.

**⟨1⟩3.** Recover $\mu$ and all other determinants.

**Proof.** Divide by $a_*$ and continue $L_\mu$ separately in each
argument from the open real quadrant using P5-AENT ⟨1⟩2. Apply the
row inverse P5-POS (3) and divide on the indicated open cover.
Alternatively, if an admissible tilt is specified, continue only
the diagonal, and use P5-TILT (2) and (4). In either version the
spectral integral and trace-class determinant now construct every
$\mathcal D_\mu(s,a)$, locally uniformly by P5-AENT. This also gives
a range criterion for candidate data. Require the operations to
exist for some tail as above, a resulting measure with a finite tilt,
and the reconstructed scalar to reproduce the input. The comparison
is necessary for arbitrary candidate tables. The algorithm does not
require any unmeasured coupling value for inversion.

**⟨1⟩4.** The two sparse uniqueness bounds hold.

**Proof.** For the general case P5-AENT ⟨1⟩2 bounds $D-1$ on unit
discs about large positive $x$ by $O(e^{-bx})$. Cauchy's inequality
gives the same bound on $D'$ at $x$. Apply P5-SPARSE with
$\alpha=1$, $m=2$, $\beta=\min(b_1,b_2)$. In the lower bounded case
use $t=\sqrt x$ in P5-AENT (2) for $|s-x|\le1$ and
$M_{2t}\le e^{(2t-b)B}M_b$ once $2t\ge b$. Squaring and integrating
gives
$$
 \log\|L_{\mu,s}\|_1\le -\tfrac43 x^{3/2}+O(\sqrt x+\log x).
 \tag{3}
$$
Use the determinant bound $|D-1|\le e^{|a_*|\|L_{\mu,s}\|_1}-1$
and Cauchy's inequality again. Apply P5-SPARSE with $\alpha=3/2$,
$m=3$, $\beta=4/3$. In either case equality of the two scalars gives
equality of measures by ⟨1⟩2–3.

**⟨1⟩5.** The power in the second bound cannot be raised. Real cut
divisors by themselves can even be empty for distinct admissible
occupation weights.

**Proof.** Compare $\mu=0$ and $\mu=\delta_0$. The latter gives
$$
 D(s)=1-a_*\int_0^\infty\operatorname{Ai}(s+u)^2\,du .
 \tag{4}
$$
It is nonconstant by differentiation. Its log maximum on $|s|\le R$
is $O((1+R)^{3/2})$ by using $t=\sqrt{1+R}$ in P5-AENT (2) directly
in (4). The zero count is $O((1+R)^{3/2})$ by the circle mean
argument in P5-DIV ⟨1⟩2 (or the same estimate with growth power
$3/2$ and a regular centre). Thus arbitrary errors at this order can
hide a different measure. For the real-zero assertion choose any two
different densities on $[0,1]$ in $[0,\epsilon]$, zero elsewhere,
where $0<\epsilon<\min(1,1/|a_*|)$. P5-POS bounds the operator norm
by $\epsilon$ at every real cut. Neither scalar then has a real zero.

**⟨1⟩6.** The inverse gives a family of normalized waves on the right,
$$
 \psi_r(x)=\operatorname{Ai}(x+r)+
 \int_x^\infty K(x,y)\operatorname{Ai}(y+r)\,dy,\qquad
 \psi_r''=(x+r-2h'(x))\psi_r .
 \tag{5}
$$

**Proof.** Apply P5-GL (2) to the Airy function for any fixed
$r\in\mathbb C$. The estimates of P5-AENT ⟨1⟩1 apply uniformly for
$r$ in compact sets. The integral fixes a normalization without
specifying Stokes jumps in another variable.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the two directions, ⟨1⟩4–5 the
sparse and negative statements, and ⟨1⟩6 the wave reconstruction.

## Information and physical scope

* An uncalibrated coupling identifies $a_*\mu$ only. At $a_*=0$
  every determinant is one. Changing $s$ to $s+d$ is exactly translation
  of the spectral measure by $r\mapsto r+d$ for real $d$.
* For VII the pure-wall hypothesis is
  $d\mu=\mathbf1_{r\ge0}e^{-4\kappa^2 r}dr$, $\kappa>0$. In this
  model even the limiting gap probability ($\zeta=0$) as a function
  of the cut determines the entire continuous profile and tests this
  functional form. For example $m(0)=(b+4\kappa^2)^{-1}$ in P5-TILT.
  A fit to $m(0)$ alone does not test the profile. Fix each real cut
  and physical $|\zeta|\le1$ before taking the limit. Analytic
  continuation refers only to the limiting model. Prediction of the
  other one-copy counts uses the model across probes. Charged lifts
  require extra information as in [Phase VII](../phase-07/INTERFACE.md).
* In a fixed frame the resulting scalar is real on real $s,a$ for
  real $\mu$, by conjugation of the kernel. For VI the occupation
  criterion is precisely P5-POS (1). Neither this criterion nor (5)
  equates a spectral shift with a physical charge or a sheet label.
