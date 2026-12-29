# P8-NORM · Can one supply the exterior norm by a fixed replica experiment?

[Register](../../dag.md#p8-norm) · [Interpolation](interpolation.md)

**Inputs.** Use the target geometry and calibrated Hilbert sewing
of [P8-NET](interpolation.md). Assume also the positive square and
modular heat inputs of [P8-CIRCLE](circle.md), with
$Z(i)\le U$, $0\le c\le c_+$. Supply certified smooth frame conversions,
covering presentations and the auxiliary geometric certificate
in steps 1–3 below, including torus uniformizations of finitely
many annulus doubles. The certificate always exists by the argument
below. No upper bound on the complexity of producing meromorphic
presentations, seams or uniformizations from a black-box real
surface is assumed. The only higher-genus amplitude required for
the norm estimate will be a calibrated **replica** value with any
finite absolute error. It needs no initial continuity bound.

**Output.** After shrinking the interpolation discs and choosing
the fixed exterior metric in P8-NET, a single additional closed
word of degree $d n_0$ (or its connected components) with relative
lengths $1,2,4$ suffices for (1) there. Here $d=\deg\pi$ and
$n_0$ is the degree of an auxiliary double on a planar region
chosen once for $X,\pi$. It does not depend on the interpolation
order or requested accuracy. Other factors in (3) below come from
the frame, spheres and heat inequalities. In genus zero one may
already use the spherical frame directly.

**⟨1⟩1.** There is a compact sphere region $B_0$ with one analytic
boundary per **distinct** branch value of $\pi$, and a strictly
smaller target region $B'$ of the same topological type whose
reflected double admits a replica map.

**Proof.** In the case of at least one branch value, choose $r>0$
so the closed flat base discs of radii $3r$ about distinct branch
values are disjoint, avoid the cone points and have full preimages
consisting of disjoint power discs of degrees one or two.
This holds by local power charts, properness and shrinking. Use
radius $r$ at the degree-two components for P8-NET. Denote by
$B_0$ the complement of the **open** base discs of radius $r$.
Use the complement $B$ of the open discs of radius $2r$ as an
auxiliary bordered sphere. Give it standard parametrized collars
in its conformal structure by using logarithmic radial coordinates
and choosing a compatible smooth metric.

Apply [P3-COLLAR](../phase-03/collar.md) to this *single planar
piece*. The approximants have analytic collars unchanged on
fixed smaller neighbourhoods and their reflected doubles have
replica maps of degrees $n_j$ with the required lengths.
Fill the holes of these approximants by the same radius-$2r$
discs as before on the underlying sphere. Their conformal
structures converge smoothly to the original and coincide with
it near all boundaries and inside the caps. By compact
uniformization [P4-UNIF](../../glossary.md#p4-unif) each filled
sphere is conformally a sphere. Step 2 gives an explicit
criterion placing its normalized boundary images between the
circles of radii $r$ and $3r$. Take the image of the approximating
piece at one such stage for $B'$, and call its double degree $n_0$.

**⟨1⟩2.** In a global original spherical coordinate $z$ with
infinity strictly inside one of the removed discs, normalize the
uniformization of the approximating filled sphere to
$f(z)=z+O(1/z)$ at infinity. Write $\mu=f_{\bar z}/f_z$,
$k=\|\mu\|_\infty<1$. If $K$ is a fixed compact planar region
containing the support of $\mu$ and separated by Euclidean distance
$h_0>0$ from the seam circles, then on those circles
$$
 |f(z)-z|\le \frac{\operatorname{area}(K)}{\pi h_0}
                       \frac{k}{1-k}.                         \tag{1}
$$
In the construction $k\to0$, and $K,h_0$ may be fixed after the
collars are chosen.

**Proof.** The Beltrami coefficient is determined by the conformal
structure, which converges smoothly and is unchanged near the
seams and infinity. For $u=f-z$, Stokes applied to the Jacobian
of $u$ on expanding discs gives
$\|\partial_z u\|_2^2=\|\partial_{\bar z}u\|_2^2$. The boundary
integral tends to zero by the normalization, since $u$ is holomorphic
near infinity. Thus
$$
 \|\partial_{\bar z}u\|_2
    \le k\big(\operatorname{area}(K)^{1/2}
                      +\|\partial_z u\|_2\big).
$$
Apply the planar Cauchy integral formula with area term to $u$,
whose exterior boundary term vanishes. At the seams the kernel
is bounded by $1/(\pi h_0)$. Cauchy–Schwarz proves (1).
Choose its right side strictly less than the Euclidean clearance
of the original seam circles from the complements of their
corresponding open annuli. The straight displacement homotopy
then stays in each annulus, retaining winding. Thus the image
holes contain the corresponding radius-$r$ discs and are contained
in the radius-$3r$ discs, using the side containing infinity for
its hole. If there are several holes their disjoint annuli and
the boundary orientations specify the sides. The same side choice
for a single hole follows by the normalization at infinity.

**⟨1⟩3.** Put $F'=\pi^{-1}(B')$. Its double is an unramified
degree-$d$ cover of the double of $B'$. The complement of its
interior in the exterior $F$ of P8-NET is a disjoint list of
annuli and discs attached to the boundaries of $F'$.

**Proof.** All branch values lie strictly inside the removed
holes, so the restriction is an unramified covering up to analytic
boundary. It and its reflection continue across the seams by
reflection of a local conformal half-disc map, with nonzero
derivative. Counting a generic fibre proves the degree assertion.
Compose with the map of the double of $B'$ in step 1. This gives
the stated degree and unchanged local indices. Sheet continuation
of the supplied cover followed by the auxiliary map gives the
word, using the marked orientation in
[P3-TRIPLE](../phase-03/triples.md). The holes sit in the power
discs of step 1. A degree-one preimage of a hole contributes a
disc because P8-NET did not remove the regular point. A degree-two
preimage is itself a disc containing the removed critical disc,
hence contributes an annulus. This also treats several ramification
points having the same image.

**⟨1⟩4.** For each attached component $D_i$ choose seam metrics
compatible with both pieces, standard logarithmic in analytic
collar coordinates. On the inner critical circles use the original
$\zeta$ parameters of P8-NET. Denote by $P_i$ an upper bound
on the positive Weyl multiplier from the canonical metric on the
double of $D_i$ to its chosen double metric. Put
$$
 A_i=\begin{cases}
 P_i & D_i\text{ a disc},\\
 P_i\, U\exp\big((\pi c_+/6)(\max(y_i,y_i^{-1})-1)\big)
                                      & D_i\text{ an annulus},
 \end{cases}                                                 \tag{2}
$$
where $y_i>0$ is the imaginary part of any marked flat modulus of
its double. Then $\|T_{D_i}\|_{\rm HS}^2\le A_i$.

**Proof.** The collar metrics can be chosen on disjoint annuli
and extended by interpolation of smooth conformal exponents. The
reflected norm square is the double value by
[P4-SEW](../phase-04/sewing.md) step 2. A disc double has genus
zero. An annulus double has genus one, and its marked flat
amplitude has modulus at most $Z(iy_i)$ by the spin trace.
Use the modular turn and monotonicity of the **unshifted** heat
above time one to get (2) as in P8-CIRCLE step 1. Interval
bounds away from $y_i=0$ suffice.

**⟨1⟩5.** Let $V$ be the calibrated closed scalar of the double of
$F'$ at the chosen smooth metric, with estimate $\widehat V$ of
error at most $u_0$. An admissible norm budget is
$$
 B_X=e^{-L_h(\sigma)}\lambda^s
       \sqrt{|\widehat V|+u_0}\prod_i\sqrt{A_i}.                \tag{3}
$$
Use outward upper bounds in this formula.

**Proof.** The auxiliary double map is a replica word by step 3.
If it is disconnected use multiplicativity with a propagated
product error. The norm of $T_{F'}$ is $\sqrt V$. Orient the
attached annuli as maps from the remaining inner inputs to
the boundaries of $F'$, and the discs as states.
Then $T_F$ is $T_{F'}$ applied after their tensor product.
Bound its norm by the Hilbert–Schmidt norms of the factors,
using the Hilbert operator norm bounded by the Hilbert–Schmidt
norm. Restore the factor in (1) of P8-NET. The exponent there
is computed for the **resulting** glued exterior metric.
No measurement of the potentially non-replica double of $F$
is required.

**⟨1⟩QED.** Steps 1–3 establish the fixed witness geometry and
steps 4–5 give its use. A certificate can present $B'$ directly
with its collar embeddings, a double word, the degree-$d$ sheet
transport and the frame data. The approximation in steps 1–2
is an existence argument with a stopping test on the geometry.
The estimate assumes a genuine Hilbert sewing law. It does not
replace the realization or smooth-metric hypotheses by one finite
positive matrix test.
