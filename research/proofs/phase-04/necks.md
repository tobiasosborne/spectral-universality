# P4-NECK · How expensive is a near tangency of round boundaries?

**Inputs.** This is a geometric estimate without imported result IDs.
Use the flat plane or the flat cylinder with imaginary period $2\pi i$.
Consider the following domains $P$ with boundary, $0<\epsilon\le1/2$.

1. From $|z|\le 2-3\epsilon/4$ remove the two open discs of radius
   $1-\epsilon$ centred at $-1,1$.
2. In the cylinder $|\operatorname{Re}z|\le t$ with $1/4\le t\le1/2$
   remove the open disc $|z|<t(1-\epsilon)$.

At a round boundary centred at $a$ use the logarithmic collar metric
$|dz/(z-a)|^2$ with the usual angular parameter, and at a straight
boundary the flat metric. The reflection double $\widehat P$ glues
two copies of the domain at each boundary, with opposite orientations.
Write $dA$ and $\nabla$ for the flat area and gradient in the half.

**Output.** One can choose a metric $h=e^{2u}|dz|^2$ on $P$ with the
indicated genuine product collars. Its smooth double $\widehat h$ is
conformal to a reflection-invariant metric $g$ on $\widehat P$ with:

* A bounded number of disjoint standard cylinders of lengths between
  $1$ and $C/\sqrt\epsilon$. After cutting them out, the metrics on
  the remaining pieces, including their standard parametrized collars,
  range over a relatively compact smooth family of **nondegenerate**
  metrics on finitely many fixed topological models.
