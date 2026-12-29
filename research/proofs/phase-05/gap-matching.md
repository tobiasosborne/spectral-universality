# P5-MATCH · What coefficient survives matching at the two higher Airy endpoints?

[Register](../../dag.md) · [Uniform phase](gap-phase.md) · Proposed

**Inputs.** Use [P5-GFUN](gap-phase.md) with its two uniformity
regimes, $T=x\sqrt y\to+\infty$ and all orientations there.
Use the classical Airy connection identity and the two-term sector
expansions [P5-AIMATCH](../../glossary.md). Put
$$
 \beta=\left(\frac{z-1}{z+1}\right)^{1/4},\quad
 a=(\beta+\beta^{-1})/2,\quad d=(\beta-\beta^{-1})/2,\qquad
 N=\begin{pmatrix}a&i d\\-i d&a\end{pmatrix}
$$
off $[-1,1]$ with $\beta(\infty)=1$. Write $X_0=E_{12}+E_{21}$,
$J=\operatorname{diag}(1,-1)$ as in P5-GFUN.

**Output.** Outside fixed small endpoint discs write $S=E N$.
At infinity $E=I+E_1/z+\cdots$ has, uniformly,
$$
 E_1=-\frac{i}{16T L(1)}
       \left(1+\frac{L'(1)}{L(1)}\right)J + O(T^{-2}).
 \tag{1}
$$
Every fixed positive Laurent order of $E-I$ is $O(T^{-1})$.
On the upper bank of the combined segment at $0$,
$S_+(0)=(I+O(T^{-1}))N_+(0)$. Laurent coefficients here refer
to the expansion in unswept directions at infinity, differentiable
term by term to any fixed order. No unproved large-gap estimate is used.

**⟨1⟩1.** The outer model $N$ has determinant one, tends to $I$
and solves the constant segment jump obtained by omitting the
exponential in P5-GFUN (4).

**Proof.** $\beta_+=i\beta_-$ on the segment. Direct multiplication
gives $N_+=N_-\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$.
The identity $a^2-d^2=1$ gives the determinant. Also
$X_0 N(-z)X_0=N(z)$ and $[z^{-1}]N$ has zero diagonal and upper
right entry $-i/2$.

**⟨1⟩2.** On a fixed disc about $1$ there is an exact local model
$P_R$ for the jumps of $S$, bounded with bounded inverse at the
endpoint for each fixed $T$, with
$$
 P_R N^{-1}=I+T^{-1}\Delta(z)+O(T^{-2}),\qquad
 \Delta=N\frac{-iJ-6X_0}{72g}N^{-1}
 \tag{2}
$$
on the boundary. The remainder is uniform in the input regimes.

> **⟨2⟩1.** Set $\zeta=T^{2/3}\zeta_0$, with $\zeta_0$ from
> P5-GFUN ⟨1⟩2. Use the three entire functions
> $$
> A=-\omega^2\operatorname{Ai}(e^{i\pi/3}\zeta),\quad
> B=-\omega\operatorname{Ai}(e^{-i\pi/3}\zeta),\quad
> C=\operatorname{Ai}(-\zeta)=A+B,\qquad \omega=e^{2\pi i/3}.
> $$
> Form $\mathcal A$ with first row $(A,B)$ in the wedge to the
> right between the outgoing rays, $(C,B)$ in the upper region,
> and $(A,C)$ in the lower region. Use the $\zeta$ derivatives
> for its second row. Then $\mathcal A e^{iTgJ}$ has the jumps
> of $S$ there.
>
> **Proof.** DLMF (9.2.12) gives the sum identity. Before applying
> the exponential, the upper and lower outward crossings in their
> plus directions give $I+E_{21}$ and $I-E_{12}$. The left incoming
> segment sends $(A,C)$ to $(C,B)$ by their ordered product as in
> P5-GFUN. The functions solve $v''=-\zeta v$ so the determinants
> are constant Wronskians, equal and nonzero by the next step.
>
> **⟨2⟩2.** Let
> $$
> B_0=\frac1{2\sqrt\pi}
> \begin{pmatrix}e^{i\pi/4}&e^{-i\pi/4}\\e^{-i\pi/4}&e^{i\pi/4}\end{pmatrix}.
> $$
> With powers cut along the negative $\zeta$ axis,
> $$
> \mathcal A e^{iTgJ}
> =\zeta^{-J/4} B_0
> \left(I+\frac{-iJ-6X_0}{48\zeta^{3/2}}+
> O(\zeta^{-3})\right)
> \tag{3}
> $$
> on the circle, uniformly up to the banks in each region.
>
> **Proof.** By P5-GFUN, $Tg=2\zeta^{3/2}/3$ in the local
> coordinate. Choose the fixed disc small enough that the two
> mapped right rays have arguments separated from zero and within
> $2\eta$ of the positive direction on the circle, with $\eta$
> reduced if necessary. The Airy arguments in the chosen columns
> then stay a fixed angle from their negative real axis. On the
> upper bank use $\arg(-\zeta)=\arg\zeta-\pi$ for $C$, and on
> the lower use $\arg\zeta+\pi$. DLMF (9.7.5)–(9.7.6) give the
> first two relative corrections for $\operatorname{Ai}(v)$
> and $\operatorname{Ai}'(v)$ as $-5v^{-3/2}/48$ and
> $+7v^{-3/2}/48$ respectively. Including the chain-rule factors
> for the second row, the first correction before extracting $B_0$
> is $\operatorname{diag}(5i,-7i)B_0J/48$. Left multiplication
> by $B_0^{-1}$ gives the matrix in (3). The error is uniform
> since $|\zeta|\asymp T^{2/3}$ on this circle.
>
> **⟨2⟩3.** The prefactor $N(\zeta^{-J/4}B_0)^{-1}$ is
> holomorphic and invertible through the right endpoint.
>
> **Proof.** The jumps of the two matrices agree on the segment,
> since $\operatorname{diag}(-i,i)B_0$ equals $B_0$ times the
> jump in ⟨1⟩1. Their ratio grows at worst like $|z-1|^{-1/2}$,
> so its isolated singularity is removable. The determinant is
> constant and nonzero.
>
> **⟨2⟩QED.** Multiply $\mathcal A e^{iTgJ}$ on the left by this
> prefactor. The result is $P_R$. Step ⟨2⟩2 and
> $\zeta^{3/2}=3Tg/2$ give (2). The Wronskian equals $\det B_0$
> by (3), so $P_R$ has determinant one. Use
> $P_L(z)=X_0P_R(-z)X_0$ at the left endpoint. Reflection reverses
> the plus sides after reorienting left to right, and $X_0$
> conjugates the inverse jumps to the required ones. Its correction
> is $X_0\Delta(-z)X_0$.

**⟨1⟩3.** The correction $\Delta$ is meromorphic through the right
disc with
$$
 \Delta_{11}=\frac{i(6-z)}{72g(z)\sqrt{z^2-1}},\qquad
 \operatorname{Res}_{1}\Delta_{11}
 =-\frac{i}{32 L(1)}\left(1+\frac{L'(1)}{L(1)}\right).
 \tag{4}
$$
It is traceless with equal off-diagonal entries.

**Proof.** Conjugate the two matrices in (2) explicitly. The
diagonal of $NJN^{-1}$ starts with $a^2+d^2$ and that of
$NX_0N^{-1}$ with $2iad$. The two off-diagonals of each conjugate
agree. All entries use linear combinations of
$\beta^{\pm2}/g=(z\mp1)/(g\sqrt{z^2-1})$. This proves the claimed
meromorphic continuation by (5) of P5-GFUN. At $t=z-1$ one has
$$
 g(z)\sqrt{z^2-1}=\tfrac43 L(1)t^2
 \left[1+\left(\tfrac25+\tfrac35 L'(1)/L(1)\right)t+O(t^2)\right].
$$
Expand (3) of P5-GFUN then integrate for this equality. Taking
the coefficient of $t^{-1}$ gives (4).

**⟨1⟩4.** The two oriented circle corrections give $E_1$ to error
$O(T^{-2})$.

> **⟨2⟩1.** Put $E=S P_R^{-1}$ and $S P_L^{-1}$ inside the two
> discs and $E=S N^{-1}$ outside. On the union $\Sigma$ of the
> clockwise circles and exterior ray and segment pieces write
> $E_+=E_-(I+W)$. Then
> $\|W\|_{1}+\|W\|_{2}+\|W\|_\infty=O(T^{-1})$ including any
> fixed polynomial weight.
>
> **Proof.** The plus side on each circle is exterior, so its
> jump is $P_R N^{-1}$ or $P_L N^{-1}$. On the other pieces use
> P5-GFUN (4) and boundedness of $N^{\pm1}$ away from the endpoints.
> The error has removable singularities at the two endpoints by
> the exact local matching. It is bounded in each sector at every
> contour junction for each fixed $T$.
>
> **⟨2⟩2.** In $L^2(\Sigma)$, $\|E_--I\|_2=O(T^{-1})$.
>
> **Proof.** The Cauchy boundary operators on this fixed contour
> are bounded on $L^2$. For the diagonal pieces this follows by
> restriction of the line or circle Fourier projections. Near a
> transverse meeting point of distinct curves the mixed kernel is
> bounded by $C/(u+v)$ in distances from the point. The Schur
> weight $u^{-1/2}$ bounds it since
> $\int_0^\infty v^{-1/2}/(u+v)\,dv=\pi u^{-1/2}$.
> Work with the full circles for the diagonal circle terms.
> Separated bounded pieces and bounded-to-distant tails are
> Hilbert–Schmidt. Distinct unbounded ends have distinct directions
> and the same Schur estimate at infinity. These bounds depend only
> on the fixed geometry. For each fixed $T$, $E-I=O(1/z)$ at
> infinity and the bounded junctions permit Cauchy integration
> over all regions, yielding
> $$
> E(z)=I+\frac1{2\pi i}\int_\Sigma
> \frac{E_-(u) W(u)}{u-z}\,du .
> \tag{5}
> $$
> Taking minus boundary values, the term containing $E_--I$
> has $L^2$ operator norm bounded by the fixed Cauchy norm times
> $\|W\|_\infty$. Absorb it for large $T$ and use ⟨2⟩1.
>
> **⟨2⟩3.** The expansion coefficients of positive degree are
> $O(T^{-1})$. In $E_1$ the leading coefficient is
> $$
> T^{-1}\left(\operatorname{Res}_{1}\Delta+
>             \operatorname{Res}_{-1} X_0\Delta(-z)X_0\right).
> $$
>
> **Proof.** Use the moments of (5), which are absolutely convergent
> by ⟨2⟩1–2 and Cauchy–Schwarz. Expansion on a ray at positive
> angle to the contour ends has a remainder of the next order by
> the weighted versions of those estimates, also after
> differentiation. Replacing $E_-$ by identity costs $O(T^{-2})$.
> The leading term of $E_1$ is minus the integral of the circle
> corrections divided by $2\pi i$. Clockwise orientation gives the
> displayed positive residues.
>
> **⟨2⟩QED.** Reflection makes the sum in ⟨2⟩3 equal to the right
> residue minus its $X_0$ conjugate. In ⟨1⟩3 the diagonal doubles
> and the off-diagonal cancels. This proves (1).

**⟨1⟩5.** The upper-bank estimate at zero holds.

**Proof.** In a fixed small disc about zero the residual jump
$I+W$ on the segment continues holomorphically as $I+O(e^{-cT})$.
Use the upper or lower analytic branch of the algebraic factors
of that jump and the strictly positive lower bound on $H(0)$,
shrinking the disc uniformly by compactness. Keep $E$ on the upper
half and multiply it by this jump on the right on the lower half.
The resulting function is holomorphic on the disc. By (5) and
Cauchy–Schwarz, on a smaller fixed circle the distance to identity
is bounded by $O(T^{-1})(1+|\operatorname{Im}z|^{-1/2})$ off the
real axis, since the local squared Cauchy kernel integrates to
$O(1/|\operatorname{Im}z|)$. This bound is integrable around the
circle. Take the circle mean for the holomorphic function to
obtain $E_+(0)=I+O(T^{-1})$.

**⟨1⟩QED.** The normalized global and local frames of ⟨1⟩1–2,
the residue computation ⟨1⟩3 and the error estimates ⟨1⟩4–5
give the three claims with uniform constants. Both the power
$1/4$ in the outer model and the factor $3/2$ in the local map
enter the numerical coefficient in (1).
