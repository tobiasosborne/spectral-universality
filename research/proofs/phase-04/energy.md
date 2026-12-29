# P4-WINDOW · A uniform polynomial bound for the full input window

**Inputs.** Take [P4-SEW](sewing.md) on the full oriented smooth
metric source with [P4-CLOSED](closed.md), the cap, Weyl and cylinder
conventions of [P4-CIRCLE](circle.md), geometric insertions
[P4-FIELD](fields.md), [P4-OPE](products.md), and $D\ge|S|$ from
[P4-MOBIUS](mobius.md). Use the two geometric models of
[P4-NECK](necks.md). The Hilbert–Schmidt structure and continuity on
smooth doubles of the relevant pieces, including genus two, are
essential. For consistency with [P4-SMEAR](smearing.md) put
$V(v)=Y(B_{\exp}v,1)$ as a matrix on core states, with
$B_{\exp}=B(\xi\mapsto e^\xi-1)$. Write $P_M=\mathbf1_{[0,M]}(D)$.
No a priori input-energy bound, estimate on the boundary of moduli,
finite generation or rationality hypothesis.

**Output.** There is $C$ depending on the sewing theory such that,
for every homogeneous state $v$ of dimension $\delta$ and $0<t\le1/2$,
$$
 \|e^{-tD}V(v)e^{-tD}\|\le C(2/t)^\delta\|v\|,\qquad
 \|P_M V(v)P_M\|\le e C [4(1+M)]^\delta\|v\| \quad(M\ge0).        \tag{57a}
$$
The norm here is the **operator** norm. The constant in front is
independent of input and output states, energy window, field grade and
its multiplicity. There is also a bounded map from the full state
space of a disc of radius $t/2$ to the bounded operators on a cylinder
of half-height $t$, uniformly as $t\downarrow0$. This strengthens the
fixed-input estimate of P4-SMEAR. The proof uses repeated squaring
and two distinct kinds of metric doubles.

### Normalized maps

In a flat cylinder with complex coordinate $z=\tau+i\theta$ of
imaginary period $2\pi i$, let $C[-t,t]$ have the two standard
external ends. For $r=t(1-\epsilon)$, $0<\epsilon\le1/2$, define
$$
 \begin{aligned}
 \mathcal B(t,\epsilon)v
    &=e^{-2tc/12} A_{C[-t,t]}((\xi\mapsto r\xi,v)),\\
 F(t,\epsilon)&=\sup_{\|v\|=1}\|\mathcal B(t,\epsilon)v\|.
 \end{aligned}                                                    \tag{58a}
$$
For $R=2-3\epsilon/4$ let $k_R$ be the standard cap metric rescaled
to the disc of radius $R$, and let $\lambda$ be the norm of the
standard cap. Put
$$
  P(\epsilon)(u\otimes v)=
    \lambda^{-1} A_{\{|z|\le R\},k_R}
       ((\xi\mapsto1+(1-\epsilon)\xi,u),
        (\xi\mapsto-1+(1-\epsilon)\xi,v)).                       \tag{59}
$$
The disc has one standard output. The embeddings in (58a) and (59)
extend with clearance past the closed unit disc at every fixed set
of parameters. Thus in (9) use input radii **one** and extend the
resulting Hilbert tensors from core states by continuity. In
particular $F(t,\epsilon)$ is finite at fixed positive parameters
and at least one by the cap vacuum and deletion.

**⟨1⟩1.** On finite grade pairs the first map in (58a) is
$e^{-tD}V(r^D v)e^{-tD}$ for any core state $v$.

**Proof.** Glue standard caps to the two external ends. The sphere
metric so obtained has scalar $\lambda^2e^{2tc/12}$ by P4-CIRCLE
⟨1⟩6. Under the plane coordinate $x=e^z$ the two cap chart radii
at zero and infinity are $e^{-t}$. A matrix element against states
$a,b$ of dimensions $\delta_a,\delta_b$ is converted by (9) into
the normalized sphere three-point amplitude by multiplying the
original cylinder matrix element by
$e^{t(\delta_a+\delta_b)-2tc/12}$. Use $Ja$ in the inverse chart
for the output. The interior chart is $x=e^{r\xi}$, hence the
sphere entry by (14) is $\langle a,V(r^D v)b\rangle$. This proves
the stated equality including the vacuum subtraction.

**⟨1⟩2.** There is a common $A<\infty$ such that
$$
 \log^+\|P(\epsilon)\|_{\rm HS}\le A/\sqrt\epsilon,\qquad
 \log F(t,\epsilon)\le A/\sqrt\epsilon
                            \quad (1/4\le t\le1/2).             \tag{60}
$$
Here $\log^+ x=\log\max(1,x)$.

