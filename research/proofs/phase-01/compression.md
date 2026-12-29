# P1-BLOCK · Can a punctured hemisphere be compressed into finite spins?

[Register](../../dag.md#p1-block) · Proposed conditional estimate

**Inputs.** Fix $q\ge3$ distinct sites on the real circle of the
unit sphere in cyclic order. Here they mark **cuts**. Use real Möbius
coordinates $z_p$ zero there and derivative of unit round norm, with
the ket on the upper side. For instance in angular coordinates use
$2\tan((\theta-\theta_p)/2)$ and its holomorphic extension near $p$.
Remove the discs $|z_p|<\epsilon$ at all $q$ points, taking
$\epsilon\downarrow0$ with $q$ and the positions fixed. The remaining
ket hemisphere, with the same physical boundary condition on every
new semicircle, has one open leg on each of the $q$ intervals.
Call its vector $V$ and its normalized vector $\Phi_\epsilon$.

Use the following ordinary continuum hypotheses. They involve
unreplicated pieces, annuli and smooth surfaces with physical boundary.
The estimate is a construction tool and does not concern a supplied
lattice Hamiltonian.

1. Assume [P1-FRAME](frame.md), [P1-HOLES](holes.md) and ordinary
   interval cutting with adjoints, as in input C of
   [P1-SEW](sewing.md). Use Hilbert tensors at every positive
   separation here, including the cut across the short strip below.
   Smooth reflection-symmetric metrics are allowed. On **smooth**
   surfaces with physical boundary, assume a real multiplicative
   Weyl law whose log exponent under a pulled-back change multiplies
   by the degree on every unramified cover, including on the
   boundary. The usual local area and boundary integrals in the
   conformal anomaly have this property. On closed surfaces keep
   exactly P1-FRAME. No Weyl rule on the artificial corners of the
   open tensors is used.
2. On circumference $2\pi r$, $r=1,3/4$, assume closed propagation
   $e^{-tH/r}$ for length $t$ and a fixed Hilbert vector for the
   physical boundary after one fixed positive length $t_0$.
   At $r=1$ its coefficient in the unit cap vacuum is positive.
   Use bounded norms for the exterior functionals on the two smooth
   converging families of punctured spheres in step 4, with fixed
   circle collars. For example continuity of the closed scalar on
   their reflected doubles gives this by sewing. A finite-energy
   sufficient test is stated below.
3. For an open segment of length $L$ between these physical boundaries
   let flat strip propagation through Euclidean time $a>0$ be
   $e^{-\pi a(D_o-c/24)/L}$, with a single self-adjoint $D_o\ge0$
   independent of $L$ under the open space identifications. Assume
   the annulus rule equating its ordinary time trace with closed
   propagation between the two equal boundaries. Use $c\ge0$.

For conventions see [P1-BR2](../../glossary.md#p1-br2) §3 and Appendix B,
especially (B.23) and (B.28). These are hypotheses on an ordinary
bosonic boundary theory. No fixed-point tensor formula, cutoff rate
or twist limit is imported.

**Output.** For each of the $q$ reduced densities of $\Phi_\epsilon$,
at each sufficiently large cutoff $E$ there is an orthogonal
projection of rank $\le C\exp(C\sqrt E)$ whose omitted probability
is at most
$$
 C\exp\left(C\log(1/\epsilon)-
             \frac{b E}{\log(1/\epsilon)}\right),\qquad b>0.     \tag{1}
$$
The constants may depend on the fixed cuts and theory. Simultaneous
projection on all $q$ factors with $E=\log^3(1/\epsilon)$, followed
by normalization, changes the unit vector by at most
$C_q\exp(-b_q\log^2(1/\epsilon))$ with $b_q>0$.
The number of qubits required **per interval** is
$O_q(1+\log^{3/2}(1/\epsilon))$. No bound uniform in $q$ is asserted.

**⟨1⟩1.** The nonzero Schmidt probabilities of an individual interval
are independent of the chosen smooth reflection-symmetric conformal
metric on the punctured sphere.

**Proof.** Compute every positive integer power trace of that
interval density by cyclically joining its copies and joining the
remaining intervals without permutation. The interval sewing rule
gives the amplitude of an ordinary smooth surface with boundary divided
by the corresponding power of the squared vector norm. The expansion
in orthonormal arc labels is absolutely convergent by Cauchy–Schwarz
on the ket product and the permuted bra product. The projection to
the punctured sphere is unramified, including on the **physical**
boundary. At an endpoint of an interval, the two half-neighbourhoods
are joined along a straight cut perpendicular to the physical boundary.
Every local sector is an ordinary half-disc. The log Weyl exponent
in the numerator therefore cancels the denominator exponent.
The one-sheet norm is nonzero for small $\epsilon$ by step 4 below,
which does not use this step. The power traces determine the
probability measure $\sum p_j\delta_{p_j}$ by polynomial approximation
on $[0,1]$, hence all nonzero eigenvalues with multiplicity.
This permits a different **analysis metric** for each interval.

**⟨1⟩2.** A chosen interval admits a flat strip of width
$\delta=\pi/4$ in time and length
$L=2\log(1/\epsilon)+O(1)$ in space, ending on its two physical
boundaries. All other removed discs stay off this strip.

> **⟨2⟩1.** A real Möbius map preserving the upper half-plane
> makes the two bounding circles concentric, with radii
> $r_-\asymp\epsilon$, $r_+\asymp\epsilon^{-1}$. The maps can
> be chosen smoothly up to a nondegenerate limit.
>
> **Proof.** First send the marked ends to zero and infinity, and
> their interval to the positive real ray. The removed discs are
> the inside of a circle with centre $x=O(\epsilon^2)$ and radius
> $u\asymp\epsilon$, and the outside of a circle with bounded centre
> $y$ and radius $v\asymp\epsilon^{-1}$. Indeed the first local
> Möbius chart transition has a simple zero and the second a simple
> pole, so these assertions follow from the midpoints and half
> differences of the images of $\pm\epsilon$. Use next the map
> $z\mapsto(z-A)/(1-Bz)$, requiring opposite images of the two
> real endpoints of each circle. The equations are
> $$
> (x-A)(1-Bx)+Bu^2=0,\qquad
> v^{-2}(y-A)(1-By)+B=0.
> $$
> At $\epsilon=0$ they reduce to $-A=B=0$ with invertible
> Jacobian. The implicit function theorem gives real
> $A,B=O(\epsilon^2)$, preserving orientation and the asserted
> radius orders. The remaining marked points tend to distinct
> negative finite positions.
>
> **⟨2⟩2.** In this coordinate $\zeta$, put
> $s+i\phi=\log\zeta$ for $0\le\phi\le\pi$ on the ket.
>
> **Proof.** The slot is $s_-\le s\le s_+$, $\phi=0$, with
> $s_\pm=\log r_\pm$. All other small holes are near $\phi=\pi$
> in a fixed bounded range of $s$. Take the metric
> $ds^2+d\phi^2$ except near those holes, where one interpolates
> smoothly to $|dz_p/z_p|^2$ within fixed disjoint charts,
> using the same cutoff profiles for every small $\epsilon$.
> These changes miss the whole strip $0\le\phi\le\delta$.
>
> **⟨2⟩QED.** The flat strip has $L=s_+-s_-$ as claimed.

**⟨1⟩3.** In the analysis metric write $V^-$ for the tensor with
the strip removed. Gluing it back yields
$$
 V=\left(e^{-\pi\delta(D_o-c/24)/L}\otimes I\right)V^- .
$$
For $V$ and $V^-$ the respective squared norms are closed-channel
amplitudes on punctured spheres obtained from flat cylinders of
length $L$ and circumferences $2\pi r$, $r=1,3/4$, modified near
the other $q-2$ holes as in step 2.

**Proof.** Use the interval cutting law at $\phi=\delta$ and
hypothesis 3. Doubling the sector $\delta\le\phi\le\pi$ along
both radial edges gives angular width $2(\pi-\delta)$, while the
original sector gives $2\pi$. Each physical end circle is at
constant $s$. All remaining holes lie on the opposite ray and are
doubled with their original charts. No corner remains on either
surface. These cylinders with both ends and all holes filled are
spheres.

**⟨1⟩4.** For sufficiently small $\epsilon$,
$$
 \|V\|^2\ge c_0\, e^{c L/12}\epsilon^{-(q-2)c/12},
 \qquad
 \|V^-\|^2\le C_0\, e^{c L/(12\cdot 3/4)}
                                \epsilon^{-(q-2)c/12},          \tag{2}
$$
where $c_0>0$.

> **⟨2⟩1.** Cut the long cylinders at $s=-D,D$ with a fixed
> $D$ beyond all other modifications, and the other annuli at
> fixed small coordinate radii. The central exterior functionals
> have bounded norms, and at $r=1$ the vacuum evaluation has a
> positive lower bound.
>
> **Proof.** At fixed $r$ the remaining two ends have fixed
> circumference. All intervening charts, radii and metric cutoffs
> depend smoothly on the Möbius map of step 2 up to its nondegenerate
> limit. The regular boundary circles can be identified on these
> compact exteriors by the smooth charts, extending the small
> changes to surrounding annuli by cutoffs. The norm bound is the
> compact-family hypothesis in input 2. At $r=1$ fill with the
> identical smooth radial caps of P1-FRAME. In the $\zeta$ coordinate
> these are smooth metrics on the ordinary sphere converging
> smoothly to a positive metric, since the finite marked points
> stay distinct and away from zero and infinity. Their Weyl
> integrals relative to the round metric converge. Divide by the
> fixed positive cap norms using P1-FRAME steps 1–3. This gives
> the positive lower bound.
>
> **⟨2⟩2.** On the two outer ends the total remaining propagation
> length is $L-2D-2t_0$. On the other holes the lengths are
> $\log(1/\epsilon)+O(1)$ each.
>
> **Proof.** Read the product lengths in the analysis metric and
> account for the fixed positive initial collar. By step 1 above
> and $\|e^{-tH/r}\|=e^{ct/(12r)}$ the upper bound in (2) follows.
> At $r=1$ all the normalized end vectors tend to nonzero positive
> multiples of the unit vacuum by the gap. Tensoring a fixed
> number and using the exterior norm bound shows the lower estimate
> by step 1, just as in P1-HOLES steps 2–3.
>
> **⟨2⟩QED.** The two estimates prove (2), and also justify the
> nonzero normalization in step 1 of the main proof by Weyl
> covariance of the unreplicated double.

**⟨1⟩5.** The open spectral projection onto $D_o\le E$ has rank
at most $C\exp(C\sqrt E)$ for $E\ge1$.

**Proof.** In a flat cylinder of circumference $2\pi$ and length
$2\pi^2/t$ the open trace is $\operatorname{Tr}e^{-t(D_o-c/24)}$.
For small $t>0$ the two physical boundaries with initial time $t_0$
have fixed finite norm, and the remaining propagation is bounded by
$\exp((2\pi^2/t-2t_0)c/12)$. Thus
$\operatorname{Tr}e^{-t D_o}\le C e^{C/t}$. The projection rank
is at most $e^{tE}\operatorname{Tr}e^{-tD_o}$. Use
$t=E^{-1/2}$ at large $E$ and enlarge the constant for the remaining
range. No asymptotic formula for open multiplicities is required.

**⟨1⟩6.** The omitted probability obeys (1).

**Proof.** In the analysis metric, steps 3–4 bound it by
$$
 e^{-2\pi\delta(E-c/24)/L}\,\|V^-\|^2/\|V\|^2 .
$$
Use (2) and the length estimate. The projection onto the same
number of largest Schmidt probabilities in the original metric
does at least as well by step 1 and the variational principle.
Indeed the diagonals of any rank-$k$ projection in an eigenbasis
are in $[0,1]$ and sum to $k$. Their weighted sum against decreasing
eigenvalues is largest by using the first $k$ terms.

**⟨1⟩7.** All these approximations can be made on the same vector.

**Proof.** The $q$ selected projections act on separate factors.
The complement of their product is bounded by the sum of their
complements. With $E=\log^3(1/\epsilon)$ the total lost squared
norm is therefore at most $C'_q\exp(-b'_q\log^2(1/\epsilon))$.
For a unit vector losing probability $p<1$ the distance to the
normalized projection is $\sqrt{2-2\sqrt{1-p}}\le\sqrt{2p}$.
Use step 5 and take logarithms to base two for the dimension cost.

**⟨1⟩QED.** Steps 1–4 reduce the many-interval tail to propagation
on a single flat strip with a controlled norm ratio. Steps 5–7 prove
(1) and the simultaneous qubit cost. This is a norm estimate for
a continuum preparation at **positive** radius.

## A sufficient exterior norm test

For the boundedness used in step 4, cut a common fixed positive
length $s$ off each circle of the central exteriors while keeping
product collars. It suffices that every matrix element of the
shortened functional on product energy eigenvectors is bounded
by a common $K$ on the two families (or by
$K\exp(\sum_i s E_i/(2r_i))$ for total dimensions $E_i\ge0$).
Indeed, restoring the cylinders contributes
$\prod_i e^{-s(E_i-c/12)/r_i}$. Square and sum to bound the norm
by a constant times $\prod_i\operatorname{Tr}e^{-sD/r_i}$ for the
**squared** norm, where $D=H+c/12$. This low-energy and tail test
refers only to ordinary genus-zero exteriors in this lemma.
Finiteness at each geometry without any uniform estimate is weaker.
