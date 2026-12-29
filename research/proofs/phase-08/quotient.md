# P8-RATIO · Do the local and metric factors cancel on the four-point diagrams?

[Register](../../dag.md#p8-ratio) · [Exact cover](tile.md)

**Inputs.** In [P8-TILE](tile.md) fix $a,D$ throughout the list.
Use ordinary [P4-frame](../../glossary.md#p4-frame) and
[P4-representation](../../glossary.md#p4-representation) with
$Z=Z(i)>0$ and $R_*=1/Z$ available from the rotated square.
Let $F$ have the smooth profile of P8-TILE step 5,
$A=\|T_F\|_{\rm HS}^2>0$ (positive by the vacuum in
[P8-CHART](charts.md) step 1), and $X=T_F/\sqrt A$.
For a matched graph $\Gamma$ with $V$ occurrences, $K=\sum k_e$,
write $Z_\Gamma$ for its ordinary smooth closed scalar. Include
as one distinguished graph $B$ the double closing $F^\dagger F$
with no extra lengths or twists, whose scalar is $A$.
The square $\square$ has $W_\square=W_4$.

For a finite comparison assume the positive local scale model
of [P1-FRAME](../phase-01/frame.md) and
[P1-SEW](../phase-01/sewing.md) (1), at the same size, charts,
regulators and cuts. In the actual smooth frames this means
$W_f=L_f G_f(z_f+\varepsilon_f)$, $|\varepsilon_f|\le e_f$,
where $L_f$ is the product over nontrivial cycles of a positive
factor $l_{p,k}$ common by junction and length. Use $z_f=Z,A,Z_\Gamma$
respectively. This form with stated errors is sufficient without
requiring the particular local tests of P1-SEW. An alternative
complex factor model is given in step 4. For disconnected words
take products with propagated errors.

**Output.** Only $W_\square$, the double $W_B$, the square
calibration $R_*$ and the requested graph values are needed.
At $m=D^2(4aV+K)$, put $m_B=8aD^2$. The estimator
$$
 \widehat Y_\Gamma=
 \frac{\widehat W_\Gamma}
      {\widehat W_\square^{D^2 K}\,|\widehat W_B|^{V/2}}\,
                  \widehat R_*^{-(D^2-1)K}                   \tag{1}
$$
targets the normalized coefficient sum
$Y_\Gamma=R_*^K Z_\Gamma/A^{V/2}$ in [P8-SEW](sew.md) (1)
for vertices $X$ and their adjoints. Equation (3) below
certifies its complex absolute error, including for odd $V$
or $Y_\Gamma=0$. No estimation of an individual local multiplier
or high-genus uniformizing map enters (1).

**⟨1⟩1.** There are positive common factors $s,p$ with
$$
 \begin{aligned}
 W_\square&=s(Z+\varepsilon_\square),\\
 W_B&=s^{m_B}p^4(A+\varepsilon_B),\\
 W_\Gamma&=s^m p^{2V}(Z_\Gamma+\varepsilon_\Gamma).            \tag{2}
 \end{aligned}
$$

**Proof.** By P8-TILE the cycle counts relative to $m$ squares
replace two half-turn cycles by one four-cycle at the last
junction for each of $2V$ simple points. By its (3) the metric
factor has precisely the corresponding fixed positive multiplier
$P$ per point. Thus $s=L_\square G_\square$ and
$p=P\,l_{\infty,4}/l_{\infty,2}^2$. The double has two vertices
and $K=0$. The ordinary smooth double is the squared norm by
[P4-SEW](../phase-04/sewing.md) step 2.

**⟨1⟩2.** For exact model values with zero errors, (1) gives
$Y_\Gamma$, with $|Y_\Gamma|\le1$ when all $k_e\ge1$.

**Proof.** The exponents of $s$ cancel because
$m=m_B V/2+D^2K$, and those of $p$ cancel exactly. The square
denominator contributes $Z^{-D^2K}$ and the calibration contributes
$Z^{(D^2-1)K}$. Each vertex has been divided by $\sqrt A$.
Insert the diagonal cylinders in P8-SEW step 1 to obtain the
claimed target and modulus bound for $k_e\ge1$. In this bound
we require positive inserted lengths on the queried graph as in
P8-SEW. For $K=0$ the algebraic identity still holds, with the
separate double evaluation above. Already normalized graph
values with some zero lengths may require a separate norm bound.

**⟨1⟩3.** Suppose the respective raw modulus errors are
$\sigma_f$, take $\widehat W_\square$ real and $\widehat R_*$
positive, and put
$$
 \begin{aligned}
 u_\square&=(e_\square+\sigma_\square/s)/Z,\\
 u_B&=(e_B+\sigma_B/(s^{m_B}p^4))/A,\qquad
 u_* \ge |\widehat R_*/R_*-1|,\\
 h&=-D^2K\log(1-u_\square)-(V/2)\log(1-u_B)
                         -(D^2-1)K\log(1-u_*).
 \end{aligned}
$$
Use certified upper bounds $u_\square,u_B,u_*<1$, dropping
zero-exponent terms. Then $\widehat W_\square>0$ whenever needed,
the double divisor is positive, and
$$
 |\widehat Y_\Gamma-Y_\Gamma|
 \le (e^h-1)|Y_\Gamma|
   + e^h R_*^K A^{-V/2}\left(e_\Gamma+
              \frac{\sigma_\Gamma}{s^m p^{2V}}\right).          \tag{3}
$$

**Proof.** Divide each estimated denominator in (1) by its
positive unperturbed value from (2). For $B$ use
$||x|-y|\le|x-y|$ for $y>0$. Each relative factor is in
$[1-u,1+u]$ and its absolute log error is at most $-\log(1-u)$.
The total positive multiplier thus differs from one by at most
$e^h-1$. Apply (2) to the numerator and add its readout error.
No independence between the denominators and numerators is used.
One may use lower bounds for the scales in these tests, or
measure coarse positive lower bounds with the scaling errors
accounted for. With $A$ unknown, an independent lower bound on
the actual vacuum entry of $T_F$ follows from the ratio of
the smooth filled sphere to the fourth power of the cap norm by
the proof of P8-CHART step 1 in the sphere-one frame.

**⟨1⟩4.** For complex common local factors under the restricted
witness hypotheses of [P1-CAL](../phase-01/calibrate.md), (2)–(3)
remain sufficient with moduli in the definitions of $s,p$ and
with each $e_f$ increased by $8b_f\delta |z_f|$, where $b_f$
is its nontrivial cycle count and $\delta\le1/40$ the witness
error. The unknown positive denominators also admit finite
lower estimates from [P8-CAL](calibration.md) steps 1–3.

**Proof.** The closed-word phase differs from one by at most
$8b_f\delta$ by P1-CAL step 3. Multiplication of an additive
error by that phase preserves its modulus. This restores (2)
with the stated increase. For a graph with positive inserted
lengths the additional normalized error uses $|Y_\Gamma|\le1$
and for the double and square the relative increase is simply
$8b_f\delta$. Use the positive modulus calibrators of P8-CAL
to lower bound the products $s^m p^{2V}$, including the geometric
factor. Alternatively (1) can be used without knowing their values
if independent lower bounds and bias rates are supplied.
A square readout alone cannot select the phase of a general
uncalibrated factor.

**⟨1⟩QED.** The cancellation in steps 1–2 and the separate errors
in steps 3–4 apply simultaneously to a common finite list.
[The sign protocol](raw.md) supplies the raw errors. The quotient
fixes the positive scale by an actual reflected double. The
calibration requires a supplied trace and a compatible metric
convention. It does not derive these from the rectangular limits.
