# P5-LOC · Can one recognize a Painlevé divisor by equations at its sites alone?

[Register](../../dag.md) · Proposed

**Inputs.** Let $\mathcal P$ be an infinite locally finite subset of
$\mathbb C$ with the exterior disc separation of [P5-POLAR](polar.md),
of exponent $1/4,1/2,1$ for I, II, IV respectively. There is **no**
given meromorphic function. Use the equations and reconstructions in
[P5-PII](painleve-i-ii.md) and [P5-PIV](painleve-iv.md) with a chosen
regular centre for Taylor subtraction. Each sum uses all other sites.
For a candidate function at $p$ use the local variable $t=z-p$.
All statements are exact, without an assumed effective bound on the
number of sites tested.

**Output.** The following discrete conditions are necessary and
sufficient, with the indicated finite number of Laurent orders per
site. They require no differential equation test off the proposed set.
Use the finite-pole cases of P5-PII and P5-PIV separately.

1. For I, form $y$ by P5-PII ⟨1⟩2. At every site require
   $y=t^{-2}-(p/10)t^2+O(t^3)$.
2. For II, form $U$ by P5-PII ⟨1⟩2. Require
   $U=t^{-2}-p/3+B_p t+O(t^2)$ and a common
   $A=(2B_p+1)^2$ over all sites. Define
   $$
   G=2U U''-(U')^2-8U^3-4zU^2 .
   $$
   Require all coefficients from degree $-6$ through degree zero
   of $G^2-16 A U^3$ to vanish at each site. This uses $U$ only
   through degree seven. The returned parameter has $\alpha^2=A$.
3. For IV, perform the eight-branch interpolation and sign checks
   of P5-PIV ⟨1⟩2–3 through the reconstruction of $w$.
   In at least one branch require common constants $\alpha,\beta$
   for which the local coefficients through degree zero of left
   minus right of P5-PIV (1) vanish at each site. Only $w$ through
   degree three is used. The constants can be determined at one
   site by matching the coefficients of $t^{-2}$ and $t^0$, in
   that order.

**⟨1⟩1.** Each candidate series and each fixed number of derivatives
have at most polynomial growth off the exterior discs.

**Proof.** The area count in P5-POLAR ⟨1⟩1 follows from the set
hypothesis alone. For $|z|=R$ large and $|p|\le 3R$, all noncompact
denominators $|z-p|$ are bounded below by a constant times
$R^{-\lambda}$ off the discs. The finitely many compact sites pose no
problem there. The Taylor-subtraction denominators involving the
regular centre have a fixed positive lower bound. Thus the sum over
these sites costs at most a polynomial for each derivative. For
$|p|>3R$ the expansion parameter satisfies
$|(z-z_0)/(p-z_0)|\le\theta$ for a fixed $\theta<1$.
Its $j$th derivative is bounded by
$C_j(1+R)^k|p|^{-\ell-k}$ for fixed $j$, using the first retained
Taylor degree $k$ of P5-POLAR. Sum by $\ell+k>\rho$. All
coefficients required in the output are therefore computed by
locally convergent sums, with explicit polynomial subtractions.

**⟨1⟩2.** A polynomial expression in these functions, their
derivatives and $z$ vanishes identically if it has no negative or
constant Laurent coefficients at any of the sites.

**Proof.** It is entire and polynomially bounded off the discs by
⟨1⟩1. The maximum principle extends a polynomial bound over them.
Hence it is a polynomial by Cauchy's estimates, and has infinitely
many zeros. The same proof allows any finite number of such tests.

**⟨1⟩3.** Test 1 is exact.

**Proof.** Necessity follows from P5-PII (2). The proposed jet makes
the order $-4$ terms of $y''-6y^2-z$ cancel, gives no other negative
terms, and its constant coefficient is $-10(-p/10)-p=0$. Use ⟨1⟩2.

**⟨1⟩4.** Test 2 is exact, with no global square-root assumption.

> **⟨2⟩1.** For $U=q^2$ the identity
> $G=4q^3(q''-2q^3-zq)$ gives necessity.
>
> **Proof.** Differentiate the square. For a solution use P5-PII
> ⟨1⟩1 to obtain $2B_p+1=-\epsilon_p\alpha$.
>
> **⟨2⟩2.** With the proposed $U$, $G$ has pole order at most three,
> and $G^2=16 A U^3$ identically.
>
> **Proof.** The degree $-6$ terms of $G$ cancel and there is no
> simple term in $U$. The degree $-4$ coefficient of $G$ is
> $-12(-p/3)-4p=0$. The coefficient at degree $-3$ is $-8B_p-4$.
> To compute $G^2$ through degree zero it suffices to compute $G$
> through degree three, using $U$ through degree seven. Step ⟨1⟩2
> applies to the residual.
>
> **⟨2⟩3.** If $A\ne0$, choose either $\alpha^2=A$ and put
> $q=G/(4\alpha U)$. If $A=0$, a global meromorphic square root
> exists.
>
> **Proof.** In the first case ⟨2⟩2 gives $q^2=U$ as a meromorphic
> identity. In the second case $G=0$. At a zero of $U$ of order
> $m>0$ with leading coefficient $a$, the coefficient at degree
> $2m-2$ is $m(m-2)a^2$, so $m=2$. All zeros and poles have even
> orders, which suffices by the log-integral argument of P5-PII.
>
> **⟨2⟩QED.** For the square roots in ⟨2⟩3 substitute into the
> identity in ⟨2⟩1. Division away from zeros and poles and
> meromorphic continuation give II. The double principal parts
> of $U$ force precisely the prescribed pole sites for $q$.

**⟨1⟩5.** Test 3 is exact.

**Proof.** Necessity is P5-PIV ⟨1⟩1–3. For a surviving branch the
constructed $w$ has exactly the prescribed simple poles. The residual
in P5-PIV (1) has order at most four, with constant term using at
most the cubic coefficient of $w$. The parameter terms in left
minus right are $4\alpha w^2-2\beta$, giving the stated triangular
parameter recovery. Apply ⟨1⟩2 to the residual.

**⟨1⟩QED.** Steps ⟨1⟩1–2 and the three equation tests ⟨1⟩3–5 give
the range theorem. The tests are finite in differential order per
site. They are infinite systems of sum identities, and do not infer
a full divisor from any fixed finite pole window.
