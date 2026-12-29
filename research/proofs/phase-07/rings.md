# P7-RINGS · Can two real boundary traces identify hidden Painlevé poles?

**Standing.** Proposed. This is a local inverse from one real quadrature
on an annulus. It does not require the global pole list. The comparison
with oscillator data uses [P5-CUBIC](../phase-05/cubic.md) and its
marked convention.

**Inputs.** Let $Y''(v)=6Y(v)^2-v$, with global meromorphic continuation
as in [P5-SHIM](../../glossary.md#p5-shim). Fix complex $v_0$,
known $C\ne0$, $0<r<R$, and a closed pole-free annulus
$r\le |v-v_0|\le R$. In its interior hole let $\mathcal P$ be the
finite set of poles, $m=|\mathcal P|$. Observe the two real functions
$$
 M_\rho(\theta)=\Im\big(Y(v_0+\rho e^{i\theta})/C\big),
 \qquad \rho=r,R,\quad 0\le\theta<2\pi .
 \tag{1}
$$
Positive orientation is part of the marking. For quantitative claims
suppose $|p-v_0|\le r_0<r$ for these poles and their separations are
at least $\delta>0$. Assume the regular remainder
$G(v)=Y(v)-\sum_{p\in\mathcal P}(v-p)^{-2}$ is bounded by $B$ on
the closed disc of radius $R$. Constants below may depend on the
radii, $m,\delta,B,C$ and no unseen exterior pole locations.

**Output.** The Fourier modes $2,\ldots,m+2$ on the two circles
recover the number and positions. The full data also give the
coefficient $h_p$ of $(v-p)^4$ at every interior pole and the cubic
oscillator in the convention of [P5-MAS](../../glossary.md#p5-mas),
$$
 \psi''(\lambda)=(4\lambda^3-2p\lambda-28h_p)\psi(\lambda).
 \tag{2}
$$
Its normalized Stokes data in the lifted P5-CUBIC frame are common to
all these poles. The data determine $Y$ even if the hole contains no
pole. Under the quantitative hypotheses, mode errors $\le e$ give
position errors $O(e)$ after matching for sufficiently small $e$.
With modes through $N\ge m+2$ and $N\ge4$, the accessory errors are
$O(e+N^4\alpha^N)$ for any fixed $r_0/R<\alpha<1$. Uniformly sampled
versions with an explicit alias bound are given in ⟨1⟩5.

## Proof

**⟨1⟩1.** Both nonconstant Laurent tails are recovered separately.

**Proof.** Write $Y(v_0+z)/C=\sum_{n\in\mathbb Z} c_n z^n$ on the
annulus. Use Fourier coefficients with $e^{-in\theta}$ and measure
$d\theta/(2\pi)$. For $n>0$ put $B_\rho(n)=2i\widehat M_\rho(n)$.
Then
$$
 B_\rho(n)=c_n\rho^n-\overline{c_{-n}}\rho^{-n},\qquad
 c_n R^n=\frac{B_R(n)-t_n B_r(n)}{1-t_n^2},\qquad
 \overline{c_{-n}}r^{-n}=
 \frac{t_n B_R(n)-B_r(n)}{1-t_n^2},\quad t_n=(r/R)^n .
 \tag{3}
$$
These follow by conjugating the Laurent series on each circle and
solving two linear equations. The scaled errors are at most
$2e/(1-r/R)$ when $e$ bounds the original Fourier errors.

**⟨1⟩2.** The negative modes give the pole positions.

**Proof.** Dominant balance and the Laurent recurrence at a pole give
$$
 Y(p+z)=z^{-2}+\tfrac p{10}z^2+\tfrac16 z^3+h_p z^4+O(z^5)
$$
by substituting $y(w)=Y(-w)$ in P5-CUBIC ⟨1⟩3,6. In particular
there is no residue. Expanding each principal part at $|z|\ge r$ gives
$$
 C c_{-j-2}=(j+1)\sum_{p\in\mathcal P}(p-v_0)^j,\qquad j\ge0 .
 \tag{4}
$$
The zeroth power sum is $m$, so for small errors round its real
estimate to the nearest integer. The next $m$ power sums determine
the monic polynomial of the offsets by Newton's identities.
The coefficients are polynomials in the finitely many power sums
and thus have errors $O(e)$ on the bounded data set. For disjoint
circles of radius $D e<\delta/2$ about the exact roots the true
polynomial has modulus at least $D e(\delta/2)^{m-1}$.
Take $D$ larger than the constant in the uniform polynomial error
on that bounded region divided by $(\delta/2)^{m-1}$. Rouché gives
one root per circle. A singleton uses the empty product one and
the empty set needs no roots.

**⟨1⟩3.** The positive modes recover the oscillator constants.

**Proof.** On $|z|<R$ the Taylor coefficients of $G(v_0+z)$ are
$C c_n$ for $n\ge0$, since the principal parts have only negative
Laurent terms on the rings. Therefore
$$
 h_p=C\sum_{n\ge4}\binom n4 c_n (p-v_0)^{n-4}
     +5\sum_{q\in\mathcal P\setminus\{p\}}(p-q)^{-6}.
 \tag{5}
$$
The bound on $G$ gives $|C c_n|\le B/R^n$. For small enough errors
all estimated offsets have modulus at most $\alpha R$. Thus the
tail is $O(N^4\alpha^N)$ and the coefficient error in the truncated
sum is $O(e)$ by (3) and convergence of
$\sum n^4\alpha^{n-4}$. Perturbing the evaluation point costs $O(e)$
by the corresponding differentiated series. Separation gives the
same order for the finite second sum. Equation (2) now follows from
P5-CUBIC (5) with deformation coordinate $w=-v$, pole $-p$ and
unchanged fourth Laurent coefficient. Use that result's full frame
(1)–(3), in particular the phase $4u^5/5-pu$ at $\lambda=u^2$.
The pole correspondence there identifies the transitions with those
of the solution. A rotated or relabelled frame would require an
additional dictionary.

**⟨1⟩4.** Exact data identify the missing constant and the whole
solution.

**Proof.** The difference of any two solutions giving (1) is constant
on the annulus by (3), and hence globally constant as a meromorphic
identity. A nonzero difference would make their sum zero by the
differential equation. Both would be constant, which is impossible.
Constructively a single pole and $h_p$ give the convergent expansion
of P5-CUBIC ⟨1⟩6. If there is no pole, the positive modes alone
determine $Y'$ and $Y'''$ in the disc. Use
$Y=(Y'''+1)/(12Y')$ at a point where $Y'\ne0$ and continue.
With a pole-free disc centered at such a point a single circle already
suffices for these derivatives, since its negative Laurent tail vanishes.

**⟨1⟩5.** Finitely many equally spaced samples suffice under a
strip bound.

**Proof.** Assume additionally that both functions in (1), extended
as periodic analytic functions of angle, have modulus at most $M$
on $|\Im\theta|\le\eta$ for some $\eta>0$. Such a bound exists for
fixed pole-free circles by taking a sufficiently small strip, using
the holomorphic reflection of the conjugate term. Shifting each
Fourier contour gives a bound $M e^{-\eta|n|}$. With $J>2N$
equally spaced samples per circle, the discrete modes sum the true
coefficients at indices $n+jJ$, $j\in\mathbb Z$, by absolute
convergence. For sample errors at most $e_0$, the bound used in (3)
may be taken as
$$
 e=e_0+\frac{2M e^{-\eta(J-N)}}{1-e^{-\eta J}}.
$$
Only the limiting angular functions require this strip bound.
Additional uniform errors in sampled values add to $e_0$.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the reconstruction and error bounds.
Steps ⟨1⟩4–5 establish uniqueness and the sampling claim. These
are local stability estimates. They give no uniform precision for
unrestricted continuation from the disc to a remote pole.
