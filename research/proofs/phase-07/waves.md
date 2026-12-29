# P7-NLS · Predict one focusing catastrophe from intensities around another

**Standing.** Proposed conditional transfer using the two asymptotic
windows of Bertola and Tovbis. The physical inputs below state the
precise accuracy needed. In particular a relative complex error at
a vanishing field is not presumed. The inverse and its transfer
bounds use [P7-RINGS](rings.md) and
[P5-CUBIC](../phase-05/cubic.md).

## Physical inputs

**Inputs.** Take two independently calibrated realizations $j=A,B$
of
$$
 i\epsilon_j Q_{j,t}+\epsilon_j^2 Q_{j,xx}
                         +2|Q_j|^2 Q_j=0
$$
near generic gradient catastrophes $(x_j^0,t_j^0)$.
The intended class is [P7-BT](../../glossary.md#p7-bt) Definitions
2.1–2.3, the solitonless inverse-scattering class with admissible
reflection coefficient there, with the regular genus-zero construction
and nondegenerate catastrophe of §§2–3. In particular the endpoint
$\alpha_j=a_j+i b_j$ at catastrophe has $a_j$ real, $b_j>0$, and
the local coefficient $C_j=(5C_{1,j}/4)^{2/5}$ in (3-44) is nonzero.
Fix the branch by that local conformal map. Assume the following
specific consequences of the analysis for the chosen preparations.
These are the only NLS asymptotics used.

* The same marked tritronquée $Y''=6Y^2-v$, with the two vanishing
  multipliers $\beta_0=\beta_{-1}=0$ of P7-BT Theorem 4.1, occurs
  in both charts. There is a common compact region of the $v$ plane
  containing the two rings and their interior, with local inverse
  charts for small $\epsilon_j$. Put
  $$
  D_j(X,T)=-i\sqrt{2i b_j/C_j}\,[X+2(2a_j+i b_j)T].
  $$
  At $(x,t)=(x_j^0,t_j^0)+\epsilon_j^{4/5}(X,T)$ the exact
  Painlevé coordinate is $v_j=D_j(X,T)+O(\epsilon_j^{2/5})$
  uniformly on the required bounded charts. Use the sharper
  Corollary 3.2 (3-49) here. If only the weaker $O(\epsilon_j^{1/5})$
  in (5-21) is known, retain that weaker coordinate error in the
  centre formula below.
* On compact sets a positive distance from poles, assume the
  amplitude law of P7-BT Theorem 5.2 (5-19),
  $$
   |Q_j|=b_j-2\epsilon_j^{2/5}\Im(Y(v_j)/C_j)
                  +O(\epsilon_j^{3/5}).
   \tag{1}
  $$
  Its rapidly oscillating phase is not measured.
* For every interior pole $p$ use the centre
  $c_{B,p}=v_B^{-1}(p)$ and take the following **additive** form
  of the inner profile, in coordinates
  $(x,t)=c_{B,p}+\epsilon_B(\xi,\eta)$:
  $$
   Q_B=e^{i\chi} b_B\bigg(
    1-4\frac{1+4i b_B^2\eta}
       {1+4b_B^2(\xi+4a_B\eta)^2+16 b_B^4\eta^2}
                   +O(\epsilon_B^{1/5})\bigg) .
   \tag{2}
  $$
  Assume uniformity on the fixed compact core of interest, with
  continuous field and continuous real carrier phase $\chi$ there.
  See Theorem 6.3 and (6-42)–(6-48). For conclusions about positions
  in the outer chart only, (2) is unnecessary.

Use two circles of centre $v_0$ and radii $r,R$ as in P7-RINGS, in a
pole-free closed annulus with the quantitative hypotheses there.
The physical measurements on $A$ use the ellipses
$(x_A^0,t_A^0)+\epsilon_A^{4/5}D_A^{-1}(v_0+\rho e^{i\theta})$.
Assume absolute intensity error $\le e_I$ on both and exact calibration
of their displayed coordinate maps. Put
$$
 e=\epsilon_A^{1/5}+\frac{e_I}{4b_A\epsilon_A^{2/5}}+e_{\rm alias},
 \tag{3}
$$
where $e_{\rm alias}=0$ for exact angular integrals, or the second
term of the last bound of P7-RINGS for equally spaced samples.
Take small enough $e$ and enough modes for the asserted outputs.

**Output.** The ring measurements on $A$ identify all interior spikes
of $B$ in the following sense. They give a list of predictions
$\widehat c_{B,p}$ with one per interior pole, satisfying
$$
 \widehat c_{B,p}
  =(x_B^0,t_B^0)+\epsilon_B^{4/5}D_B^{-1}(\widehat p),\qquad
 |\widehat c_{B,p}-c_{B,p}|
    =O\big(\epsilon_B^{4/5}(e+\epsilon_B^{2/5})\big).
 \tag{4}
$$
If $e=o(\epsilon_B^{1/5})$, this is smaller than the physical
width scale $\epsilon_B$, and the rescaled intensity profiles are
predicted on each compact inner window. The same measurements
give the cubic oscillators, with the accuracy of P7-RINGS (5).
For a nonempty interior pole list they predict the subleading
outer intensity of $B$ on any fixed compact interior patch separated
from the poles. For each fixed core about a centre containing its
two model zeros in the interior, (2) guarantees zeros of opposite
total index there and specifies their localization and the peak
height as in ⟨1⟩4. No uniqueness of a microscopic zero or peak
is claimed.

## Proof

**⟨1⟩1.** The measurements reduce to the two traces of P7-RINGS
with mode errors $O(e)$.

**Proof.** $D_j$ is real-linearly invertible since the coefficient
of $T$ relative to $X$ has imaginary part $2b_j>0$. The exact chart
on the ellipses stays a fixed distance from the finite pole set
for sufficiently small $\epsilon_A$. Square (1) on those sets.
The measured number
$(b_A^2-|Q_A|^2)/(4b_A\epsilon_A^{2/5})$ equals
$\Im(Y(v)/C_A)$ at the intended $v$ with uniform error
$O(\epsilon_A^{1/5})+O(e_I/(4b_A\epsilon_A^{2/5}))$.
Indeed the coordinate perturbation costs $O(\epsilon_A^{2/5})$
in this normalized variable by bounded derivatives on the annulus.
Integrating or summing the errors and using P7-RINGS ⟨1⟩5 gives
the stated estimate. No derivative of the NLS error is used.

**⟨1⟩2.** The estimates of (4), the oscillator claim and the
profile accuracy follow.

**Proof.** P7-RINGS ⟨1⟩1–3 gives the count and pole errors $O(e)$,
then the accessory errors $O(e+N^4\alpha^N)$ using modes through $N$
under its separation hypotheses. The oscillator equation is
$\psi''=(4\lambda^3-2p\lambda-28h_p)\psi$ with the lifted
P5-CUBIC frames at $-p$ and branch choices transported as in
P7-RINGS. The target coordinate estimate and bounded linear inverse
give (4). Shifting (2) to the predicted centre now costs
$O(e/\epsilon_B^{1/5}+\epsilon_B^{1/5})$ in the rescaled intensity
on compact sets, by smoothness of the rational profile on a slightly
larger compact set. This uses exactly the smallness condition in
the output. If only the weaker coordinate estimate in the first
input is available, the error in (4) includes $O(\epsilon_B)$
and the sub-width conclusion requires an additional calibration.

**⟨1⟩3.** A recovered pole also fixes the unknown constant in the
regular part stably, giving the outer prediction.

**Proof.** Assume at least one interior pole. With $G$ of P7-RINGS,
the zero constant Laurent term of $Y$ at $p$ gives
$G(p)=-\sum_{q\ne p}(p-q)^{-2}$ over the other interior poles.
Together with the positive Taylor coefficients in P7-RINGS (3)
this fixes $G(v_0)$. For a compact interior patch
$|v-v_0|\le r_1<R$, also at positive distance from the poles,
choose $\max(r_0,r_1)/R<\alpha<1$. The argument in P7-RINGS
⟨1⟩3 for the undifferentiated series gives uniform reconstruction
error $O(e+\alpha^N)$ for $Y$ there. The target intensity is therefore
$$
 b_B^2-4b_B\epsilon_B^{2/5}\Im(\widehat Y(v)/C_B)
 +O\big(\epsilon_B^{3/5}+\epsilon_B^{2/5}(e+\alpha^N)\big)
$$
at points specified using the leading chart. The target phase and
its fast variation do not enter.

**⟨1⟩4.** The inner approximation gives a robust statement about
zeros and peak locations at the target.

**Proof.** Drop the nonvanishing carrier and scale of (2) and put
$u=-4b_B^2\eta$, $v'=2b_B(\xi+4a_B\eta)$. This linear change
has positive determinant $8b_B^3$. The model field is
$F=(u^2+v'^2-3+4iu)/(1+u^2+v'^2)$. Its only zeros are
$(0,\pm\sqrt3)$, with real Jacobian determinants of signs
$\mp1$ since the numerator determinant is $-8v'$.
On small fixed disjoint discs about them the boundary fields
remain nonzero under the additive perturbation. Homotopy of the
boundary winding gives opposite total indices and at least one
zero inside each. The model grows at least linearly in distance
near either simple zero and is bounded below off those discs in
the compact core. All actual zeros there are therefore within
$O(\epsilon_B^{1/5})$ in scaled coordinates of a model zero.
Equivalently they occur at
$c_{B,p}+\epsilon_B(\pm\sqrt3/(2b_B),0)+O(\epsilon_B^{6/5})$.

Writing $r'^2=u^2+v'^2$, one has
$9-|F|^2=(8u^2+24v'^2+8r'^4)/(1+r'^2)^2$.
Thus on a fixed compact core containing the origin in its interior
the maximal field modulus is $3b_B+O(\epsilon_B^{1/5})$ and every
maximizer lies $O(\epsilon_B^{1/10})$ from the model centre in
scaled coordinates. Neither a multiplicative field estimate at
the nodes nor a bound on derivatives of the remainder was needed.

**⟨1⟩QED.** The calibrated annulus gives (3) by ⟨1⟩1. Steps
⟨1⟩2–3 transfer both spike and outer information, and ⟨1⟩4
specifies exactly what the inner uniform approximation forces.
The two realizations can have different scattering profiles and
different charts. Equality of an unmarked scaling exponent does
not certify the common Painlevé branch assumed here.
