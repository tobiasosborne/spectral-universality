# P4-CHARGE · Is the Weyl coefficient an independent input?

**Inputs.** Use the raw three-cut observations and frame choices of
[P4-SPIN](spin-sewing.md). Say that a real trial $c$ *passes* when
the tests there hold with its positive geometric multipliers, including
the specified smooth Cauchy test. Use the inverse-pair prescription if
no independent junction factors are supplied. Work with
[P3-TORUS](../phase-03/torus.md) at signature $(4,4,2)$,
[P3-LIFT](../phase-03/lifts.md) ⟨1⟩2 and 4 for the local counts and
metric scaling, [P4-CIRCLE](circle.md), [P4-MOBIUS](mobius.md) and
[P2-R](../phase-02/rectangles.md). No assumed thermal trace formula
or independent charge measurement.

**Output.** At most one real trial passes. The following recipe either
obstructs every such trial or gives the only candidate for (10).
Use the square base experiment $W_4$, rectangles $W_{4m}$ and the
word $W_{\rm rot}$ of P3-TORUS (1) on the index-two lattice
$(1+i)\mathbb Z[i]$. At every passing trial the positive limits obey
$$
 M_m=\lim_{N\to\infty}\frac{W_{4m}}{W_4^m},\qquad
 b=\lim_{N\to\infty}\frac{W_{\rm rot}}{W_4^2},\qquad
 p=\lim_{m\to\infty}M_m^{1/m},\qquad
 \boxed{c=\frac6\pi\log(p/b)},\qquad
 g_0=\lim_{m\to\infty}\frac{M_m}{p^m}.                           \tag{20}
$$
Any unbounded subsequence of rectangle orders suffices in these last
limits. Also $c\ge0$ and $g_0$ is a finite positive integer.
One can omit the rotated square by using the scalar modular turn.
The tests in P4-SPIN still have to pass at this candidate.

**⟨1⟩1.** If a trial passes, the raw quotients at *every* index-$m$
sublattice have limits $Z(\tau_L)/Z(i)^m$ in the constructed theory.

**Proof.** P3-TORUS gives an unramified lift of degree $m$ of the
square base, with the same ordered ramification indices repeated $m$
times. Thus the product of junction divisors cancels in the quotient.
The capped metric in P1-RP (1) is literally the pullback of that on
the base, because the radial profiles are identical in corresponding
germs. P3-LIFT ⟨1⟩4 scales the smooth exponent by $m$.
The change back to area one is constant in flat metrics, with zero
exponent. The terms involving the cap doubles and base degree scale
by the same $m$. Therefore **the whole** $G$ also cancels, at each
trial $c$ and before any limits. Now take (10) at the two fixed words.
The square scalar is strictly positive by the cap and the heat trace
of P4-CIRCLE. Hence the quotient is valid. For the finite spin base
$W_4>0$ also follows from [R1](../replicas.md).

**⟨1⟩2.** The rotated lattice gives $b=1/Z(i)$ and the rectangles
give $M_m=Z(im)/Z(i)^m$.

**Proof.** Complex dilation carries the index-two lattice onto a square.
The rectangle has modulus $i/m$, equivalent by a positive oriented
basis change to $im$. Isometric area-one representatives have the
same scalar. These are particular cases of ⟨1⟩1. They use no other
local indices beyond 1, 2 and 4.

**⟨1⟩3.** P4-MOBIUS gives
$$
 Z(im)=e^{\pi mc/6}\left(g_0+\sum_{\delta>0}d_\delta e^{-2\pi m\delta}\right)
$$
with finite heat traces, $g_0\ge1$ and the sum tending to zero.

**Proof.** Use (7), the cap eigenvalue and (15). The heat sum at one
dominates the remaining series for every $m\ge1$. Thus
$p=e^{\pi c/6}/Z(i)$ and $M_m/p^m\to g_0$. This proves (20) for every
passing trial without a simplicity assumption. The right side uses raw
numbers alone. If any of the required limits or signs fail there is
no passing trial.

**⟨1⟩4.** The coefficient is nonnegative, and if it is zero then the
entire circle has dimension $g_0$.

**Proof.** The area-one metric is scalar under the turn, so
$Z(iy)=Z(i/y)$ at all $y>0$. Negative $c$ would make the left side
tend to zero at $y\to\infty$, whereas the right side is at least
$g_0 e^{\pi c/(6y)}$. At $c=0$ the two limits are $g_0$ and the
whole Hilbert dimension by monotone convergence. Alternatively P2-R
⟨1⟩5–6 recover the spectrum and the shift $c/12$ by the derivative
at the square from the rectangle limits alone. Its hypotheses have
now been derived.

**⟨1⟩QED.** Steps ⟨1⟩1–4 eliminate the trial parameter and identify the
simple-vacuum test $g_0=1$. The logical order is to prove (20) for
**any** passing trial, compute that candidate from the raw data, then
test (10). This reasoning does not use a calibration depending on an
unknown charge in the computation of (20). The scheme excludes area
terms, independent chiral anomalies and nontrivial modular multipliers.
The invisible absolute sphere factor is unchanged by this calibration.
