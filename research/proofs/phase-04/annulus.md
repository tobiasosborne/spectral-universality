# P4-ANNULUS · Evaluate the Weyl multiplier for two deformed collars

**Inputs.** Use only the sphere value and closed Weyl law in
[P4-frame](../../glossary.md#p4-frame). No representation or result ID
is required. Fix $n\ge1$ integral, $A,B\in\mathbb C$ with
$|A|,|B|<1/4$ and $k=1-AB$. For a complex seam coordinate $\zeta$ define
$$
 X(\zeta)=\zeta(1-A\zeta^{-n})^{1/n},\qquad
 Y(\zeta)=\zeta(1-B\zeta^n)^{-1/n}.                              \tag{22}
$$
Use roots near one. $X$ is defined on a neighbourhood of the closed
exterior of the unit circle including infinity and $Y$ on a neighbourhood
of the closed interior. Let $I$ be the bounded side of $X(S^1)$ in the
$x$-plane, and $O$ the side containing infinity of $Y(S^1)$ in the
$y$-sphere. Include the boundary in each piece. Also let $U_-,U_+$ be
the closed inside and outside discs of the $\zeta$-sphere. Glue by
equal $\zeta$ at the seam in all four pairings below. Use arbitrary
smooth metrics in these conformal classes on the four pieces, all
equal to $|d\zeta/\zeta|^2$ in a seam neighbourhood and fixed on a
given piece across its two occurrences.

**Output.** The four surfaces are smooth spheres, and the precise scalar
multiplying the normalized sewn amplitude is
$$
 \mathcal K =
 \frac{\mathcal Z(I\cup O)\,\mathcal Z(U_-\cup U_+)}
      {\mathcal Z(I\cup U_+)\,\mathcal Z(U_-\cup O)}
        =|1-AB|^{-\frac c6(n-1/n)}.                             \tag{23}
$$
In the numerator's first sphere the coordinate at $x=0$ is sent to
$z=k^{-1/n}x(1-Bx^n/k)^{-1/n}$, and the coordinate $t=1/y$ at the
other pole is sent to $1/z=k^{-1/n}t(1-At^n/k)^{-1/n}$.
No value of a metric amplitude at a singular cone is used.

**⟨1⟩1.** The global coordinates of the denominator spheres are
$x$ and $y$. For $I\cup O$ a global coordinate is
$$
 z=\begin{cases}
  x(k-Bx^n)^{-1/n} &\text{on } I,\\
  y(k-A/y^n)^{1/n} &\text{on } O .
 \end{cases}                                                     \tag{24}
$$

**Proof.** Each map in (22) is injective on the stated neighbourhood
after shrinking it if needed. Equality of images first gives equality
of $n$th powers of the arguments by the fractional linear formula,
then equality by equivariance under the $n$th roots of unity and the
absence of extra zeros or poles there. The derivatives do not vanish.
Thus $X$ identifies the exterior with the complementary disc to $I$
and $Y$ does the same inside for $O$. On $I$, $|x|^n\le1+|A|$ by the
boundary formula, and on $O$, $|1/y|^n\le1+|B|$. All powers in (24)
are unambiguously taken near one. Substituting $x=X(\zeta)$ or
$y=Y(\zeta)$ gives
$$
 Z_*(\zeta)=\zeta(1-A\zeta^{-n})^{1/n}(1-B\zeta^n)^{-1/n}.
$$
The branches agree by continuation from $A=B=0$. Thus $z$ is meromorphic
on the glued sphere with just one simple pole, at $y=\infty$. Its
degree is one. The asserted pole charts follow at once.

**⟨1⟩2.** On a sphere with global coordinate $w$ and smooth metric
$e^{2U}|dw|^2$, put $U_\infty=\lim_{w\to\infty}(U+2\log|w|)$. Define
$$
 P_w(U)=\lim_{R\to\infty}
   \left(\int_{|w|<R}|\nabla U|^2 d^2w-8\pi\log R\right)
       +8\pi U_\infty .
$$
Then $\log\mathcal Z$ equals $cP_w(U)/(24\pi)$ plus a constant
independent of the metric or choice of global coordinate.

**Proof.** Smoothness in $1/w$ gives
$U=-2\log|w|+U_\infty+O(1/|w|)$ with gradient remainder
$O(1/|w|^2)$, proving convergence. For a smooth Weyl increment $v$
the cross term in the change of the integral gives
$-2\int v\Delta U\,d^2w$ and a boundary term tending to $-8\pi v_\infty$.
The latter cancels the last term's change. The remaining Dirichlet
term and curvature density $-2\Delta U\,d^2w$ give exactly the Weyl
law. In each global coordinate compare to the same unit round metric
in stereographic form, whose scalar is one. All values here are
positive.

**⟨1⟩3.** Suppose a patch is re-expressed from coordinate $w$ to
$w'=g(w)$ in another one of the four spheres, with the **same**
metric on the patch. Write $l=\log|g'|$. Its change of contribution
to $P$ is
$$
             \int_{\partial\mathrm{patch}} (l-2U)\,\partial_{\bf n}l\,ds
                                                                    \tag{25}
$$
in the old coordinate, for the finite seam and outward normal. The
boundary derivative times arclength is conformally invariant.

**Proof.** The new exponent composed with $g$ is $U-l$. In two
dimensions Dirichlet energy is conformally invariant and $l$ is
harmonic, so the difference on a common domain is the boundary term
by integration by parts. For an exterior patch,
$g(w)=\alpha w+O(1)$, $l=\log|\alpha|+O(1/|w|)$ and the term from
$\partial_{\bf n} l$ at infinity tends to zero. The new radial
cutoff $R$ pulls back to radius $R/|\alpha|+O(1)$. The resulting
Dirichlet difference $-8\pi\log|\alpha|$ cancels
$8\pi(U'_\infty-U_\infty)=8\pi\log|\alpha|$. The $O(1)$ variation
of the cutoff has vanishing cost by the gradient asymptotics. This
proves (25) also for the unbounded patches.

**⟨1⟩4.** Write $p=\log|X'|$, $q=\log|Y'|$, $r=\log|Z_*'|$ on a
neighbourhood of the seam. A dot denotes the outward radial derivative
in the $\zeta$-plane at $|\zeta|=1$. The sum of the four changes of
$P$ forming (23) is
$$
 \int_0^{2\pi}\big((p-q)\dot r-r(\dot p-\dot q)\big)\,d\theta
        = 2\int_0^{2\pi}(p\dot q-q\dot p)\,d\theta.               \tag{26}
$$

**Proof.** On the unit seam the logarithmic exponent in $\zeta$ is
zero. Thus its expression in coordinates $x,y,z$ has boundary values
$-p,-q,-r$ respectively. For the four transitions $I:x\to z$,
$O:y\to z$, $U_-:y\to\zeta$, $U_+:x\to\zeta$, formula (25) has
the respective integrands
$$
 (r+p)(\dot r-\dot p),\quad
 -(r+q)(\dot r-\dot q),\quad -q\dot q,\quad p\dot p .
$$
The minus outward direction on an exterior domain has been included.
Adding gives the first expression. Differentiating (22) and $Z_*$
gives $Z_*'=k X'Y'$, so $r=p+q+\log|k|$. The constant integrates to
zero against $\dot p-\dot q$ since each has zero mean by the expansions
below. Substitution gives (26).

**⟨1⟩5.** The value in (26) is $-4\pi(n-1/n)\log|1-AB|$.

**Proof.** In polar coordinates $\zeta=\rho e^{i\theta}$ one has
$$
 \begin{aligned}
 p&=\frac{n-1}{n}\sum_{j\ge1}
       \frac{\operatorname{Re}(A^j\rho^{-nj}e^{-inj\theta})}{j},\\
 q&=\frac{n+1}{n}\sum_{j\ge1}
       \frac{\operatorname{Re}(B^j\rho^{nj}e^{inj\theta})}{j}.
 \end{aligned}
$$
For fixed $n$, these series and their first derivatives converge
uniformly on a smaller annulus about one. Orthogonality gives
$\int p\dot q=-\int q\dot p=
\pi(n-1/n)\sum_{j\ge1}\operatorname{Re}((AB)^j)/j$ on the unit
circle. Sum by the logarithm about one. The product is $AB$ and
not a conjugated parameter, since the two angular frequencies have
opposite signs.

**⟨1⟩QED.** The common constant in ⟨1⟩2 cancels in the ratio.
Multiply the result of ⟨1⟩3–5 by $c/(24\pi)$ and exponentiate.
This proves (23) and ⟨1⟩1 gives the coordinate formula. For $n=1$
the multiplier is one, as required for Möbius transformations.
The neighbourhood of zero used here is sufficient for extracting
the brackets. No analytic continuation in the deformation parameters
is required.
