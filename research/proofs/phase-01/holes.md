# P1-HOLES · How do local boundary errors enter a closed amplitude?

[Register](../../dag.md#p1-holes) · Proposed conditional implication

**Inputs.** Use [P1-FRAME](frame.md), including exact Hilbert sewing,
its cap phases and fixed smooth metric convention. The calculation
below concerns a continuum regulator. For the word $w$ one may add
$f$ extra regular values distinct from one another and the three
original points, all with disjoint discs in the target. Write $P=3+f$.
The regular values have identity relative permutations. Put the same
product metric as at a junction in each new disc. Index lifted circles
by $i=(p,\gamma)$, including length-one cycles. The **exterior**
outside all discs gives a bounded functional $C_w$ on the Hilbert
tensor product of the circles. Its norm may be bounded using the square
root of the scalar of the reflected double by Hilbert sewing. Let
$A_w=C_w(\bigotimes_i 0_{\ell_i})$ for unit vacua. The one-sheet
exterior and scalar are $C_1,A_1$. Multiple radii and $f$ may change
in a family if the bounds below are checked for those data.

For each type $(p,\ell)$ choose an inner state on a circumference
$2\pi\ell$ circle and a dimensionless cylinder length $T_p\ge0$.
An ordinary physical boundary may require a short fixed starting
cylinder before it gives a Hilbert vector. Include this in the stated
inner vector and count only the **remaining** length in $T_p$.
Assume the state is

$$
 b_{p,\ell}(0_\ell+y_{p,\ell}),\qquad b_{p,\ell}\ne0,\qquad
 y_{p,\ell}\perp 0_\ell,\qquad \|y_{p,\ell}\|\le B_{p,\ell}.
$$

The same data are used for every occurrence, independently on distinct
circles. The vacuum itself with $T_p=0$ is allowed. Take a gap
$\Delta_*>0$ for $D=H+c/12$ on the orthogonal complement of the
vacuum, which exists by [circle](../../glossary.md#circle). Define
$Y_w$ by propagating these states down their cylinders to the exterior
and applying $C_w$. Compare with [P1-BR2](../../glossary.md#p1-br2),
Appendix B.3, for the cylinder convention. The existence of the stated
boundary vectors is a hypothesis.

**Output.** Define the exactly factored numbers

$$
\begin{aligned}
 \lambda_{p,\ell} &= b_{p,\ell} e^{c T_p/(12\ell)},&
 H_w^{\rm loc}&=\prod_i\frac{\lambda_{p(i),\ell_i}}
                               {\lambda_{p(i),1}^{\ell_i}},\\
 d_i &= B_{p(i),\ell_i}e^{-\Delta_* T_{p(i)}/\ell_i},&
 E_w&=\|C_w\|\left(\prod_i(1+d_i^2)-1\right)^{1/2}.
\end{aligned}
$$

The $\lambda$ here may be complex. P1-LOCAL uses only positive
ones. Denote by $E_1$ the same estimate for one sheet. Then
$A_1>0$, $A_w/A_1^n=\mathcal V_w(R)$ of P1-FRAME with only the
original three radii, and, for $u=E_1/A_1<1$,

$$
\left|\frac{Y_w}{Y_1^n H_w^{\rm loc}}-\mathcal V_w(R)\right|
 \le \frac{E_w/A_1^n}{(1-u)^n}
       +|\mathcal V_w(R)|\left((1-u)^{-n}-1\right).              \tag{1}
$$

The right side can use $\|C_w\|/A_1^n$ in place of
$|\mathcal V_w|$. No inverse of an unknown higher genus scalar occurs.

**⟨1⟩1.** Additional regular holes filled by unit vacua do not change
$A_w/A_1^n$.

**Proof.** Each new regular value adds $n$ circles of circumference
$2\pi$, with the same coordinate, collar and cap in every sheet.
Relative to the original capped metric the change can be supported
inside a slightly larger base disc lifted isometrically $n$ times.
The exponent of the smooth closed Weyl change therefore multiplies by
$n$. Each new cap norm in the numerator also occurs in the denominator
with exactly the same exponent. Apply P1-FRAME steps 3–5. In particular
$A_1$ remains strictly positive. Equivalently, if $b$ counts **all**
lifted circles, now $\chi(X)=b-(P-2)n$ and the exponent of $S$ in
$A_w$ is $(1-P/2)n$.

**⟨1⟩2.** On each circle the propagated vector divided by its
$\lambda_{p,\ell}$ is $0_\ell+y'_i$ with $y'_i\perp 0_\ell$,
$\|y'_i\|\le d_i$.

**Proof.** Apply $e^{-T_p H/\ell}=e^{cT_p/(12\ell)}e^{-T_p D/\ell}$
and use the gap. A vacuum-preserving rotation commuting with $D$
has the same estimates.

**⟨1⟩3.** One can write $Y_w=(\prod_i\lambda_{p(i),\ell_i})(A_w+\epsilon_w)$
with $|\epsilon_w|\le E_w$.

**Proof.** The product vector in step 2 has inner product one with
the all-vacuum product and squared norm $\prod_i(1+\|y'_i\|^2)$.
Subtract that product vacuum and use the functional norm. Equivalently
the following sharper estimate is available. For each nonempty subset
$I$ let $C_{w,I}$ be the restriction of $C_w$ to excited factors
exactly in $I$ and unit vacua elsewhere. Then by expanding the product
and using the triangle inequality one may replace $E_w$ by
$\sum_{\varnothing\ne I}\|C_{w,I}\|\prod_{i\in I}d_i$. This can be
smaller when symmetries kill the one-excitation terms.

**⟨1⟩4.** Formula (1) holds.

**Proof.** Apply step 3 also at one sheet. Since $\sum_{i:p(i)=p}\ell_i=n$,
the quotient of the extracted scalars is $H_w^{\rm loc}$. The remaining
quotient is $(\mathcal V_w+\epsilon_w/A_1^n)(1+\epsilon_1/A_1)^{-n}$.
For $|z|\le u<1$, the absolute sum of the nonconstant terms of the
negative binomial series is bounded by $(1-u)^{-n}-1$. This gives (1)
and the stated substitution follows from the unit vacuum norm.

**⟨1⟩5.** The nontrivial local factor in $H_w^{\rm loc}$ per length
$\ell$ is $(b_{p,\ell}/b_{p,1}^\ell)e^{-x_\ell T_p}$. If only
regular additional holes are regulated and the three original types
carry unit vacua with zero added lengths, $H_w^{\rm loc}=1$.

**Proof.** Subtract $\ell$ times the vacuum growth exponent for a
one-sheet cylinder. For $\ell=1$ the whole factor is one.

**⟨1⟩QED.** Steps 1–5 prove the output. For fixed geometry, degree,
number of circles and bounded $B_{p,\ell}$ the absolute normalized
error is $O(\max_i d_i)$ as the nonzero errors tend to zero.
For an increasing number of holes or moving geometry one must check
(1) with its norms, counts and one-sheet value. A fixed positive
gap by itself gives no uniform rate in the cycle lengths.

## Boundary of the claim

No cone transfer has been deduced from lattice energy levels. The
calculation makes precise the factors and errors when inner states
are independent. If the branch centre carries a nontrivial sector with
zero vacuum projection, step 2 cannot start. A product trial vector at
the centres can be replaced by an entangled one only with control of
its all-vacuum coefficient and excited remainder.
