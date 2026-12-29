# P2-G · Can an unknown twist-dependent multiplier be removed?

**Inputs.** Use [P2-trace](../../glossary.md#p2-trace) with arbitrary
allowed shifts, signed spins and positive vacuum multiplicity $g_0$.
Take triples $(m_j,x_j,y_j)$ satisfying [P2-S](sparse.md) (1).
The samples are complex numbers
$$
 V_j=G_j\,Z(x_j+i y_j)/Z_\square^{m_j}.
 \tag{1}
$$
Consider either one of these assumptions.

1. For all sufficiently large $j$, $G_j=G(x_j)$ for an unknown
   complex-valued **real analytic germ** at $0$ with $G(0)\ne0$.
2. The $G_j$ are arbitrary nonzero complex numbers, but also measure
   $V'_j=G_j Z(x_j+2i y_j)/Z_\square^{2m_j}$. The factor must be
   exactly common within each pair after taking the fixed-word limits.
   In [P3-periods](../../glossary.md#p3-periods) the second sample
   doubles $a$ and leaves $b,d$ fixed.

Use P2-S for the decay estimate, [P2-O](orientation.md) for a strict
counterexample, and [P2-R](rectangles.md) for the optional modular
calibration. No regularity of microscopic amplitudes in the number
of copies is assumed.

**Output.** Either assumption determines $Z_\square,\kappa$ and the
whole unshifted joint multiset including $g_0$. With unknown $\lambda$
only the product of the multiplier with $e^{-2\pi i x\lambda}$ is
determined, as a germ in case 1 and on the eventual sampled tail
in case 2. A scalar modular turn fixes $\lambda$ as well. Case 1
fails if real analyticity is replaced by $C^\infty$, even for
unit-modulus factors having the identity Taylor series. Case 2
then still works. The argument does not require the factors to be
close to one.

**⟨1⟩1.** Put
$$
 F(x,y)=1+\sum_{D>0} A_D(x)e^{-2\pi yD},\qquad
 A_D(x)=g_0^{-1}\sum_s g_{D,s}\,e^{2\pi i xs},
$$
where $g_{D,s}$ denotes the count at dimension $D$. Then
$F(x,y)=1+O(e^{-2\pi\delta y})$ uniformly in real $x$ for some
$\delta>0$ as $y\to\infty$.

**Proof.** This is P2-S ⟨1⟩1 at the vacuum with first positive
dimension $\delta$. For a vacuum-only list the remainder is zero.
In particular $F$ has no zeros at sufficiently large heights.

**⟨1⟩2.** In both cases the two absolute scales can be read from
positive magnitudes.

**Proof.** In case 1 put $Y_j=V_j$. In case 2 put $Y_j=V'_j/V_j$
on the nonzero tail. The respective formulas are
$$
 \begin{aligned}
 Y_j &= Z_\square^{-m_j}e^{2\pi y_j\kappa}
     \big[g_0 G(x_j)e^{-2\pi i x_j\lambda}\big] F(x_j,y_j),\\
 Y_j &= Z_\square^{-m_j}e^{2\pi y_j\kappa}
      \frac{F(x_j,2y_j)}{F(x_j,y_j)} .
 \end{aligned}
$$
The last factors after removing the two real scales tend to
nonzero constants. Therefore
$\log Z_\square=-\lim_j\log |Y_j|/m_j$ and
$2\pi\kappa=\lim_j(\log |Y_j|+m_j\log Z_\square)/y_j$.
Write $W_j=Z_\square^{m_j}e^{-2\pi y_j\kappa}Y_j$.

**⟨1⟩3.** In case 1 the whole germ
$H(x)=g_0 G(x)e^{-2\pi i x\lambda}$ is identifiable.

**Proof.** Step ⟨1⟩1 and the angular condition give
$W_j=H(x_j)+o(|x_j|^k)$ for every fixed $k$. Recover the Taylor
coefficients recursively by subtracting lower coefficients and
dividing by $x_j^k$. Real analyticity on a neighbourhood means
that this series equals the actual function for all sufficiently
small real arguments, so division gives the exact $F(x_j,y_j)$
on a tail. This conclusion requires equality to the convergent
series. Agreement to all orders alone would not justify division
at the exponentially small scales of the excited states.

**⟨1⟩4.** In either case one can extract the next term of $F$
without knowing $g_0$.

**Proof.** Suppose $F_<$ contains the constant and all the finitely
many lower terms already found. In case 1 take the residual
$F(x_j,y_j)-F_<(x_j,y_j)$. In case 2 take
$$
 F_<(x_j,2y_j)-W_j F_<(x_j,y_j)
 =W_j(F-F_<)(x_j,y_j)-(F-F_<)(x_j,2y_j).
 \tag{2}
$$
With a least missing dimension $D>0$, either residual equals
$$
 e^{-2\pi y_j D}\big[A_D(x_j)+O(e^{-2\pi\epsilon y_j})\big]
$$
for some $\epsilon>0$ depending on this step. For (2) use
$W_j=1+O(e^{-2\pi\delta y_j})$, the gap to the next dimension
if present, and the extra suppression of $D$ at doubled height.
With no remaining level the residual is eventually zero. Since
$A_D(0)>0$, taking the logarithm of the magnitude gives $D$ by
its exponential rate. After removing that exponential, all Taylor
coefficients of $A_D$ follow as in ⟨1⟩3. They give the power sums
of a finite positive measure on $[-D,D]$ with weights $g_{D,s}/g_0$.
These moments distinguish any two such measures by polynomial
interpolation on the finite union of their supports. Constructively,
the first singular leading moment matrix has a kernel polynomial
of least degree vanishing at all support points, since its quadratic
form sums positive multiples of squared polynomial values. That
degree is the number of distinct points, and solving the resulting
Vandermonde equations gives their weights. This recovers the term
to subtract at both heights and completes the induction.

**⟨1⟩5.** The absolute multiplicities and remaining ambiguity have
the stated form.

**Proof.** Evaluate the recovered sum at $(0,1)$, convergent by
the heat assumption. Then
$$
 g_0=\frac{Z_\square e^{-2\pi\kappa}}{F(0,1)} .
$$
Multiply all relative weights by this number. In case 1 divide
$H$ by $g_0$. In case 2 substitute $F(x_j,y_j)$ back into (1)
on the eventual nonzero tail. These give exactly
$G_j e^{-2\pi i x_j\lambda}$. Changing $\lambda$ by $u$ and
multiplying the factors by $e^{2\pi i x_j u}$ preserves all the
data and the stated regularity. With the scalar turn near the
square, P2-R ⟨1⟩6 fixes $\lambda$ by the signed thermal mean.

**⟨1⟩6.** An unknown smooth phase can erase all orientation information
in the single-height design.

**Proof.** Take the asymmetric ordinary theory $U$ of P2-O ⟨1⟩5 and
its reflection with the same base, energy shift and total counts.
On the path $m=d^3,x=1/d,y=d$ give $U$ multiplier one and its
reflection the phase
$$
 G(x)=F_U(x,1/x)/\overline{F_U(x,1/x)}
 \quad (x>0 \text{ small}),\qquad G(x)=1\quad (x\le0).
$$
The denominator is nonzero near zero by ⟨1⟩1. At derivative order
$k$ each excited term on $x>0$ is bounded, up to a constant depending
on $k$, by
$x^{-2k}(1+D)^k e^{-2\pi D/x}$ since $|s|\le D$.
Splitting off a fixed earlier heat time and part of the gap
exponential shows that every derivative of $F_U(x,1/x)-1$ tends
to zero faster than any power of $x$. The extension of $G$ is
therefore smooth with identity Taylor series and modulus one.
The data in (1) coincide on the tail, despite different signed
spectra. The first finitely many samples can be matched separately
since the assumption is local at zero.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the two inversion statements and
identify the residual scalar freedom. Step ⟨1⟩6 gives the sharp
failure under smoothness alone.

## Scope

An unbranched-lift cancellation or a calibrated frame is one way
to ensure (1). The second design permits arbitrary drift only
when the same factor survives at the two heights. Neither assertion
covers independent unknown factors at every torus. An exact Taylor
series and division by a germ need not yield stable finite procedures.
