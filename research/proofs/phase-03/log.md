# P3-LOG · Can fixed local pieces give exponentially accurate replica surfaces?

**Inputs.** Fix an oriented topological type of compact connected curves
with $k$ distinct ordered points, with Teichmüller distance
[P3-distance](../../glossary.md#p3-distance). Marked points of the
approximation must be vertices over any specified junctions. Use
[P3-ANNULI](annuli.md) with its outer coordinate, constants
$R,\lambda,\delta_0$, and [P3-COLLAR](collar.md). For finite-type
Teichmüller space use the holomorphic Beltrami projection
[P3-Tan](../../glossary.md#p3-tan), the tangent pairing and local
metric in [P3-TMET](../../glossary.md#p3-tmet). In the unmarked
genus-one case add one marked point then forget it. Every torus has
translations, so this gives the same Teichmüller parameter.
No physical premise.

**Output.** For any compact subset $\mathcal K$ in the smooth moduli
space of this fixed type there is a constant $C_{\mathcal K}<\infty$
such that for **every** target in $\mathcal K$, with any choice of
topological marking, and every $0<r<1$, one can reach distance $\le r$
using only cycles of lengths $1,2,4$ and at most
$$
                 C_{\mathcal K}(1+\log(1/r))                         \tag{1}
$$
sheets. Locally one fixed core, a finite library of annuli and a terminal
disc suffice. At depth $j$ the total degree is $O_{\mathcal K}(1+j)$
and the distance is $O_{\mathcal K}(\lambda^{2j})$. The constant in (1)
is not a universal bound on degenerations. The construction uses shrinking
temporary coordinate discs to choose a sequence **of finite gluings**.
No infinite gluing or limit of a microscopic theory is needed.

**⟨1⟩1.** There are finitely many disjoint coordinate discs on a
given target $X$ such that changing their attaching coordinates in
the first exterior Laurent mode gives an invertible first variation
of the marked conformal parameters.

> **⟨2⟩1.** Suppose the complex dimension $m=3g-3+k$ is positive
> after the torus convention above. Choose $m$ distinct unmarked
> points and disjoint charts $|z_i|<4$ so that evaluations at their
> centres give an isomorphism from the space of integrable holomorphic
> quadratic differentials to $\mathbb C^m$.
>
> **Proof.** The cotangent space consists of precisely these differentials
> on the punctured surface, with at most simple poles at marks. A nonzero
> one does not vanish everywhere off the marks. Impose successive
> evaluations at points where the remaining subspace is nonzero.
> Shrink and rescale the charts.
>
> **⟨2⟩2.** Let $\mu$ be a small Beltrami differential outside the
> radius-two discs, extended by zero inside. In each annulus
> $1\le|z_i|\le2$ let the transition to the new inside plane coordinate
> be $w_i=\Psi_i(z_i)$, holomorphic and $C^1$ close to $z_i$.
> The resulting Teichmüller parameter $F(\mu,\Psi)$ is holomorphic near
> $(0,\mathrm{id})$ in these Banach variables.
>
> **Proof.** Use a fixed smooth radial cutoff $\chi$ zero near radius
> one and one near radius two. Map the original disc into the inside
> plane by
> $\Phi_i(z)=z+\chi(z)(\Psi_i(z)-z)$, with the perturbation zero on
> the core. For sufficiently small $C^1$ deviations this is injective
> by the derivative bound on the disc. Use the original marking on
> the outside. On the annulus use
> $\partial_{\bar z}\Phi_i/\partial_z\Phi_i$ as Beltrami coefficient,
> zero farther in. The coefficient is a holomorphic function of the
> input transitions in the supremum norm, since the denominator is
> close to one and the differentiations are complex linear on $C^1$.
> This gives the claimed map by P3-Tan in a fixed local holomorphic
> chart, sending the original structure to zero. The transitions may
> be taken from the closed subspace of $C^1$ functions holomorphic in
> the annulus interior. The cutoff formula realizes the sewing because
> it agrees with the prescribed transition near the outer edge.
>
> **⟨2⟩3.** At the origin, the derivative in the $i$th direction
> $\delta\Psi_i=1/z_i$ pairs with a cotangent differential
> $q_i(z_i)\,dz_i^2$ by $\pi q_i(0)$ in the area convention $dx\,dy$.
>
> **Proof.** The infinitesimal Beltrami coefficient there is
> $(\partial_{\bar z}\chi)/z$. Integrate against $q_i$ on the annulus.
> Angular integration keeps just the constant coefficient and radial
> integration gives $\pi\int_1^2\chi'(u)\,du=\pi$. Apply the tangent
> pairing of P3-TMET. In particular any common nonzero choice of
> normalization of the pairing gives the same invertibility.
>
> **⟨2⟩QED.** The differential in these $m$ directions is invertible
> by ⟨2⟩1–3. When $g=0,k\le3$ the moduli space is a point. Use the
> identity sphere cover for distinct assigned junctions when possible,
> or [P3-NET](net.md) once for arbitrary assignments.

**⟨1⟩2.** In a fixed small neighbourhood of this parameterization,
the following estimate controls simultaneous replacements in the
inside planes. In each such plane let the temporary disc be
$$
w_i=p_i+\alpha_i f_i(\zeta),\qquad f_i(0)=0,\quad f_i'(0)=1,
$$
where $f_i$ is univalent for $|\zeta|<R$ as in P3-ANNULI, $p_i$ is
small and $\alpha_i\ne0$ is small and **complex**.
Use maximum norms for finite tuples and the $C^1$ norm on the fixed
annuli. For leading coefficients $a_i$ of the replacements put
$$
L_{\mu,\Psi,p}(v)=D_\Psi F(\mu,\Psi)
             \left[\left(\frac{v_i}{\Psi_i-p_i}\right)_i\right].
$$
There is a common $C\ge1$ and a small radius of validity such that
$\|L\|,\|L^{-1}\|\le C$ and, with $A=\max_i|\alpha_i|$,
$$
\|\Psi^+-\Psi\|\le C A^2,\qquad
\left\|F(\mu,\Psi^+)-F(\mu,\Psi)
        -L_{\mu,\Psi,p}\big((\alpha_i^2 a_i)_i\big)\right\|
             \le C A^3.                                               \tag{2}
$$
This includes any choice of terminal caps with analytic seams.

**Proof.** The new normalized inside coordinate on the old annulus is
$$
\Psi_i^+=p_i+\alpha_i W_i\big((\Psi_i-p_i)/\alpha_i\big).
$$
It is the exterior coordinate of the inserted cap rescaled and
translated back to the old plane. The boundary of the current
coordinate patch encloses the little disc by smallness. This formula
therefore describes the actual new conformal surface. No new marking
choice survives inside these unmarked discs, since a boundary-fixing
homeomorphism of a disc is isotopic to identity there. Throughout
the fixed annulus $|\Psi_i-p_i|$ stays bounded below, say by $1/2$.
P3-ANNULI gives
$\Psi_i^+-\Psi_i=\alpha_i^2 a_i/(\Psi_i-p_i)+O_{C^1}(A^3)$
with $|a_i|\le4$, uniformly in the chosen caps. At the original inputs
and $p_i=0$ the displayed linear map is invertible by ⟨1⟩1. In a
small neighbourhood its inverse remains bounded. The first and second
derivatives of $F$ are bounded there by continuity at the centre.
Taylor expansion, shrinking the neighbourhood to leave room for the
segments, proves (2). All constants so far can be chosen **before**
choosing the finite annuli, since the exterior bounds are universal.

**⟨1⟩3.** Suppose the current size parameter is $s_0>0$ with
$s_0/2\le|\alpha_i|\le2s_0$. There exist constants $a_*>0$ and
$\eta>0$ and one finite list as in P3-ANNULI such that an error at
most $a_* s_0^2$ in $F$ can be reduced to at most
$a_*(\lambda s_0)^2$, with the new sizes between
$\lambda s_0/2$ and $2\lambda s_0$. This holds uniformly in the small
neighbourhood of ⟨1⟩2 and for all sufficiently small $s_0$.

**Proof.** Choose $4Ca_*<\delta_0$ and $4C\eta<a_*\lambda^2/2$.
Let $E$ be the target chart vector minus the present vector. Solve
$v=L^{-1}E$. Request
$$
 b_i=v_i/\alpha_i^2,\qquad s_i=\lambda s_0/|\alpha_i|
$$
from P3-ANNULI. Then $|b_i|\le4Ca_*$ and $s_i$ is in its allowed
interval. The new error in (2) is at most
$4C\eta s_0^2+8C s_0^3\le a_*\lambda^2 s_0^2$ for small $s_0$.
In the new inside plane the next temporary disc has centre
$p_i^+=p_i+\alpha_i I_i(0)$ and derivative
$\alpha_i^+=\alpha_i I_i'(0)$, so the scale bound follows directly
from P3-ANNULI (1). The new normalized shape
$(I_i-I_i(0))/I_i'(0)$ is again univalent on radius $R$, as required.
Only the unit disc needs to fit the patch for the next replacement.
Its diameter is bounded by the new scale times an absolute constant
by P3-ANNULI ⟨1⟩1. The extension to radius $R$ comes from the
unmodified inner collar.

**⟨1⟩4.** One can initialize this process in a neighbourhood of $X$
with a fixed finite replica library and iterate it to every depth.

**Proof.** Choose the initial size $\epsilon>0$ small enough for ⟨1⟩3,
with $\epsilon R<1/2$. Also require that the sums
$$
\sum_{j\ge0}4C\epsilon^2\lambda^{2j},\qquad
\sum_{j\ge0}8\epsilon\lambda^j
$$
fit inside the respective neighbourhood margins of $\Psi$ and $p$
in ⟨1⟩2, also allowing a final terminal replacement for $\Psi$.
The first sum controls the transitions by (2), and the second controls
the centre displacements by P3-ANNULI (1). Remove from $X$ the $m$
discs $|z_i|<\epsilon$, with these new boundaries treated as inputs.
Give the core product collars in $z_i/\epsilon$, by using conformal
line element $|dz_i|/|z_i|$ up through radius three with a little
extra room. Approximate this core, the fixed list of annuli of ⟨1⟩3,
and an output disc at **one** common stage of P3-COLLAR, as in
P3-ANNULI ⟨1⟩5. Keep the core collars exact at least through radius
$5/2$ and use the same boundary type everywhere. Keep the given marks
as assigned vertices away from the core collars. This is possible
since the charts avoided the marks.

Close the approximating core for now with ordinary temporary discs.
Its initial transitions are identity, $p_i=0$, $\alpha_i=\epsilon$
and $f_i(\zeta)=\zeta$ on the needed extension. The initial exterior
Beltrami differential $\mu$ is as small as desired by smooth
approximation with exact collars. Choose the stage so all annuli
have the accuracy of ⟨1⟩3 and
$\|F(\mu,\mathrm{id})\|<a_*\epsilon^2/2$. Every target with chart
norm $<a_*\epsilon^2/2$ can now be followed by ⟨1⟩3 at successive
scales $\epsilon\lambda^j$. The bounds on the two sums keep the
iteration in the validity neighbourhood. Once the approximation
stage is fixed, its maps and degrees never change.

**⟨1⟩5.** The actual closing discs introduce only an error of the
same order as the last temporary scale squared.

**Proof.** After $j$ layers replace each temporary disc by the chosen
true output disc. Equation (2) and the uniform bound on $a_i$ apply
without requesting any further control of an inner scale. The terminal
error in chart norm is thus at most $C'(\epsilon\lambda^j)^2$.
Near the original structure chart distance bounds Teichmüller distance
up to a fixed factor. For example choose a slightly larger coordinate
ball and map complex discs linearly into it through the two points.
The Kobayashi description in P3-TMET gives the local upper bound by
the Poincaré distance on these discs. Use a smaller initial chart ball
if needed to include the final error. The closed matching now consists
entirely of replica pieces. P3-COLLAR ⟨1⟩4–5 counts its degree by half
its number of faces. A fixed core, $mj$ annuli and $m$ terminal discs
give degree at most $C''(1+j)$, with the same three possible lengths
and the specified marks. Temporary closures contribute **no** faces
to the final count.

**⟨1⟩6.** The estimates are uniform on the stated compact subsets.

**Proof.** The open neighbourhoods in ⟨1⟩4 project to open moduli
neighbourhoods. Choose a finite subcover of $\mathcal K$. A change
of marking transports both surfaces in a close pair without changing
the dilatation or the replica degree. Take maxima of the finitely many
degree and distance constants, and over the finitely many assignments
of $k$ junctions if needed. Choose the first depth at which the
distance bound is $\le r$. The geometric progression gives (1).

**⟨1⟩QED.** Steps ⟨1⟩1–2 identify and bound the complex directions,
⟨1⟩3–4 give the finite choices and the induction, and ⟨1⟩5–6 give
actual closed words of the claimed degree.

## Scope of the rate

The construction is by a finite list of choices at each stage after
a geometric library and local coordinates have been fixed. One may
also enumerate all words of pieces through a depth and test marked
distance with slack. No efficient procedure for computing a
Teichmüller coordinate chart or a small library is claimed. The
constant is local in moduli and may grow near degeneration.
[P3-COST](cost.md) supplies a separate explicit bound uniform over
topology and degenerations. The approximation in (1) is of marked
conformal structures. It does not bound derivatives of uniformizing
maps at the temporary discs or the cost of a physical Weyl conversion.
