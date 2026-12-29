# P4-FIELD · Normalized insertions and correlators from unpointed sewing

**Inputs.** Use [P4-CIRCLE](circle.md) and its normalized geometric
representation, with [P4-frame](../../glossary.md#p4-frame) and
[P4-radial](../../glossary.md#p4-radial). Write
$\mathcal H_{\rm fin}$ for the algebraic direct sum of joint
$(D,S)$ eigenspaces and $\eta=\lambda\Omega$ for the standard cap
of P4-CIRCLE ⟨1⟩5, $\lambda>0$. A local chart means a holomorphic
**embedding** $f_i$ of a neighbourhood of $0\in\mathbb C$ in the
Riemann surface, $f_i(0)=p_i$, with $z_i=f_i^{-1}$ the coordinate.
Points in a given list are distinct and in the interior. Use any
finite list of vectors $v_i\in\mathcal H_{\rm fin}$. The ambient
metric $h$ is smooth and in the indicated conformal class, with
standard product collars at any pre-existing external legs.

**Output.** Every such list determines a multilinear collared map
$A_{X,h}((f_i,v_i)_i)$, a scalar if $X$ is closed. It has the original
scalar Weyl anomaly on the ambient metric. It is local in chart germs,
natural for labelled isomorphisms, permutation symmetric in the list,
compatible with disjoint unions, all external sewing and adjoints,
and has a removable unit insertion. In particular
$$
 \frac{A_{\mathbb P^1,h}((z\mapsto z,v),(z\mapsto1/z,w))}
 {\mathcal Z(\mathbb P^1,h)}=\langle Jv,w\rangle .                \tag{8}
$$
This defines a nondegenerate insertion for *every* finite-energy state,
including states not individually preparable by unmarked surfaces.
A theory using geometric state–operator correspondence in these local
frames must have these correlators. The construction provides no
extra labels for unrelated microscopic probes.

**⟨1⟩1.** Choose sufficiently small positive radii $r_i$ with disjoint
closed chart discs, avoiding all external collars. Remove the open
discs and give the exterior $F$ a conformal metric equal to
$|dz_i/z_i|^2$ near each new boundary, equal to $h$ near the old ones.
Use input embedding $x\mapsto f_i(r_i e^{ix})$ at each new end.
Fill the holes by the unmodified cap in coordinate $z_i/r_i$ to make
a smooth metric $h^*=e^{2\sigma}h$ on the unpunctured $X$.
Then define
$$
 A_{X,h}((f_i,v_i)_i)=
   \lambda^n e^{-L_h(\sigma)}
       T_F\left(\cdot\,\otimes\bigotimes_{i=1}^n r_i^{-D}v_i\right).
                                                                    \tag{9}
$$
The dot stands for any old inputs, with the indicated order of ports.
For a piece with old boundaries the exponent vanishes in a neighbourhood
of those boundaries, meaning $\sigma=0$ there.

**Proof.** Smooth interpolation in logarithmic metric density supplies
the exterior and agrees with the scaled cap on an annulus. Each
$r_i^{-D}v_i$ is well defined by finite support. Evaluation on those
vectors is bounded on the remaining input space and leaves a
Hilbert–Schmidt map. Positive collars remain at the old ends, so the
same summable entry estimates as in P4-SEW (6) hold there. When $n=0$
take $F=X$ with the original metric.

**⟨1⟩2.** Formula (9) is independent of interpolation, cap profile,
and all sufficiently small coordinate radii.

> **⟨2⟩1.** A change of interpolation or profile cancels.
>
> **Proof.** The interpolation change vanishes on product collars,
> so the multiplier on $T_F$ from P4-CIRCLE ⟨1⟩1 is precisely the
> change of $e^{L_h(\sigma)}$ by the cocycle. The same calculation
> works on the replacement cap and changes $\lambda$ by its real
> positive multiplier. There are $n$ such copies in the filled metric.
> All statements follow from differences of exponents before multiplication
> by any scalar. No division at a zero is used.
>
> **⟨2⟩2.** Replacing $r$ by $r e^{-s}$ at one hole does not change
> the result.
>
> **Proof.** Continue the logarithmic collar to the smaller radius.
> The added cylinder on this input acts by $e^{-sH}$. Hence
> $e^{-sH}(r e^{-s})^{-D}=e^{sc/12}r^{-D}$ on the finite subspace.
> The filled exponent increases by $sc/12$ by the local calculation
> of P4-CIRCLE ⟨1⟩6. The factors cancel.
>
> **⟨2⟩QED.** Pass to common smaller radii and use ⟨2⟩1–2. In
> particular agreeing germs give equal results.

**⟨1⟩3.** Insertion of $\Omega$ can be deleted. Inserting a joint
eigenvector of dimension $\delta$ and spin $s$ with the chart changed
from $f(z)$ to $f(a z)$, $a\in\mathbb C^\times$, multiplies its amplitude
by $|a|^\delta e^{is\arg a}$.

**Proof.** The unit vector has $D\Omega=0$. One factor $\lambda$
then restores the actual cap $\eta$ and the remaining metric change
is exactly cancelled by the exponent. More explicitly, the filled cap
becomes part of the exterior for the smaller list, with the same $h^*$.
For the chart change replace $r$ by $r/|a|$ so the physical circle and
cap metric are unaltered. Its input embedding now reads $x+\arg a$ in
the old parameter. Precomposing with the twist of P4-CIRCLE ⟨1⟩2
implements this reparametrization. This can be checked with a positive
cylinder and cancellation on each energy block. The radius power in
(9) contributes $|a|^\delta$.

**⟨1⟩4.** External sewing, conjugation, ambient covariance and
permutation symmetry hold.

**Proof.** For any finite sewing choose all the new holes and
interpolations inside the pieces, away from the seams. The filled
metrics glue, the integrals add and the factors in (9) multiply.
Use ordinary contractions of P4-SEW. Remaining positive collars ensure
absolute convergence. Relabelling the holes just permutes tensor factors.
An orientation-preserving conformal identification carrying charts and
metric is an isometry of the chosen data. A change $h\mapsto e^{2u}h$,
$u=0$ near any old ends, gives the factor $e^{L_h(u)}$ by keeping
$h^*$ fixed and using the cocycle. Conjugation of the complex structure
and charts uses $J$ on inserted states by P4-CIRCLE ⟨1⟩4. This yields
the adjoint after reversing the time arrows of old legs. In particular
reflecting lists on one side of a cut gives positive Gram matrices
by the actual Hilbert space pairing.

**⟨1⟩5.** Equation (8) holds.

**Proof.** Choose the exterior to be a logarithmic cylinder of length
$t=-\log(r_1r_2)>0$ with both ends input. Its bilinear form is
$\langle Jv,e^{-tH}w\rangle$. On homogeneous grade pairs it vanishes
unless the grades agree. When they agree, the radius factors contribute
$e^{t\delta}$. The remaining common cylinder factor is $e^{ct/12}$,
independent of the grade. Determine the total scalar by setting
$v=w=\Omega$, using ⟨1⟩3 and $J\Omega=\Omega$. The denominator of
(8) is positive. Extend by linearity.

**⟨1⟩6.** The separated amplitudes depend continuously on smooth
variations of the metric and chart embeddings away from collisions.

**Proof.** Locally in a smooth family use fixed sufficiently small radii.
Identify the exteriors by diffeomorphisms matching the nearby chart
parametrizations on smaller closed annuli and fixed off slightly larger
disjoint discs. For example interpolate the small displacement in
local real coordinates by a smooth cutoff, keeping its first derivative
small enough for invertibility. Choose interpolated metrics continuously
in these coordinates. Mixed double metrics converge smoothly on fixed
collars, so the Hilbert–Schmidt difference formula of P4-SEW gives
continuity. The local Weyl integrals are continuous as well.

**⟨1⟩QED.** Steps ⟨1⟩1–4 define the geometric insertions and prove the
laws, ⟨1⟩5 makes their state pairing nondegenerate and ⟨1⟩6 gives the
needed regularity. Their simultaneous equivalence is the one of P4-SEW,
since (9) is expressed entirely in that representation. Formula (9)
uses unnormalized amplitudes with the specified scalar Weyl law.
Dividing by a closed scalar is optional only where it is nonzero.
No convergence at coincident points, spacetime smearing, or canonical
identification with a pre-existing off-shell field list is asserted.