* With $g=e^{2v}|dz|^2$ in either half, there are bounds
  $$
  \|u\|_\infty+\|\partial_{\bf n}u\|_{L^\infty(\partial P)}\le C,\quad
  \int_P|\nabla u|^2\,dA\le C/\sqrt\epsilon,\quad
  \|v\|_\infty\le C(1+|\log\epsilon|),\quad
  \int_P|\nabla v|^2\,dA\le C/\sqrt\epsilon .                     \tag{56}
  $$
  In particular for the closed Weyl multiplier of
  [P4-frame](../../glossary.md#p4-frame),
  $|L_{\widehat h}(v-u)|\le C_c/\sqrt\epsilon$.

All constants are uniform in the indicated parameter ranges. No
metric on a surface with an actual tangency is used for a scalar.

**⟨1⟩1.** There are finitely many disjoint gap charts and only
quadratic contacts in the limit.

**Proof.** The first domain has three possible contacts, at the middle
and the two outer ends of the real diameter. The second has the two
ends of the hole's real diameter, a fixed distance from any angular
identification. In a translated coordinate $z=x+iy$ in each chart
the two boundaries are portions of
$$
      x-p_j=\kappa_j((x-p_j)^2+y^2),\qquad j=-,+,                \tag{57}
$$
including straight lines when $\kappa_j=0$. A circle with centre
$c_j$ on the horizontal axis has $\kappa_j=1/(2(c_j-p_j))$.
Take $p_-<p_+$ and origin at their midpoint. The gap
$h_0=p_+-p_-$ is $2\epsilon$ at the middle of the first domain,
$\epsilon/4$ at its outer ends, and $t\epsilon$ in the second.
The signed curvature parameters are bounded, with
$\kappa_+-\kappa_-$ bounded below by a positive constant for small
$\epsilon$. This follows at the outer contacts from the smaller
inner radius, at the middle from opposite signs, and at a straight
edge from the nonzero curvature of the hole. In fixed small charts
the two functions $x_j(y)$ have
$x_j=p_j+\kappa_j y^2+O(y^4)$ with all constants uniform.
Their difference is comparable to $\epsilon+y^2$ and
$|x_j'|\le C|y|$. The rest stays separated with smooth convergence
along any sequence on which $t$ converges.

**⟨1⟩2.** A conformal logarithmic density $u$ with the claimed
bounds exists.

**Proof.** Along either side in a gap use the prescribed smooth density
$-\log|z-a|$ or zero, each uniformly bounded with bounded derivatives
there. Interpolate between them by a fixed smooth cutoff of
$(x-x_-(y))/(x_+(y)-x_-(y))$, constant zero or one near the two
sides. Then $|\nabla u|\le C/(\epsilon+y^2)$ in the gap.
The flat transverse width is at most $C(\epsilon+y^2)$, and
$\int_{-1}^1(\epsilon+y^2)^{-1}dy\le\pi/\sqrt\epsilon$.
Outside these charts use a smooth bounded interpolation on separated
collars, matching the exact densities on smaller boundary collars.
There are genuine collars at each fixed $\epsilon$, with no uniform
lower width claimed there. The exact boundary densities also give
the normal derivative bound.

**⟨1⟩3.** A gap embeds a long rectangle in exact conformal coordinates.

> **⟨2⟩1.** There are real $m,d$, $d>0$, with $m=O(\epsilon)$ and
> $d\asymp\sqrt\epsilon$, solving
> $$
>      p_j-m=\kappa_j(d^2-(m-p_j)^2),\qquad j=-,+ .
> $$
>
> **Proof.** Solve in $m,d^2$ at $p_-=p_+=0$ by the implicit
> function theorem. The derivative has rows $(1,\kappa_j)$ up
> to a common sign, uniformly invertible. Subtraction gives
> $d^2=h_0/(\kappa_+-\kappa_-)+O(h_0^2)$.
>
> **⟨2⟩2.** In the variable
> $$
> w=\ell+i\varphi=\log\frac{z-m+d}{z-m-d},\qquad 0<\varphi<2\pi ,
> $$
> the two sides are lines $\ell=\ell_j$ with
> $\ell_j=2\kappa_j d+O(d^3)$.
>
> **Proof.** Substitute (57). The loci of constant absolute ratio
> are circles or lines through the indicated real intercepts, since
> the equations in ⟨2⟩1 make the ratio constant on each of (57).
> At the near intercept its logarithm is
> $2\operatorname{arctanh}((p_j-m)/d)$. The poles $m\pm d$ are
> outside the intervening gap. The real gap at $y=0$ has
> $\varphi=\pi$, with increasing $\ell$ as $x$ increases.
>
> **⟨2⟩3.** For a sufficiently large fixed $C_0$ the rectangle
> $$
>  \ell_-\le\ell\le\ell_+,\qquad
>               C_0d\le\varphi\le2\pi-C_0d                      \tag{58}
> $$
> lies in the gap chart, with a little room in the $\varphi$
> direction. Cutting it out removes the potential contact.
>
> **Proof.** The inverse is $z=m+d\coth(w/2)$. It is injective on
> the rectangle, with $|z-m|\le C/C_0+O(d)$, so it stays in the
> chosen chart for small $\epsilon$. The edges $\ell=\ell_j$
> stay on the near branches of (57), and the intervening strip
> stays between them by injectivity and the real cross-section.
> If remaining gap points were to tend to the contact, their
> $\ell$ would lie between these values and their distance in
> $\varphi$ from $0$ modulo $2\pi$ would be at most $C_0 d$.
> The inverse formula would then bound $|z-m|$ **below** by a
> positive constant, a contradiction. At either end, in coordinates
> $(\ell/d,\varphi/d)$ or $(\ell/d,(\varphi-2\pi)/d)$ the inverse
> tends smoothly to $(a,b)\mapsto2/(a+ib)$ on fixed neighbourhoods
> of $b=\pm C_0$. These end charts are uniformly nondegenerate.
>
> **⟨2⟩QED.** The two vertical edges double across the physical
> boundaries. Scaling the flat $w$ metric by the length factor
> $\pi/(\ell_+-\ell_-)$ gives circumference $2\pi$ and axial length
> $\pi(2\pi-2C_0d)/(\ell_+-\ell_-)\asymp 1/\sqrt\epsilon$.
> A fixed positive standard length can be retained as a product
> collar on each remaining side.

**⟨1⟩4.** The doubled metric $g$ can be chosen with compact
remaining geometry, including the seam parameters.

**Proof.** Use the exact scaled rectangle metrics in ⟨1⟩3 and for
a fixed small extra distance beyond their ends. On the complement
all boundary arcs away from the cuts are circles or straight lines
varying smoothly away from the removed contacts. The limiting
cross-sections and end charts in ⟨1⟩3 are smooth and meet these
arcs orthogonally with fixed positive separation from every other
cut. To make the compactness assertion explicit, identify the
doubled remainder using the end charts near each cross-section and
the analytic reflections in the intervening round or straight
arcs near the old seam. In each such chart the embeddings and
transition maps extend smoothly to $d=0$ on a compact smaller chart.
For the end charts this follows from $d\coth(d(a+ib)/2)$ away
from its poles and the nonzero limit of $(\ell_+-\ell_-)/d$.
Use flat charts away from the seams. Equivalently straighten the
finitely many smoothly varying boundary arcs in disjoint normal
neighbourhoods off the fixed end charts, interpolating their small
normal displacements with cutoffs. The end identifications specify
the angular parameters and the starts of the collars. These
identifications give fixed smooth models along each convergent
parameter subsequence. Choose conformal metrics on the remainders by
a partition of unity in the charts, retaining the fixed product ends,
and average with reflection. Positive sums stay in the conformal
class. The constructions may be taken on finitely many parameter
neighbourhoods of the compact limiting range, each with a smaller
closed parameter range, so all remainders have uniformly bounded
smooth metrics and inverses after identification. For $\epsilon$
away from zero the original families are already compact, and no
long cylinders are necessary.

**⟨1⟩5.** The second density $v$ and the anomaly satisfy (56).

**Proof.** On (58) the logarithmic density is
$$
      v=\log\frac{2\pi d}{\ell_+-\ell_-}
                        -\log |(z-m)^2-d^2|.
$$
The gap bound $|x-m|\le C(d^2+y^2)$ on a small chart implies
$|z-m\pm d|\asymp\sqrt{d^2+y^2}$ there. For example expand the
square and bound the cross term by $2d|x-m|$. Hence
$|\nabla v|\le C/\sqrt{d^2+y^2}$ and
$|v|\le C(1+|\log\epsilon|)$. Integration using the transverse
width in ⟨1⟩1 gives a bounded Dirichlet integral there. On the
remaining charts the bounds follow from ⟨1⟩4. On either half
$R_h dA_h=-2\Delta_{\rm flat}u\,dA$.
The anomaly on the whole double is therefore
$$
 \frac{2c}{24\pi}
 \left(\int_P (|\nabla v|^2-|\nabla u|^2)\,dA
           -2\int_{\partial P}(v-u)\partial_{\bf n}u\,ds\right).
$$
The physical boundary lengths are bounded. Apply the estimates above
and ⟨1⟩2, using $1+|\log\epsilon|\le C/\sqrt\epsilon$.
No boundary formula for a quantum amplitude is involved.

**⟨1⟩QED.** Steps ⟨1⟩1–2 and ⟨1⟩5 control the change of frame.
Steps ⟨1⟩3–4 give the exact product cylinders and compact remainder.
The square-root cost is essential here. A cruder inverse-gap bound
would not give the summable estimate used in repeated squaring.
