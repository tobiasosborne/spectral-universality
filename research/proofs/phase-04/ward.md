# P4-WARD · Do the reconstructed modes act on the products?

**Inputs.** Use [P4-FIELD](fields.md), [P4-OPE](products.md),
[P4-MOBIUS](mobius.md), [P4-JET](jets.md) and [P4-VIR](virasoro.md).
All external test states are in the finite-energy core. Matrix entries
of a map into a product of grades are tested against that core. Products
with a mode on the left use its adjoint on the test vector.
Use Wirtinger derivatives and
$\binom{\alpha}{j}=\alpha(\alpha-1)\cdots(\alpha-j+1)/j!$.

**Output.** For $z\ne0$, $n\in\mathbb Z$ and every core state $v$,
$$
 \begin{aligned}
 \partial_zY(v,z)&=Y(L_{-1}v,z),&
 \partial_{\bar z}Y(v,z)&=Y(\bar L_{-1}v,z),\\
 [L_n,Y(v,z)]&=\sum_{j\ge0}\binom{n+1}{j}z^{n+1-j}
                                      Y(L_{j-1}v,z).             \tag{29}
 \end{aligned}
$$
The barred commutator uses the barred modes and $\bar z$. For negative
$n$ the right side is still finite by the energy bound on $v$.
More generally every amplitude in fixed local translation charts is
jointly real analytic in the separated insertion positions on a fixed
surface. These statements require no a priori smoothness in that
configuration space.

**⟨1⟩1.** Translating one field by $a$ in its local chart is equivalent
inside a separated correlator to inserting
$T(a)v=\exp(aL_{-1}+\bar a\bar L_{-1})v$ there, interpreted as a
convergent expansion.

**Proof.** This is the single displaced insertion in P4-OPE (11)
and P4-MOBIUS (17). For homogeneous $v$, each projected coefficient
is a single monomial in $a,\bar a$. The expansion at any allowed
strictly positive radius therefore majorizes it on smaller discs in
the two variables treated independently. For finitely many distinct
positions choose disjoint slightly larger chart discs and use the
simultaneous version of P4-OPE ⟨1⟩5. This proves normal convergence of
the local power series on smaller polydiscs also for the remaining
tensor in Hilbert–Schmidt norm. The linear terms give the two derivative
formulas, using the sphere matrix element (14). The argument is local
in a fixed ambient chart, with the displaced embedding given by
precomposing it with $\xi\mapsto a+\xi$.

**⟨1⟩2.** For a centred embedding $f$ of a neighbourhood of a disc
containing $0,z$ in its interior, with $f(0)=0$ and no pole there, put
$f_z(\xi)=f(z+\xi)-f(z)$. Then
$$
 B(f)Y(v,z)u=Y(B(f_z)v,f(z))\, B(f)u .                          \tag{30}
$$

**Proof.** Evaluate the normalized sphere with the two insertions in
the $f$ chart at $z,0$, and the reflected test state in the standard
inverse chart at infinity. Cut once around their common disc. This
gives the left side by (11) and (14). Alternatively cut separately
about their two images and use the centred coordinate rule of
P4-VIR ⟨1⟩1, substep ⟨2⟩3. This gives the right side. The first
expansion is absolutely convergent at the stated separation and the
two centred changes on the right produce finite-energy states by
P4-JET.

**⟨1⟩3.** Formula (29) holds for $n\ge0$.

**Proof.** For $n>0$ use $f=F_{n,b}$ in (30), with $b$ sufficiently
small for the specified disc. Each intermediate summand on the left
against a homogeneous test vector has a single monomial in $b,\bar b$
by (21) and the grade shifts. The absolute bound at a larger positive
radius justifies coefficient extraction as in ⟨1⟩1. On the right
the position derivative contributes $z^{n+1}Y(L_{-1}v,z)$ by
⟨1⟩1. The infinitesimal centred change has vector field
$(z+\xi)^{n+1}-z^{n+1}$. P4-JET ⟨1⟩4 therefore gives the terms
$j\ge1$. The last factor contributes $Y(v,z)L_n u$. Subtract it.
For $n=0$ use $f(\xi)=(1+b)\xi$ with the differential of (16).
Conjugate-parameter coefficients yield the barred versions.

