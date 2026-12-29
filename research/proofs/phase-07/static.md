# P7-STAT · Do the two fusion residues force the static determinant?

**Standing.** Proposed derivation of Krajnik's identity, following
[P7-KRF](../../glossary.md#p7-krf) §4. The local matrix checks below
supply the static input to the spin-tail calculation without importing
an asymptotic or a Wick property.

**Inputs.** Use [P7-REM](removal.md) for the folded vertex and
[P7-FR](freezing.md) for its finite transfer construction, notation
and pole restrictions. Start with generic $\Delta>0$ and
$0<\nu<1$ and continue the resulting germs to $\Delta\ge0$,
$0\le\nu\le1$. All orders $k$ are fixed positive integers for this
identity. Write $a=1-\nu$, $b=\nu$. Use $s$ as the singlet index only
within this calculation.

**Output.** The mixed germ (5) of P7-REM is
$$
 \mathcal W_k(w,z)=\frac{\prod_{i,j}p(w_i,z_j)}{D(w)D(z)}
 \det_{i,j}\left[
 \frac{ab/d_0(w_i,z_j)+b^2/d_1(w_i,z_j)}{p(w_i,z_j)}
 \right].
 \tag{1}
$$
This is (4.40) of [P7-KRS](../../glossary.md#p7-krs). Apparent
denominators $p$ are removed by expanding the determinant. The result
is an identity of rational functions after continuation.

## Proof

**⟨1⟩1.** With one bra variable $w$ and ket variable $z$, abbreviate
$G=g(w)g(z)$ and omit the arguments of $p,d_0,d_1$. The normalized
stationary matrix of P7-FR in order $+,0,-,s$ has only the following
nonzero candidates,
$$
\begin{aligned}
 X_{++}&=2G(ab/d_0+a^2/d_1),&
 X_{--}&=2G(ab/d_0+b^2/d_1),\\
 X_{00}&=1+4ab\,p^2/(d_0 d_1),&
 X_{ss}&=1,\qquad X_{s0}=X_{0s}=a-b .
\end{aligned}
\tag{2}
$$

**Proof.** The singlet row is the normalized invariant row of the
one-vertex spin average. Its value $\omega=\langle s|+(a-b)\langle0|$
follows by averaging the row
$$
 \omega V(u)=
 \left(
 \frac{\sqrt2g(u)(1-2b\Delta u)}{d(u)}\sigma^+,\quad
 1+\frac{2g(u)^2 n-2bu^2}{d(u)},\quad
 \sqrt2g(u)\left(1-\frac{2b\Delta u}{d(u)}\right)\sigma^-,\quad 1
 \right)
$$
against $\varrho=\operatorname{diag}(b,a)$ and using
$g(u)^2-u^2=-d(u)$. Uniqueness follows from the triplet contraction
near zero. Freeze the bra variable in the common fixed matrix.
Only this singlet row contributes. Its partner on the bra line is
$\langle s|V(0)=(\sqrt2\sigma^+,1-2n,-\sqrt2\sigma^-,1)$.
Trace the transposed bra entries times the ket entries of $\omega V(u)$
at $u=-p/d_0$, $g(u)=-G/d_0$, $d(u)=-d_1/d_0$.
Using $\langle n\rangle=b$, $n^2=n$ gives (2). In particular
$X_{--}/(2G)$ agrees with (1) at $k=1$.

**⟨1⟩2.** On $d_0=0$ choose $G=p$ and on $d_1=0$ choose $G=-p$.
The corresponding values of $d_j X_1/(2G)$ at $d_j=0$ are
$$
 ab\,C_0,\qquad C_1,\qquad
 C_0=\operatorname{diag}(1,\Delta^{-1},1,0),\qquad
 C_1=\operatorname{diag}(a^2,ab/\Delta,b^2,0).
 \tag{3}
$$

**Proof.** $G^2-p^2=d_0d_1$ by expansion. Hence the indicated lifts
are possible at generic points, and the final rational scalar is
independent of the lift by P7-FR ⟨1⟩3. Substitute into (2) using
$d_1-d_0=2\Delta p$. Opposite shifts of the selected rapidities preserve
the pole and sign on further columns. In detail the product of shifted
spectral variables stays one on $d_0=0$ by the reciprocal relation,
and $d(w)d(z)=wz$ stays true on $d_1=0$. Both follow by substituting
the opposite shifts
$u\mapsto((1+\Delta v)u-v)/(1+v(u-\Delta))$ with $v$ and $-v$,
where $v=\tanh\xi/\sinh\eta$ as in P7-FR. On either pole the quotient
of shifted $G$ by shifted $p$ has square one and remains its initial
sign by meromorphic continuation in the shift.

**⟨1⟩3.** A selected pair with the matrix in (3) decouples from
the other lines in each spectator column, at the inner end of the
physical product for $C_0$ and across the reservoir trace for $C_1$.

> **⟨2⟩1.** For $d_0=0$ one has
> $V(w)^T(C_0\otimes I)V(z)=C_0\otimes I$.
>
> **Proof.** Only triplet rows enter, and the incoming singlet
> column there is zero. Remove the scalar $u/d(u)$ from the triplet
> block of $V(u)$ to obtain
> $$
> A(u)=\begin{pmatrix}
> \operatorname{diag}(d(u),1)&\sqrt2g(u)\sigma^-&0\\
> \sqrt2\Delta g(u)\sigma^+&uI&\sqrt2\Delta g(u)\sigma^-\\
> 0&\sqrt2g(u)\sigma^+&\operatorname{diag}(1,d(u))
> \end{pmatrix}.
> $$
> The $++$ diagonal block of the product with $A$ is
> $\operatorname{diag}(d(w)d(z),1+2\Delta G)$, the $--$ block its
> reversal and the $00$ block $(wz/\Delta+2G)I$. Off-diagonal
> outer corners vanish by $(\sigma^\pm)^2=0$. Adjacent off-diagonal
> blocks vanish by $g(z)+z g(w)=g(w)+w g(z)=0$, which follows from
> $wz=1,G=p$. Restore $wz/(d(w)d(z))$ and use
> $d(w)d(z)=1+2\Delta p$ on this pole.
>
> **⟨2⟩2.** For $d_1=0$, writing $c_l=(C_1)_{ll}$,
> $$
> \sum_l c_l V(z)_{lj}\varrho\, V(w)_{li}^{T_x}
>       =(C_1)_{ij}\varrho .
> \tag{4}
> $$
>
> **Proof.** Now $wz=d(w)d(z)$ so the scalar of the two triplet
> blocks cancels. Using $A$ above, the $++$ and $--$ blocks on the
> left are
> $a^2\operatorname{diag}(b(d(w)d(z)+2\Delta G),a)$ and
> $b^2\operatorname{diag}(b,a(d(w)d(z)+2\Delta G))$.
> The middle diagonal block is
> $(ab/\Delta)(wz+2\Delta G)\varrho$.
> The parentheses equal one since $G=-p$ and $wz=1+2\Delta p$.
> Off-diagonal corners vanish. The adjacent entries vanish by
> $d(w)g(z)+z g(w)=w g(z)+d(z)g(w)=0$, since
> $p=z g(w)^2/d(w)$ on this pole. Singlet rows or columns of the
> result vanish by the same triplet restriction as before.
>
> **⟨2⟩QED.** The inner pair has adjacent vertices, so ⟨2⟩1
> removes them before the spin trace. For the outer pair cyclically
> move the ket entry against $\varrho$ and the transposed bra entry
> in the spin trace. Equation (4) leaves precisely the original
> reservoir trace on any spectator product, times $C_1$ on the
> selected indices. This uses matrix entries on those two lines
> so no cyclic permutation of noncommuting spectator entries is
> needed.

**⟨1⟩4.** For $d_0(w_k,z_k)=0$ multiplying $\mathcal W_k$ by
$d_0(w_k,z_k)$ and restricting gives $ab\,\mathcal W_{k-1}$
on the remaining lists. For $d_1(w_1,z_1)=0$ the analogous operation
gives $b^2\mathcal W_{k-1}$.

**Proof.** Place the selected two freezing maps first by P7-FR ⟨1⟩2.
At a generic point of the relevant divisor all other maps are regular,
so insert (3) into the spectator input. Apply ⟨1⟩2–3 at each step.
The remaining spectator maps are exactly the lower-order freezing
construction. Taking the final minus-minus entry of (3) yields the
two stated coefficients with the normalization in P7-FR (2).
Exchange from P7-FR ⟨1⟩4 carries these relations to any selected pair.

**⟨1⟩5.** The expression (1) has the prescribed symmetries, decay,
and all these residues.

**Proof.** Multiply by $D(w)D(z)$. The numerator is alternating
in each list. Expanding the determinant cancels every matched $p$,
and leaves only mixed poles. At infinity in one variable the
corresponding row or column of the determinant before cancellation
is $O(u^{-2})$, and the product quotient contributes $O(u)$ for
generic other variables. The Vandermonde reduction of P7-FR preserves
this decay. To check a selected residue expand by its cofactor.
At $w_kz_k=1$ the unmatched factors cancel by
$p(w_i,z_k)=-z_k f(w_i,w_k)$ and
$p(w_k,z_i)=-z_k^{-1}f(z_i,z_k)$ for $i<k$.
At $d_1(w_1,z_1)=0$ put $B=2\Delta(2\Delta z_1-1)-z_1$.
Then $w_1=(2\Delta z_1-1)/B$,
$p(w_1,z_j)=B^{-1}f(z_1,z_j)$ and
$p(w_i,z_1)=B f(w_1,w_i)$ for $i,j>1$.
Again the spectator factors cancel. Only the stated one-pair
coefficient and the lower-order formula remain.

**⟨1⟩QED.** Induct from (2). By ⟨1⟩4–5 and P7-FR the difference
after the symmetric reduction of P7-FR (1) has no poles and decays
at infinity as a rational function of a single variable with the
others generic. It vanishes identically. Near zero a common small
polydisc for nearby $\Delta,\nu$ exists at each fixed $k$ by the
finite transfer contraction. The right side after expanding its
determinant has denominators nonzero there. Continuity extends
the identity to all stated parameters, including the pure wall.
There is no uniform-in-order continuation step in this argument.