> **⟨2⟩1.** For either punctured exterior of P4-NECK with its chosen
> product-collar metric $h$, the logarithm of the Hilbert–Schmidt
> norm of its tensor is bounded above by $C_1/\sqrt\epsilon$,
> with the zero case requiring no bound.
>
> **Proof.** Its squared norm is the closed value on the reflection
> double. Replace the metric there by $g$ of P4-NECK. By (56) the
> logarithmic Weyl cost is at most $C_c/\sqrt\epsilon$. Remove the
> indicated cylinders of lengths $l_j\ge1$. The remaining Hilbert
> tensor norms are uniformly bounded because their squares are
> continuous scalars on compact families of smooth mixed doubles.
> Contract their disjoint union against the disjoint set of long
> cylinders using Cauchy–Schwarz as in P4-PROJECT (3). Each long
> cylinder has Hilbert–Schmidt norm bounded by
> $e^{c l_j/12}(\operatorname{Tr}e^{-2D})^{1/2}$ since $D\ge0$.
> There are only boundedly many with $l_j\le C/\sqrt\epsilon$.
> This proves the claimed upper bound. One never estimates the
> scalar of a nodal surface.
>
> **⟨2⟩2.** The extra local factors in (58a)–(59) cost at most
> $C_2/\sqrt\epsilon$ in logarithmic magnitude.
>
> **Proof.** By (9), apart from bounded powers of $\lambda$ and the
> bounded cylinder factor, the only cost is $-L_{h_{\rm amb}}(\sigma)$
> for the exterior filled by the standard caps on the removed
> discs. The ambient metrics $h_{\rm amb}$ are the flat cylinder
> and $k_R$ in compact parameter ranges. Their logarithmic densities
> and derivatives are bounded in flat coordinates. The filled
> density equals the $u$ in (56) on the exterior. On each removed
> disc it is a scaled fixed smooth cap, with scaling factor bounded
> above and away from zero in these two models. Hence $\sigma$ is
> bounded, with Dirichlet integral at most $C/\sqrt\epsilon$ by
> (56). The ambient scalar-curvature integral against $\sigma$ is
> bounded. The exponent estimate follows, without any bound on
> curvature derivatives near the narrowing gaps.
>
> **⟨2⟩QED.** The two estimates give (60) by grouping the finite
> number of factors, using that evaluation against a unit vector
> and passage to operator norm both cost at most the tensor norm.

**⟨1⟩3.** For $0<t\le1/4$ and $0<\epsilon\le1/2$ there is an exact
doubling inequality
$$
   F(t,\epsilon)^2
            \le \|P(\epsilon)\|_{\rm HS} F(2t,3\epsilon/8).       \tag{61}
$$

**Proof.** Glue $\mathcal B(t,\epsilon)v$ to its adjoint. The result
on $C[-2t,2t]$ has the two insertions centred at $-t$ and $t$ with
chart radii $r$, states $v$ and $v^\star$ respectively. Reflection
of the logarithmic coordinate is $z\mapsto-\bar z$, so the rotation
by $\pi$ gives the indicated star of P4-SMEAR. Its norm is unchanged.
The two scalar exponentials combine to the normalization for $2t$.
Both discs fit strictly inside the disc of radius $tR$ centred
at zero. Indeed $t+r=t(2-\epsilon)<tR<2t$, and this chart does
not wrap the spatial circle. Apply the cluster identity of P4-OPE
⟨1⟩2, using that physical radius as the new insertion scale.
After $z\mapsto z/t$ the vector $b_{tR}$ of P4-OPE ⟨1⟩1 is precisely
$P(\epsilon)(v^\star\otimes v)$, since $k_{tR}$ is pulled back from
$k_R$ and the input embeddings rescale as well. A state inserted
at chart scale $tR$ uses radius one in that scaled chart, exactly
the bounded outer map on $b_{tR}$ in the cluster identity. As
$tR=2t(1-3\epsilon/8)$ this proves
$$
  (\mathcal B(t,\epsilon)v)^* \mathcal B(t,\epsilon)v
   = \mathcal B(2t,3\epsilon/8)\,
                     P(\epsilon)(v^\star\otimes v).
$$
It suffices first to use finite-energy inputs and the norm expansion
on the common seam. All three maps at fixed parameters are bounded
on their indicated tensor factors, so the identity extends to a
general Hilbert vector by approximation. Take operator norms,
use $\|A^*A\|=\|A\|^2$ and then the supremum over unit states.

**⟨1⟩4.** $F(t,1/2)$ stays bounded as $t\downarrow0$.

**Proof.** Stop at the smallest $k\ge0$ with $2^k t\ge1/4$,
so $2^k t\le1/2$. Let $\epsilon_j=(3/8)^j\epsilon$. Taking
logarithms in (61), iterating and using (60) gives
$$
 \log F(t,\epsilon)
 \le A\left(\sum_{j=0}^{k-1}2^{-j-1}\epsilon_j^{-1/2}
                          +2^{-k}\epsilon_k^{-1/2}\right)
 \le C_3/\sqrt\epsilon .
$$
The geometric ratio is $\sqrt{2/3}<1$. This bound is independent
of $k$. The repeated squaring uses finite systems of smooth surfaces
at every fixed $t>0$, followed by an estimate uniform in $t$.
It requires no lattice estimate simultaneous in the number of copies.

**⟨1⟩5.** Equation (57a) follows.

**Proof.** For $\epsilon=1/2$ and homogeneous $v$, ⟨1⟩1 supplies
the factor $(t/2)^\delta$. Use ⟨1⟩4 to remove it. On $D\le M$
undo both heat factors with norm cost at most $e^{2tM}$, then set
$t=1/(2(1+M))$. The argument uses finite projections before undoing
the heat.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give both window and full-disc bounds.
For the plane field $Y(v,1)$ one may change the state by
$B_{\exp}^{-1}$, which preserves the finite subspace through its input
dimension by P4-JET. This gives the same energy exponent with a
state-dependent constant. The estimate does not give a dimension-free
bound as the radius of the inserted disc is held fixed and the two
exterior ends are brought into contact with it.