**⟨1⟩4.** Formula (29) holds for $n=-1$.

**Proof.** For $|a|$ sufficiently small, translation of the pair at
$z-a,0$ gives
$$
 T(a)Y(v,z-a)u=Y(v,z)T(a)u .
$$
For the left side expand about the translated centre $a$ and use the
chart coefficient $T(a)$ at infinity. Its entry sum is finite by
triangularity. For the right side use ⟨1⟩1 at $0$. Both compute the
same normalized sphere coefficient. Taking the two first derivatives
at zero proves the claims.

**⟨1⟩5.** Let $\top$ mean transpose for the bilinear pairing
$(u,w)=\langle Ju,w\rangle$. Put $j_z(\xi)=1/(z+\xi)-1/z$. Then
$$
 L_n^\top=L_{-n},\qquad
 Y(v,z)^\top=Y(B(j_z)v,1/z).                                    \tag{31}
$$

**Proof.** $J B(f)J=B(\bar f)$ by conjugation of the sphere in
P4-VIR ⟨1⟩1, substep ⟨2⟩1. Taking real and imaginary differentials
and using antilinearity shows $J L_nJ=L_n$ for each nonnegative
mode, and likewise for translations and adjoint modes. This proves
the first equality. For the second, apply the holomorphic inversion
$x\mapsto1/x$ to the normalized three-point sphere. It exchanges
zero and infinity with their standard charts, and the translated
chart at $z$ changes by $j_z$. Use the centred rule in (30) on
that one chart. The transpose here is bilinear and does not conjugate
$z$.

**⟨1⟩6.** The remaining negative brackets follow by inversion.

**Proof.** For a holomorphic germ $p(x)=\sum_{j\ge0}p_j x^j$ set
$L[p]=\sum_{j\ge0}p_j L_{j-1}$, a finite action on any core vector.
For $g=j_z$,
$$
 B(g)^{-1} L[p] B(g)= L\left[\frac{p\circ g}{g'}\right].          \tag{32}
$$
Indeed $j_z$ is the product of a dilation by $-z^{-2}$ and
$F_{1,-1/z}$. For dilations (32) follows from the weights. For
$F_{1,t}$ apply $e^{-t\,\mathrm{ad}L_1}$ to $L_{j-1}$.
By (27) the successive coefficients are those of
$x^j(1-tx)^{2-j}$, exactly $F_{1,t}^j/F_{1,t}'$. The central term
is zero for index one, and all but finitely many terms vanish on
each core vector. The barred part of $B$ commutes with the unbarred
modes. This proves (32).

For $m>0$ transpose $[L_{-m},Y(v,z)]$. By (31) the result is
$-[L_m,Y(B(j_z)v,1/z)]$. Apply ⟨1⟩3 with
$p(x)=(1/z+x)^{m+1}$ and transpose back. The new inserted state is
$-B(j_z)^{-1}L[p]B(j_z)v$ since $j_{1/z}=j_z^{-1}$. Equation (32)
identifies its vector field as
$-p(j_z(x))/j_z'(x)=(z+x)^{1-m}$.
Its Taylor series gives precisely (29) at $n=-m$. The computation
in the barred coordinate gives the other brackets.

**⟨1⟩QED.** The assertion follows from ⟨1⟩1–6. For a simultaneous
primary of weights $(h,\bar h)$ the unbarred bracket reduces to
$(z^{n+1}\partial_z+(n+1)h z^n)Y(v,z)$ and the barred expression
is analogous. The analytic conclusion is local in positions and
retains the stated chart convention. It assumes no holomorphic
factorization of the full correlator.
