# P8-NET · Can a finite replica grid give exponential accuracy in its mesh parameter?

[Register](../../dag.md#p8-net) · [Geometry](../phase-03/net.md) · [Sphere comparison](../phase-04/annulus.md)

**Inputs.** Let $X$ be a **closed** connected smooth oriented
conformal surface with metric $h$. Use a geometric
[P4-representation](../../glossary.md#p4-representation) in
[P4-frame](../../glossary.md#p4-frame) with ordinary positive
Hilbert gluing, standard collars, and $0\le c\le c_+$.
Take a [P3-NET](../phase-03/net.md) degree certificate
$\pi:X\to Q$ of degree $d$ with $s=2d+2g-2$ simple ramification
points, no auxiliary marks, and common positive base-disc radius
$r$. Shrink the discs slightly if necessary to have collars on
both sides. At a critical point choose a flat lift $w$ in $Q$
and a source coordinate $\zeta$ such that
$w=w_i+r\zeta^2$, $|\zeta|\le1$. Source discs are disjoint.
Images of different discs need not be disjoint.

Keep the complement $F$ of the open discs, given *input* circles
at their boundaries and a fixed compatible metric logarithmic in
$\zeta$ there. Fill with standard radial caps $U_-$ of state
$\lambda\Omega$, $\lambda>0$, $\|\Omega\|=1$, as in
[P4-CIRCLE](../phase-04/circle.md) step 5. The filled metric is
$h^*=e^{2\sigma}h$. Require the positive frame factors below with
certified errors and a bound
$$
 B_X\ \ge\ e^{-L_h(\sigma)}\lambda^s\|T_F\|_{\rm HS}.          \tag{1}
$$
This is an exterior norm, not a modulus of continuity over moduli
space. Each closed grid value below needs a calibrated box from
its own word. No assumption of exact analytic dependence on a
lattice spacing is used. Numerical costs for supplying the
geometric presentation and frame factors are separate.

**Output.** For any integer $m\ge1$ choose an even $M$ with
$$
 M\ge\max(4,8\sqrt2\,m/r),\qquad n=dM^2 .
$$
At most $(2m)^{2s}$ oriented words of degree $n$, **all in the
same passport** of P3-NET (2), suffice for the following estimate.
Put $H_0=0$, $H_j=\sum_{i=1}^j1/i$,
$$
 L_m=e^{1/4}(1+H_{m-1}/2),\qquad
 \delta_m=L_m^2\,16^{-m}(4/3)^{c_+/8}.
$$
If each normalized value (4) below has additive error $\le u$,
then an explicit weighted sum has error against $\mathcal Z(X,h)$
at most
$$
 B_X\big[(1+\delta_m)^s-1\big]+L_m^{2s}u .                   \tag{2}
$$
Include any rounding of the sum or weights as an extra error.
At fixed certificate, norm and charge bound the maximum copies
therefore suffice at order $O(1+\log^2(1/\epsilon))$ for
error $\epsilon\downarrow0$, with $u$ reduced by the displayed
amplification. The number of words is polynomial in $\log(1/\epsilon)$
at **fixed** $s$. This is a joint interpolation result. The single nearest
value instead has the direct $O(1/M)$ error estimate from (3)
by $\|f(A)-\Omega\|^2=(1-|A|^2)^{-c/4}-1$.

**⟨1⟩1.** Each disc may be replaced independently by the bounded
side $I(A)$ of
$$
 x=X_A(\zeta)=\zeta(1-A\zeta^{-2})^{1/2},\qquad |\zeta|=1,
 \qquad |A|\le1/8,
$$
glued by the same $\zeta$. It carries a proper degree-two map
$w=w_i+r(x^2+A)$ to the old target disc, with critical value
$w_i+rA$. Give it any smooth compatible metric equal to
$|d\zeta/\zeta|^2$ near the seam, using $U_-$ for $A=0$.

**Proof.** The root near one gives the exterior coordinate of
[P4-ANNULUS](../phase-04/annulus.md) (22) at index two.
The boundary is simple, encloses zero and maps to the old unit
boundary in the scaled target with winding two. The maximum
principle and argument principle give the asserted map, and
$w$ agrees identically in a collar. Thus all replacements glue
holomorphically to the unchanged exterior. There is no need to
compare different local parameterizations of a single microscopic cut.

**⟨1⟩2.** At each disc one can choose a product grid of $2m$ real
and $2m$ imaginary coordinates of $A$ so that every simultaneous
choice produces the stated degree-$n$ word.

**Proof.** Fix a lift $v$ of the junction $\infty$ in the square
torus of P3-NET. The lattice $(v+\mathbb Z[i])/M$ maps to that
junction under the division map $D_M$. In each real direction
use the translated grid coordinates
$$
 A_{\rm coord}=(j-u_0)/(Mr),\qquad
 j=-m+1,\ldots,m,\quad 0\le u_0\le1,
$$
where $u_0$ is the fractional position of the original $w_i$ in
that coordinate of the lattice. Then $|A|\le\sqrt2\,m/(Mr)\le1/8$
and $w_i+rA$ belongs to the lattice. The new critical values are
ordinary points of $Q$. Compose the map of step 1 with $D_M$.
P3-NET steps 2,4,7 give its degree, passport with relative lengths
only $1,2,4$, and word from cut transport. Each simple point still
converts two index-two points to one index-four point. Coincident
base values at different source points cause no extra identification.
One may choose either neighbouring grid when the centre lies on
a grid line. With approximate locations use a certified neighbouring
stencil and slack, or supply the stencil and displacement enclosures
as part of the geometric input.

**⟨1⟩3.** Write $v(A)$ for the cap state,
$a(A)=\langle\Omega,v(A)\rangle$ and $f(A)=v(A)/a(A)$.
Then $a(A)>0$, $f(0)=\Omega$ and
$$
 \langle f(B),f(A)\rangle=|1-A\bar B|^{-c/4}.                \tag{3}
$$

**Proof.** Reflect the cap $I(B)$ by $y=1/\bar x$. On the seam
this is $y=\zeta(1-\bar B\zeta^2)^{-1/2}$, so the outside cap
is $O$ of P4-ANNULUS with parameter $\bar B$. The pairing
$\lambda a(A)$ is the sphere $I(A)\cup U_+$ with $U_+$
the reflected standard cap. It is positive by P4-frame and
computable from its smooth Weyl factor, using global coordinate
$x$ as in P4-ANNULUS step 1. The double of $U_-$ has value
$\lambda^2$. Substitute these three normalizations into
P4-ANNULUS (23). Its exponent $-(c/6)(2-1/2)=-c/4$ gives (3).
No cap phase or sign is chosen from a squared modulus.

**⟨1⟩4.** For one real coordinate, interpolating polynomials of
degree $<2m$ at zero from the stencil of step 2 has weights
$$
 w_j=\prod_{k\ne j}\frac{u_0-k}{j-k},\qquad
 \sum_j|w_j|\le L_m .
$$
Take the product weights for the two coordinates at one disc, of
absolute sum $\le L_m^2$.

**Proof.** Exactness is Lagrange interpolation. For $0<u_0<1$
the full numerator product in absolute value is
$$
 u_0(1-u_0)\prod_{k=1}^{m-1}(k+u_0)(k+1-u_0)
 \le u_0(1-u_0)(m-1)!\,m!\,e^{1/4},
$$
using $\sum_{k\ge1}1/(k(k+1))=1$. The factorial denominator
$(j+m-1)!(m-j)!$ is minimized at $j=0,1$. Divide also by
$|u_0-j|$. The two central terms together cost at most $e^{1/4}$,
and the two outer sums at most $e^{1/4}H_{m-1}/2$.
Take continuous values at the endpoints.

**⟨1⟩5.** The product weights at one disc approximate $\Omega$
as a linear combination of the vectors $f(A)$ with **norm**
error at most $\delta_m$.

**Proof.** Put $\kappa=c/8$ and let $b_k\ge0$ be the coefficients
of $(1-t)^{-\kappa}$ for $|t|<1$, including the constant-only
case $\kappa=0$. The feature vectors with coordinates
$\sqrt{b_k b_l}A^k\bar A^l$ for $k,l\ge0$ in $\ell^2$ have
Gram kernel (3). Norms of every finite linear combination,
including the difference from the vector at zero, therefore agree
with those of the cap states. The product weights are exact on each
coordinate of total degree $k+l<2m$. At $|A|\le1/8$ the norm of
the remaining tail is at most
$$
 (1/4)^{2m}\left(\sum_{k,l\ge0} b_k b_l(1/2)^{2(k+l)}\right)^{1/2}
 \le16^{-m}(4/3)^{c_+/8}.
$$
Multiply by the weight absolute sum. The series at $1/2$ bounds
coefficients only. No geometric cap at that displacement is used.

**⟨1⟩6.** For each multi-index of grid positions use the normalized
closed value
$$
 V(\mathbf A)=
  e^{-L_h(\sigma)}\lambda^s
  \frac{\mathcal Z(X_{\mathbf A},h_{\mathbf A})}
       {\prod_{i=1}^s a_i(A_i)} .                             \tag{4}
$$
Here $h_{\mathbf A}$ is the metric obtained by sewing $F$ to
the selected cap metrics. The tensor product of the interpolation
weights applied to (4) has error at most (2).

**Proof.** Equation (4) evaluates the fixed functional
$e^{-L_h(\sigma)}\lambda^s T_F$ on $\bigotimes_i f(A_i)$.
At zero displacement this is $\mathcal Z(X,h)$ by the closed
Weyl law. Replace each normalized cap by its linear combination
from step 5. Expanding the differences from the tensor product of
unit vectors bounds their joint norm by $(1+\delta_m)^s-1$.
Apply (1). Perturbed scalar data contribute at most $L_m^{2s}u$.
For $s=0$ take the empty product and the single unmodified value.
For fixed $s,B_X,c_+$ take $m=O(1+\log(1/\epsilon))$ using
$H_{m-1}=O(1+\log m)$, then round the mesh parameter up to the
next admissible even integer.

**⟨1⟩QED.** Steps 1–2 supply the finite geometry, steps 3–5 the
Hilbert error and step 6 the certified prediction. The result uses
geometric sewing in a stated frame. It cannot be used to establish
that sewing from otherwise uncalibrated finite data. No uniformity
in genus, certificate radius, exterior norm, degenerating cylinders
or microscopic sizes is asserted.
