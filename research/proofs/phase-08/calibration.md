# P8-CAL · How do raw errors propagate to the closed amplitudes used in interpolation?

[Register](../../dag.md#p8-cal) · [Interface](INTERFACE.md)

**Inputs.** At a common size and arc triple for each comparison take
a finite list of words whose relative cycles have lengths $1,2,4$.
Use [P1-CAL](../phase-01/calibrate.md) (1), with $G_f>0$,
fixed-point factors one, true normalized scalar $z_f$ in the
sphere-one frame and additive microscopic error $e_f$ inside the
local factor. Allow drifting complex local factors common by
junction and length only under its **full** short witness hypotheses,
including the word $U$ there. For known positive local factors only
the inverse pairs are needed. Write $\delta\le1/40$ for the
largest witness bias as in P1-CAL. Assume effective finite-size
bounds for the list when asking for an a priori size choice.
The desired quantity is $V_f=H_f z_f$ with a specified positive
conversion $H_f$. It can include the smooth metric correction and
the extra normalization of [P8-NET](interpolation.md) (4).
Use absolute log errors on positive factors and additive modulus
errors for complex data.

**Output.** Equations (1)–(3) give a raw measurement schedule for
any requested finite calibrated boxes, or a posteriori bounds
without knowing $|V_f|$. Six positive words of degrees two and four
suffice for the calibration, in addition to the stated assumptions.
For one common interpolation passport, (4) gives an alternative
using one connected sphere of degree $n+g$. Step 5 gives the
special torus interfaces and their logical limits.

**⟨1⟩1.** Measure each inverse-pair $Y_{pq,k}=W_N(D_{pq,k})/G_{pq,k}$
to positive log error $\nu$, including the error of $G_{pq,k}$.
For the three distinct junctions $p,q,r$ set
$$
 \widehat t_{p,k}=
 \left(\frac{\widehat Y_{pq,k}\widehat Y_{pr,k}}
             {\widehat Y_{qr,k}}\right)^{1/2}.
$$
For each word take the product $\widehat P_f$ over its $b_f$
nontrivial cycles of the applicable $\widehat t_{p,k}$.
Let $\gamma_f$ bound the log error of $\widehat H_f/\widehat G_f$
against $H_f/G_f$, let $H_f^+\ge H_f$, and let $s_f$ bound
the additive raw error on $\widehat W_f$. Define
$$
 \begin{aligned}
 v &=\tfrac32(-\log(1-\delta)+\nu),\qquad h_f=b_f v+\gamma_f,\\
 \widehat V_f&=\frac{\widehat H_f\widehat W_f}
                         {\widehat G_f\widehat P_f},\\
 A_f&=H_f^+ e^{h_f}e_f+
              \frac{\widehat H_f s_f}{\widehat G_f\widehat P_f},
 \qquad \theta_f=e^{h_f}-1+8b_f\delta .
 \end{aligned}
$$
In the positive factor case omit $8b_f\delta$. Then
$$
 |\widehat V_f-V_f|\le A_f+\theta_f|V_f| .                    \tag{1}
$$

**Proof.** By P1-CAL steps 2–4 the phases multiply to within
$8b_f\delta$ of one on a closed word and each positive local
calibrator has log error at most $v$ versus the actual factor
modulus. Including the frame errors the total moduli change
by a factor in $[e^{-h_f},e^{h_f}]$. The difference of a complex
multiplier from one is at most its radial error plus the unit-phase
error. Apply this to $V_f$, and charge $H_f^+e^{h_f}$ on the
additive bias. Divide the numerator measurement error by the
actual positive estimated divisor.

**⟨1⟩2.** When $\theta_f<1$ one has
$$
 |V_f|\le\frac{|\widehat V_f|+A_f}{1-\theta_f},\qquad
 |\widehat V_f-V_f|\le
       \frac{A_f+\theta_f|\widehat V_f|}{1-\theta_f}.         \tag{2}
$$
This suffices for the one-time upper norm witness of
[P8-NORM](norm.md). For the subsequent interpolation grid one
can alternatively use
$$
 |V(\mathbf A)|\le B_X\prod_i(1-|A_i|^2)^{-c_+/8}
$$
in (1).

**Proof.** Substitute $|V_f|\le|\widehat V_f|+
|\widehat V_f-V_f|$ and rearrange. For the grid apply
P8-NET (3) and its step 6 with the norm bound of P8-NORM.
Thus getting the first upper bound does not require the unknown
norm as an error input. Products of connected components with
respective centres $x_i$ and errors $u_i$ use the absolute error
$\prod_i(|x_i|+u_i)-\prod_i |x_i|$ by expansion.

**⟨1⟩3.** A size and shot schedule can use only finite Hilbert
dimensions for the divisor floors. If the intervening arc has
dimension $D_{pq}$, then
$$
 D_{pq}^{\,1-k}\le W_N(D_{pq,k})\le1,\qquad
 W_4\ge(\dim A\cdot\dim C)^{-3}.                              \tag{3}
$$
Here $\dim A,\dim C$ denote spin Hilbert dimensions. Known
stronger bounds can be used in place of (3).

**Proof.** The first word is the marginal power sum by P1-CAL
step 1. Apply convexity to its eigenvalues. For the square apply
[R1](../replicas.md) and convexity of $x^4$ to the real eigenvalues
of $X$ of trace one. These are size-dependent lower bounds.

For example, for $0<\nu\le1$ it suffices to measure each positive
inverse-pair numerator to absolute error
$D_{pq}^{1-k}\nu/4$ and its geometric factor to log error $\nu/2$.
Use $|\log(1+x)|\le2|x|$ for $|x|\le1/2$.
If $G_{pq,k}$ is bracketed between positive $G^-,G^+$,
use the interval $[e^{-\nu}D_{pq}^{1-k}/G^+,e^\nu/G^-]$
for $\widehat Y_{pq,k}$. This gives a computable lower bound
$P_f^-$ for $\widehat P_f$ by interval substitution.
For a desired $u_f$ with $|V_f|\le B_f$, choose the common
size and log tolerances so that
$H_f^+ e^{h_f} e_f+\theta_f B_f\le u_f/2$,
then require
$s_f\le u_f P_f^-/(2 J_f^+)$ where
$J_f^+\ge\widehat H_f/\widehat G_f$.
For the first witness just require $\theta_f<1/2$ and finite
$A_f$. Such choices are effective when the deterministic biases
have known vanishing upper bounds for each fixed word and the
conversion $H_f^+$ is fixed or bounded uniformly in size.
For more general size-dependent conversions require the displayed
products to be small directly. Use [P8-RAW](raw.md) step 1 with
half the complex tolerance per quadrature and step 3 to sum
preparations and sites. In the first witness (2) also permits
progressively refined data with summable failure allowances.
Include numerical error in the budgets before using the tests.

**⟨1⟩4.** For a P8-NET grid with the mesh restrictions of
[P3-SPHERE](../phase-03/sphere.md), take its sphere $B$ of degree
$n+g$ matching all nontrivial cycles. This alternative only needs
the common complex factor model of P3-SPHERE step 5 with finite
bias bounds. Write $c_f=H_f G_B/G_f$ with $|c_f|\le C_f$,
$|\widehat c_f-c_f|\le u_c$, $R=\widehat W_f/\widehat W_B$.
If $e_B<1$ and $|\widehat W_B|>s_B$, then
$$
 |\widehat c_f R - V_f|
 \le u_c|R|+
 C_f\frac{s_f+s_B|R|}{|\widehat W_B|-s_B}
 +\frac{H_f^+ e_f+e_B|V_f|}{1-e_B}.                           \tag{4}
$$
Apply (2) with the corresponding additive and relative terms
if $e_B<1/2$.

**Proof.** Direct division cancels every common local factor by
P3-SPHERE steps 4–5. Subtract the true raw ratio from $R$,
using $|\widehat W_B|-s_B$ as a lower bound for $|W_B|$.
Apply the triangle inequality for the remaining scale and
finite-size errors. This method trades a potentially small
high-degree denominator for a single auxiliary measurement.
It is optional when using steps 1–3.

**⟨1⟩5.** Under the specific inputs of
[P1-THERM](../phase-01/thermal.md) step 4, its (3) supplies
$w(N),b_L(N)$ for P8-RAW on the torus queries of P8-CIRCLE.
For **any** finite pure state the normalized complex torus
readout bound $L_q=1$ suffices. The exact limiting recognition
test and a finite bias certificate are distinct requirements.

**Proof.** [P2-T](../phase-02/rows.md) (1)–(2) bound the
normalized word by a positive row trace, at most one, without
the continuum identification. P1-THERM then bounds the error
to the prescribed trace under its local and sewing hypotheses.
Alternatively [P2-U](../phase-02/circle.md) steps 1–5 give an
ordinary trace on the limiting table if their width, sector and
turn tests pass, with vacuum simplicity tested separately.
They give no finite-size radius. Even a unique microscopic
ground state and all rectangular limits do not force the
rotated square by [P2-H](../phase-02/parents.md) and its
[P2-K](../phase-02/qubits.md) examples. Those parents have
size-dependent interactions of growing range. They do not address
a fixed finite-range chain.

**⟨1⟩QED.** Steps 1–3 give the free-standing finite readout
budget, step 4 a single-passport alternative, and step 5 the
torus supply and scope. No normalization is inferred at a
different angular convention, Euler scale or unknown metric
multiplier. Finite positive-denominator observations alone do
not prove the local factor model.
