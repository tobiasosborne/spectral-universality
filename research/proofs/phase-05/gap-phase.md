# P5-GFUN · Is there one gap deformation even when the hierarchy order drops?

[Register](../../dag.md) · [Two-line convention](two-lines.md) · Proposed

**Inputs.** In [P5-RH](two-lines.md) use the unit-amplitude real family
$$
 h(\lambda)=e^{P(\lambda)},\qquad
 P(\lambda)=\sum_{j=1}^n(-1)^{j+1}t_j\lambda^{2j+1}/(2j+1),
 \qquad t_j\in\mathbb R .
 \tag{1}
$$
The highest nonzero $t_j$ is positive. Write $D(s;\mathbf t)$ for
the resulting squared Hankel determinant. It is positive at all
real cuts by the unitary compression proof of [P5-HIER](hierarchy.md)
⟨1⟩6, which uses only the sign of the leading term. Equivalently
rescale the spectral coordinate by its positive leading scale.
For $s=-x$, $x>0$, set
$$
 B_j={2j\choose j},\qquad Q(v)=\sum_{j=1}^n B_j t_j v^j,
 \qquad Q(y)=x,\qquad T=x\sqrt y,\qquad
 w_j=B_jt_j y^j/x .
 \tag{2}
$$
Use the large positive root $y$ with $Q'(y)>0$. We work uniformly
in either of two regimes with fixed finite $n$.

* All $t_j\ge0$, not all zero, with $T$ sufficiently large. Constants
  in the scaled estimates below depend on $n$ only.
* A compact set with $t_n>0$ bounded below, allowing arbitrary real
  lower times, as $x\to+\infty$. The large positive root exists
  uniquely beyond a common fixed threshold by polynomial dominance,
  and $w\to(0,\ldots,0,1)$ uniformly there.

