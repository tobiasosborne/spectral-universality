# P7-PULSE · A regular-singular pulse converging to the Landau–Zener connection

**Standing.** Proposed test of [P7-CONF](confluence.md). The
Allen–Eberly probability and its linear-crossing limit are classical,
see [P7-TV](../../glossary.md#p7-tv) §III B, (15)–(20). The task here
is to match the *complex* physical end frames to an irregular limit
with a quantified error and retain a beyond-all-orders correction.
All phases are specified below.

**Inputs.** In units $\hbar=1$ set $J=\operatorname{diag}(1,-1)$,
$X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$.
Use positive $g$ in a fixed compact subset of $(0,\infty)$ and
$T\to\infty$ with $T>g$. Compare the two real-time evolutions
$$
 i\partial_t\psi=(T\tanh(t/T)J+g\operatorname{sech}(t/T)X)\psi,
 \qquad
 i\partial_x\psi=(xJ+gX)\psi .
 \tag{1}
$$
In the first use $x=T\sinh(t/T)$. Put
$L=T^2$, $\delta=g^2/2$, $\delta_T=L-\sqrt{L^2-g^2L}$.
Mark the negative and positive real ends by the unique fundamental
matrices $Y_\pm$ satisfying $Y_\pm(x)=(I+o(1))e^{-i\Theta(x)J}$
as $x\to\pm\infty$, using
$$
 \Theta_T(x)=\tfrac L2\log(1+x^2/T^2)+\delta_T\log(\sqrt2 T),
 \qquad
 \Theta_\infty(x)=x^2/2+\delta\log(\sqrt2|x|).
 \tag{2}
$$
Use real logs there. Continue along the real axis. The first
connection column is $(A,B)^T$ in $Y_-=Y_+ S$,
$S=\left(\begin{smallmatrix} A&-\bar B\\B&\bar A\end{smallmatrix}\right)$.
Use the Gauss connection [P7-GAUSS](../../glossary.md#p7-gauss)
and [P7-GAMMA](../../glossary.md#p7-gamma).

**Output.** The finite problem is Fuchsian with three regular
singular points tending together in the inverse coordinate. The
limiting equation has an irregular point of order three in that
coordinate. The normalized physical connections satisfy
$$
\begin{aligned}
 A_T&=\frac{\cosh(\pi(L-\delta_T))}{\cosh(\pi L)},\\
 B_T&=(2L)^{-i\delta_T}
 \frac{i\,2^{2iL}\Gamma(1/2+iL)^2}
      {gT\,\Gamma(i\delta_T)\Gamma(i(2L-\delta_T))},\\
 A_\infty&= e^{-\pi\delta},\qquad
 B_\infty=\frac{2\sqrt\pi\, e^{3\pi i/4} e^{-\pi\delta/2}}
                    {g\Gamma(i\delta)},\qquad
 S_T-S_\infty=O(T^{-2}).
\end{aligned}
\tag{3}
$$
In particular the survival probability retains a computable exponential
term *after removing the full analytic part*,
$$
 e^{2\pi\delta_T}|A_T|^2
  =1+2(e^{2\pi\delta_T}-1)e^{-2\pi T^2}
         +O(e^{-4\pi T^2}).
 \tag{4}
$$
All bounds are uniform on the stated compact sets. The real-ray
connection is a marked product of continuation data. This result
does not identify it with any one triangular Stokes jump.

## Proof

**⟨1⟩1.** The regular singularities genuinely coalesce.

**Proof.** The changed first equation is
$i\psi_x=(xJ+gX)\psi/(1+x^2/T^2)$. Its coefficient one-form has
simple poles at $x=\pm iT$ and infinity. In $w=1/x$ the poles
are at $\mp i/T$ and zero. The limiting one-form is
$i(J/w^3+gX/w^2)dw$, with distinct leading eigenvalues.
The finite and limiting real-axis equations have traceless Hermitian
Hamiltonians, so their propagators are unitary with determinant one.

**⟨1⟩2.** The two matched end normalizations exist uniquely and
the finite connections converge to the declared infinite connection.

> **⟨2⟩1.** The matching phases in (2) agree in the overlap after
> including the energy correction on the finite tails.
>
> **Proof.** On $|x|\ge R>2g$ diagonalize $xJ+gX$ by the real
> rotation of angle $\tfrac12\arctan(g/x)$, taking eigenvalues
> $\pm\operatorname{sgn}(x)\sqrt{x^2+g^2}$ in that order.
> The rotation differs from identity by $O(R^{-1})$ and its
> derivative has integrated norm $O(R^{-1})$ on each tail.
> In the rotated frame remove the diagonal phase. The residual
> conjugation is unitary, so integration from either infinity
> with limiting identity gives a unique correction of norm
> $O(R^{-1})$ by the ordered series bound of P7-CONF ⟨1⟩1.
> For the finite problem an antiderivative of the first diagonal
> frequency, agreeing with (2) up to $o(1)$ at each end, is
> $$
> \Theta_T(x)-
> \int_{|x|}^\infty
>   \frac{\sqrt{u^2+g^2}-u}{1+u^2/T^2}\,du .
> $$
> At $|x|=R$ the integral is
> $\delta\log(T/R)+\tfrac{\delta}{2}\log(1+R^2/T^2)+O(R^{-2})$,
> by $\sqrt{u^2+g^2}-u=\delta/u+O(u^{-3})$. At the limiting
> ends the antiderivative differs from $\Theta_\infty$ by
> $O(R^{-2})$ from that same expansion. For $R\le T/2$ the phase
> mismatch at the two ports is therefore
> $O(R^4/T^2+R^{-2}+T^{-2}\log T)$, using
> $\delta_T-\delta=O(T^{-2})$. The ordering at the negative end
> uses the negative first frequency, which accounts for the
> same even antiderivative.
>
> **⟨2⟩2.** The relative transport on the middle interval converges.
>
> **Proof.** On $[-R,R]$ conjugation by the limiting frame preserves
> norms. The integrated coefficient difference is
> $O((R^4+g R^3)/T^2)$. Take $R=T^{2/5}$ in ⟨2⟩1 and apply
> P7-CONF (2) from the two ports to zero. This proves convergence
> at rate $O(T^{-2/5})$ without a special-function comparison.
> Existence of the limiting frames was obtained in ⟨2⟩1 by the
> integrable rotated residual. Any two solutions with the same
> asymptotics differ by a constant which must be identity by
> unitarity of the asymptotic factors.
>
> **⟨2⟩QED.** The two connections compare real physical end frames,
> and the convergence justifies extracting the limiting connection
> from the finite one.

**⟨1⟩3.** The exact finite connection has the first two entries
in (3).

**Proof.** For $u=t/T$ remove the diagonal factor
$\exp(-iL\log(\cosh u)J)$ and write the first column in that
frame as $(a,b)^T$, starting at $(1,0)^T$ at $-\infty$ before
the constant phase renormalization. Then
$$
 a_u=-igT(\cosh u)^{-1+2iL}b,\qquad
 b_u=-igT(\cosh u)^{-1-2iL}a .
$$
For $z=(1+\tanh u)/2$ eliminate $b$ to obtain
$$
 z(1-z)a_{zz}+c(1-2z)a_z+g^2 T^2 a=0,\qquad c=1/2+iL .
$$
The initial condition selects the Gauss function
$F(\alpha,\beta;c;z)$ with
$\alpha=i\delta_T$, $\beta=i(2L-\delta_T)$.
Indeed $b=i\,2^{2iL}[z(1-z)]^c a_z/(gT)$ vanishes at zero
for this analytic solution, and a nonzero second branch there
would give a nonzero limiting $b$.

Along $0<z<1$ the two coefficients at the right are
$\Gamma(c)\Gamma(1-c)/(\Gamma(c-\alpha)\Gamma(c-\beta))$
and $\Gamma(c)\Gamma(c-1)/(\Gamma(\alpha)\Gamma(\beta))$
multiplying analytic units with leading powers $1$ and
$(1-z)^{1-c}$ by the Gauss connection. The first is $A_T$ by
reflection. Differentiating the second and using the expression for
$b$ gives the displayed $B_T$ before its factor $(2L)^{-i\delta_T}$.
The same right basis change
$\exp(-i\delta_T\log(\sqrt2 T)J)$ at both ends conjugates the
raw connection and supplies precisely that factor on the lower
entry.

**⟨1⟩4.** The limits and the sharpened rate in (3) follow.

**Proof.** Duplication gives
$$
 \frac{2^{2iL}\Gamma(1/2+iL)^2}{\Gamma(2iL-i\delta_T)}
 =2\sqrt\pi\,
   \frac{\Gamma(1/2+iL)}{\Gamma(iL)}
   \frac{\Gamma(2iL)}{\Gamma(2iL-i\delta_T)} .
$$
The two ratios are $(iL)^{1/2}(1+O(L^{-1}))$ and
$(2iL)^{i\delta_T}(1+O(L^{-1}))$ with principal logs by Stirling
on closed subsectors away from the negative axis. Uniformity for the
bounded shifts follows by expanding the shifted log in that formula
with its sectorial remainder. Cancel the phase in ⟨1⟩3 and use
$\delta_T=\delta+g^4/(8T^2)+O(T^{-4})$.
This gives the limit $B_\infty$ and rate in (3). The cosh ratio
gives the other limit with the same rate. By ⟨1⟩2 these are the
connection entries of the second equation of (1). Omitting the
counterterm in (2) leaves an oscillatory factor $(2L)^{i\delta_T}$
with no limit for fixed $g>0$ although the probabilities converge.

**⟨1⟩QED.** For (4) square
$e^{\pi\delta_T} A_T=(1+e^{-2\pi L}e^{2\pi\delta_T})/
(1+e^{-2\pi L})$. The factor $e^{-2\pi\delta_T}$ removed from
the probability is analytic in $T^{-2}$ at zero and includes every
power correction. Together with ⟨1⟩1–4 this proves the claimed
confluence and both error scales.
