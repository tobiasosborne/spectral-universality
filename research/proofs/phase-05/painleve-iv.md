# P5-PIV · Which Painlevé IV solutions have the same unlabelled poles?

[Register](../../dag.md) · [Polar interpolation](polar.md) · Proposed

**Inputs.** In a fixed complex coordinate consider a nonzero meromorphic
solution $w$ on the plane of
$$
 2w w''=(w')^2+3w^4+8zw^3+4(z^2-\alpha)w^2+2\beta .
 \tag{1}
$$
Neither $\alpha,\beta\in\mathbb C$ nor the residues are given.
Supply the complete set of pole sites $\mathcal P$. Use the estimates
of [P5-STEIN](../../glossary.md#p5-stein) §2.1, the Laurent convention
in (2) there and [P5-POLAR](polar.md). Use [P5-DIV](divisor.md) for
the example. At any common regular basepoint set $\mathcal T=1$ and
$$
 U=w^2+2zw,\qquad
 H=\frac{(w')^2-U^2+4\alpha w^2+2\beta}{4w},\qquad
 \mathcal T'/\mathcal T=H .
 \tag{2}
$$

**Output.** For infinitely many poles the inverse is unique including
parameters, except for precisely the following two-element fibres
$$
 w'=s(w^2+2zw)+c,\qquad
 \widetilde w=-w-2z,\qquad
 (s,c)\mapsto(-s,-c-2),\qquad s=\pm1 ,
 \tag{3}
$$
with $\alpha=-s(1+c/2)$ and $\beta=-c^2/2$. Exactly these fibres
have only one residue sign per solution. Their normalized scalars
agree identically. Specifying $\alpha$ resolves the ambiguity. There
is an inverse using eight possible sign assignments at three poles
followed by convergent sums and equality tests. Finite pole sets
have a separate finite enumeration, even when empty.

**⟨1⟩1.** At $t=z-p$ the expansions are
$$
 \begin{aligned}
 w&=\epsilon_p t^{-1}-p+
   \tfrac{\epsilon_p}{3}(p^2+2\alpha-4\epsilon_p)t+O(t^2),\\
 U&=t^{-2}+\tfrac13(-p^2+4\alpha-2\epsilon_p)+O(t),
 \qquad \epsilon_p=\pm1 .
 \end{aligned}
 \tag{4}
$$
Also $H'=-U$, and $\mathcal T$ is entire with simple zeros
exactly at the poles.

**Proof.** In (1), a pole of order exceeding one leaves the quartic
term unbalanced. Matching the orders $-4,-3,-2$ gives the first line
of (4), also P5-STEIN (2). Square $w+z$ and subtract $z^2$ for the
second line. Differentiate (2) where $w\ne0$ and use (1). The
meromorphic identity $H'=-U$ implies regularity at zeros of $w$ and
residue one at each pole. Exponentiating $\int H\,dz$ gives a
single-valued extension with the stated divisor.

**⟨1⟩2.** Suppose $\mathcal P$ is infinite. Reconstruct the function
$U-4\alpha/3$ up to at most eight candidates and recover a residue
sign at every pole for each candidate.

**Proof.** Use P5-POLAR (1) with
$(\lambda,\gamma,\rho,\ell,k)=(1,2,4,2,3)$, $c_p=1$ and
$U-4\alpha/3$ in place of its $U$. The bound on $w$ is $O(|z|)$
off the discs. The polynomial has degree at most two. At three
chosen poles independently assign signs. The regular constants
$(-p^2-2\epsilon_p)/3$ determine the polynomial by interpolation
after subtracting the regular constants of the known series.
At every remaining site the regular constant must give one of the
two signs by (4). Reject a candidate otherwise.

**⟨1⟩3.** A surviving full sign list recovers at most one solution
and parameter pair.

**Proof.** Apply P5-POLAR (1) to $w$ with
$(\lambda,\gamma,\rho,\ell,k)=(1,1,4,1,4)$ and $c_p=\epsilon_p$.
The regular constants $-p$ at any four distinct sites fix the
polynomial of degree at most three. Equation (1) is linear in
$\alpha,\beta$ with coefficients $-4w^2,2$ on the right. Two
regular values with different squares give a unique pair. Test (1)
identically. The computed poles and residues are built into the
series, so this procedure is sufficient as well as necessary within
the stated class.

**⟨1⟩4.** If two distinct solutions have the same infinite pole set,
each has constant residue sign, and those signs are opposite.

**Proof.** Their functions $U-4\alpha/3$ from ⟨1⟩2 differ by a
polynomial of degree at most two. At every pole its value belongs
to $\{0,4/3,-4/3\}$. A polynomial taking values in a finite set on
infinitely many distinct points is constant. The zero case would
give identical sign lists, excluded by ⟨1⟩3. The other cases force
a single opposite sign pair at all poles.

**⟨1⟩5.** Constant sign is equivalent, for an infinite pole set,
to the Riccati case (3).

> **⟨2⟩1.** Suppose $\epsilon_p=\epsilon$ throughout. Then
> $w'+\epsilon U$ is constant.
>
> **Proof.** Formula (4) removes its poles and gives the same value
> $2\epsilon\alpha-2$ at each. Off the discs it is $O(|z|^2)$
> by P5-STEIN Proposition 2.2, (5), and the bound on $w$.
> The maximum principle extends this bound into each large disc.
> An entire function with this growth is a polynomial and infinitely
> many equal values make it constant. Put $s=-\epsilon$.
>
> **⟨2⟩2.** A solution of $w'=sU+c$ with poles has residue $-s$
> at every pole and satisfies (1) precisely for the displayed
> parameters.
>
> **Proof.** Balance the double pole. Substitute $w'=sU+c$ and
> $w''=2s((w+z)w'+w)$ into (1). Left minus right becomes
> $(4s+2sc+4\alpha)w^2-c^2-2\beta$, which vanishes identically
> just for the indicated values because $w$ has a pole.
>
> **⟨2⟩QED.** The two implications ⟨2⟩1–2 give (3). Differentiating
> $-w-2z$ gives the other Riccati constants there, since $U$ is
> unchanged by this substitution.

**⟨1⟩6.** The pair is exhaustive, has identical scalar, and occurs
for actual transcendental solutions.

**Proof.** The opposite sign solution of ⟨1⟩5 already exists by
(3), and ⟨1⟩3–4 exclude others. Its parameter $\widetilde\alpha$
equals $\alpha+s$, different from $\alpha$. Substitution gives
$H=-s w+s c z$, invariant under the full transformation (3).
Thus the calibrated scalars coincide. For example take
$u(z)=\int_0^z e^{t^2}\,dt$ and $w=-u'/u$. Then $s=1,c=0$.
All zeros of $u$ are simple. If there were finitely many, its
order bound $\log^+|u|=O(1+|z|^2)$ and P5-DIV (2) would give
$u=P e^Q$ for polynomials $P,Q$. Then
$P'+PQ'=e^{z^2-Q}$ would be a nonvanishing polynomial, hence
constant. This forces $Q=z^2+\text{constant}$, impossible by
degrees since $P\ne0$. So the pair has infinitely many common poles.

**⟨1⟩7.** For a finite set of $n$ poles, enumerate at most
$3\cdot2^n$ rational candidates
$$
 w(z)=d z+\sum_{p\in\mathcal P}\frac{\epsilon_p}{z-p},
 \qquad d\in\{0,-2,-2/3\}.
 \tag{5}
$$

**Proof.** The off-disc bound would make a transcendental solution
with finitely many poles rational, by subtracting its principal parts.
For a rational solution any polynomial part has degree at most one
by quartic dominance in (1). If it has slope $d\ne0$, the leading
coefficient is constrained by $d^2(3d^2+8d+4)=0$. Both nonzero
roots are simple, so the coefficient of $z^3$ forces the constant
term to vanish. For slope zero a nonzero constant would leave
$4z^2 w^2$ unbalanced. Omit the identically zero candidate and solve
and test for the parameters as in ⟨1⟩3. This includes the empty
pole set. Allowing the polynomial identity (1) at $w\equiv0$ would
add that solution with arbitrary $\alpha$ and $\beta=0$. Formula
(2) would then need another convention.

**⟨1⟩QED.** Steps ⟨1⟩1–3 reconstruct the candidates, ⟨1⟩4–6 give
the exact infinite-set ambiguity including normalized scalars, and
⟨1⟩7 handles finite sets. A general scalar connection ratio with the
same asymptotic models cannot distinguish the pair in (3). No
identification of their spectral-plane connection data is asserted.