The choice $t_j=(-1)^{n-j}\tau_j$ corresponds to P5-HIER when
$t_n=1$. Compare [P5-CCG](../../glossary.md#p5-ccg) §4 for
the fixed-degree steepest descent setup. No asymptotic coefficient
is imported.

**Output.** Put $b_j=B_j/4^j$, including $b_0=1$, and $X_0=E_{12}+E_{21}$,
$J=\operatorname{diag}(1,-1)$. In the variable
$\lambda=2i\sqrt y\,z$ define
$$
 \begin{aligned}
 V(z)&=\sum_{j=1}^n\frac{w_j z^{2j+1}}{(2j+1)b_j}-z,\\
 L(z)&=\sum_{j=1}^n\frac{w_j}{b_j}
                   \sum_{k=0}^{j-1} b_k z^{2j-1-2k},\\
 g'(z)&=\sqrt{z^2-1}\,L(z),\qquad g(1)=0 .
 \end{aligned}
 \tag{3}
$$
Use the square root asymptotic to $z$ off $[-1,1]$. After the
deformation below, the normalized matrix
$S=\Psi e^{iTgJ}$, $\Psi=\Gamma e^{-iTVJ}$ in its original regions,
has the jumps, in left-to-right orientation,
$$
 \begin{array}{ll}
 \left(\begin{smallmatrix}0&-1\\1&e^{-2T H(u)}\end{smallmatrix}\right),
      &-1<u<1,\quad g_+(u)=-iH(u),\\
 I+e^{2iTg}E_{21}, &\text{two upper outer rays},\\
 I-e^{-2iTg}E_{12}, &\text{two lower outer rays}.
 \end{array}
 \tag{4}
$$
Outside any fixed small discs about $\pm1$ the exponential entries
are $O(e^{-cT})$ in $L^1,L^2,L^\infty$ with fixed polynomial
weights at infinity. All estimates are uniform as specified,
including on faces of the nonnegative coefficient simplex.
The two endpoint maps for Airy matching are uniformly regular.

**⟨1⟩1.** The function $g$ is single-valued, odd and
$g(z)=V(z)+O(z^{-1})$. Explicitly,
$$
 g(z)=(z^2-1)^{3/2}\sum_{j=1}^n
 \frac{w_j}{(2j+1)b_j}
 \sum_{k=0}^{j-1}(2k+1)b_k z^{2j-2-2k}.
 \tag{5}
$$
Moreover
$$
 [z^{-1}]\,(V-g)=-\tfrac12\sum_j \frac{j w_j}{j+1},\qquad
 H(0)=\sum_j \frac{2j w_j}{2j+1}.
 \tag{6}
$$

**Proof.** Each term of $\sqrt{z^2-1}L(z)$ has a primitive
$(z^2-1)^{3/2}$ times a polynomial in $z^2$, vanishing at $1$.
$L$ is the polynomial part of $V'/\sqrt{z^2-1}$ at infinity
by the binomial series. The $z^{-1}$ coefficient of this quotient
is $\sum w_j-1=0$. Hence $V'-g'=O(z^{-2})$, and oddness removes
the integration constant. The polynomial part of
$V/(z^2-1)^{3/2}$ gives (5) since the coefficients of
$(1-t)^{-3/2}$ are $(2k+1)b_k$. The $z^{-3}$ coefficient of
$V'/\sqrt{z^2-1}$ is
$\sum w_j b_{j+1}/b_j-1/2=\tfrac12\sum j w_j/(j+1)$.
Integrate at infinity for (6). At zero use the upper branch in
(5) and $(2j-1)b_{j-1}=2j b_j$.

**⟨1⟩2.** On $-1<u<1$ one has
$H(u)\ge c(1-u^2)^{3/2}$. The function
$\zeta_0=(3g/2)^{2/3}$, positive to the right of $1$, is
holomorphic and conformal on a common disc there. With
$L_1=L(1)$,
$$
 L_1=2\sum j w_j=\frac{2yQ'(y)}x,\qquad
 L'(1)=2\sum \frac{j(4j-1)}3 w_j
       =L_1+\frac{8 y^2 Q''(y)}{3x}.
 \tag{7}
$$

**Proof.** In (5) each polynomial factor contributed by a simplex
vertex has all positive coefficients including its constant. This
gives the lower bound on the simplex and throughout a sufficiently
small real neighbourhood of the last vertex within $\sum w_j=1$.
The sums in (7) follow by induction in $j$, using
$b_j/b_{j-1}=(2j-1)/(2j)$ in (3). For example for the vertex
polynomial $L_j$ one has
$L_{j+1}=(b_j/b_{j+1})(z^2 L_j+z)$.
Locally $g=(2\sqrt2/3)L_1(z-1)^{3/2}(1+O(z-1))$,
with $L_1$ bounded above and away from zero. The analytic factors
have uniformly bounded derivatives on a smaller fixed disc by
(5) and compactness. Shrink the disc so that the derivative of
$\zeta_0$ differs from its value at one by less than half that
positive value. This gives uniform injectivity and inverse bounds.
Reflect for $-1$.

**⟨1⟩3.** For a sufficiently small fixed $\eta>0$ the right outer
rays $z=1+r e^{\pm i\eta}$, $r>0$, obey
$\pm\operatorname{Im}g(z)\ge c r^{3/2}$, with the corresponding
bounds on their reflected left rays.

**Proof.** On the upper ray the arguments of $z$ and $z+1$ lie
between $0$ and $\eta$. In each positive monomial of (3) the
argument of $g'(z)e^{i\eta}$ lies between $3\eta/2$ and
$(2n+1)\eta$. Choose $(2n+1)\eta<\pi/2$. The imaginary part
is bounded below by $c\sqrt r$ since $|z|,|z+1|\ge1$, uniformly
on the simplex. Near the last vertex the last polynomial majorizes
every lower one in absolute size there up to a constant by the
highest monomial and the same small-angle bound, so the estimate
persists for sufficiently small negative lower weights. Integrate
from one. Use conjugation and oddness on the remaining rays.

**⟨1⟩4.** Equation (4) follows by contour deformation.

**Proof.** In the new coordinate $(P+x\lambda)/2=-iTV(z)$.
The original lines become horizontal lines, oriented left to right.
$\Psi$ has constant lower jump $I+E_{21}$ on the upper contour and
upper jump $I-E_{12}$ on the lower. Continue analytically with these
constant factors to put the contours along the four rays of ⟨1⟩3
and together on $[-1,1]$. For each fixed parameter this preserves
the normalized expansion outside the swept wedges. Inside the
exterior swept wedges the correction to the normalized matrix
decays faster than any power at infinity. Indeed the largest
nonzero positive degree in $V$ gives the sign of
$\operatorname{Im}V$ between the horizontal end and the small-angle
ray on that side. The imaginary part of each lower real odd monomial
is bounded by a constant times the angular distance from the real
axis times its radial power. Thus at large radius the leading term
dominates even at the horizontal edge. This last assertion needs
no common dominance radius when a coefficient tends to zero.
Uniform estimates after deformation use ⟨1⟩2–3 instead.

On the segment the jumps multiply in order from below, giving
$(I-E_{12})(I+E_{21})$. For $S$ multiply this on the left by
$e^{-iTg_-J}$ and on the right by $e^{iTg_+J}$, with
$g_-=-g_+=iH$. Off the segment conjugate by the phase. This gives
(4). The frames are bounded at each endpoint for fixed parameters
by the continued regular original frames and the bounded local
exponential factors. At infinity $S=I+O(1/z)$ by ⟨1⟩1.

**⟨1⟩QED.** The algebraic phase and endpoint properties are
⟨1⟩1–2. The bounds in ⟨1⟩2–3 give the exponential norm estimates
for (4), obtained in ⟨1⟩4. In comparing formal coefficients of
$\Gamma$ and $S$ one may take any common unswept direction, for
example the positive imaginary $z$ axis. At $z=0$ the original
middle region is recovered from the upper bank of the combined
segment by right multiplication by $(I+E_{21})^{-1}$ before
undoing the original exponential. This marking matters for the
two individual Hankel determinants.
