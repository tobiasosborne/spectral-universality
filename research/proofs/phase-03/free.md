# P3-FREE · Are the higher-genus transfers free after forgetting projections?

**Inputs.** Let $U$ run over **all** complex functions of connected
oriented compact conformal surfaces, continuous on smooth metrics and
constant on each oriented conformal class. Use the connected operators
$\mathcal T_m$ of [P3-TRANSFER](transfer.md) before dividing by base
values. Use [P3-FLAG](flags.md), [P3-NET](net.md),
[P4-UNIF](../../glossary.md#p4-unif) for compact uniformization and
[P3-RR](../../glossary.md#p3-rr) for Riemann–Roch.
Fix any base genus $g\ge2$.

**Output.** The operators $\mathcal T_m$, $m\ge2$, generate a free
associative algebra on this domain. More precisely, for **every** finite
degree bound $D$, on an open dense set of base metrics of genus $g$,
all word evaluations
$$
U\longmapsto (\mathcal T_{m_1}\cdots\mathcal T_{m_k}U)(X),
\qquad \prod_j m_j\le D,\qquad m_j\ge2,
\tag{1}
$$
including the empty word, are linearly independent. The set contains
replica bases. The tests in (1) use only **unmarked** source values.
The quantifier over continuous scalars does not assert freeness on the
subclass realized by physical theories.

## A separation argument

**⟨1⟩1.** On a fixed compact hyperbolic surface $(Y,h)$, for an
orientation-preserving smooth diffeomorphism $F$ uniformly close to
identity let $V(x)=\exp_x^{-1}F(x)$. Then
$$
\int_Y (\|dF\|_{\rm HS}^2-2)\,dA_h
\ \ge\ \tfrac12\int_Y(|V|^2+|\nabla V|^2)\,dA_h                     \tag{2}
$$
when $\|V\|_\infty$ is sufficiently small.

**Proof.** Identify the endpoint by parallel translation back along the
short geodesic. For $r=|V|$, let $P,Q$ be parallel and perpendicular
orthogonal projections relative to $V$. Variation of the starting point
gives
$$
dF=P(I+\nabla V)+Q\big(\cosh r\, I+(\sinh r/r)\nabla V\big).
$$
Indeed differentiating the geodesic equation along this variation gives
the Jacobi equation with initial data $(I,\nabla V)$ and curvature
operator $-r^2 Q$, whose parallel component is affine and perpendicular
component solves $J''=r^2J$. The formula extends at zero. Squaring,
the constant term is $2+\sinh^2 r$, the quadratic term is at least
$|\nabla V|^2$, and the linear term is $2\operatorname{div} V$ plus
a quantity bounded by $C r^2|\nabla V|$ for $r\le1$. Bound the latter
by $\tfrac12|\nabla V|^2+\tfrac12 C^2 r^4$. Integrate the divergence
to zero and take $\|V\|_\infty$ small. This proves (2). In particular
isometries uniformly close to identity are identity.

**⟨1⟩2.** Suppose $A,B$ are smooth trace-free divergence-free symmetric
two-tensors on $Y$. If there are orientation-preserving conformal
isomorphisms
$$
F_t:(Y,h+tA)\longrightarrow(Y,h+tB),\qquad F_t\to{\rm id}
\ \text{uniformly}
$$
along a sequence of nonzero real $t\to0$, then $A=B$.

> **⟨2⟩1.** The displacement fields in ⟨1⟩1 have $W^{1,2}$ norm
> $O(|t|)$.
>
> **Proof.** The singular values $a\ge b>0$ of $dF_t$ in $h$ have ratio
> at most $1+C|t|$ since both varied metrics differ relatively by
> $O(|t|)$ from $h$. Then $(a-b)^2\le C' t^2 ab$. The integral of $ab$
> is the area by change of variables, so the left of (2) is
> $\int(a-b)^2=O(t^2)$. Apply (2).
>
> **⟨2⟩2.** In $L^1(h)$,
> $$
> F_t^*h=h+\mathcal L_V h+O(t^2),\qquad F_t^* B=B+O(|t|).
> $$
>
> **Proof.** In the parallel identification of ⟨1⟩1 the derivative
> is $I+\nabla V+O(|V|^2)(1+|\nabla V|)$. Its remainder has
> $L^1$ norm $O(t^2)$ and its deviation from $I$ has $L^2$ norm
> $O(|t|)$ by ⟨2⟩1 and bounded $\|V\|_\infty$. Expand the metric
> pullback. The linear part is the symmetrized derivative giving
> $\mathcal L_V h$. For $B$ its parallel-translated coefficient changes
> by $O(|V|)$, and the unchanged bounded coefficient at the endpoint
> can be used to bound all terms containing derivative deviations.
>
> **⟨2⟩3.** The two tensors agree.
>
> **Proof.** Write $F_t^*(h+tB)=\lambda_t(h+tA)$. Taking the $h$-trace
> gives $\|\lambda_t-1\|_1=O(|t|)$. Pair the equality in $L^2(h)$
> against the fixed smooth $A-B$. The pure trace term vanishes, and
> so does the integral against $\mathcal L_V h$ by integration by parts
> and zero divergence. Thus $t\|A-B\|_2^2=O(t^2)$, proving the claim.
>
> **⟨2⟩QED.** The energy estimate and first variation ⟨2⟩1–3 give
> separation without differentiating a choice of isomorphisms.

**⟨1⟩3.** For two finite connected topological covers $p:Y\to X$ and
$q:Z\to X$, the locus of base metrics where the two lifted sources
are conformally isomorphic is closed. At a fixed base there are only
finitely many such isomorphisms.

**Proof.** Use the unique hyperbolic representatives, which commute with
unramified pullback. If $h_j\to h$ smoothly, first multiply all metrics
by the same smooth factor making $h$ hyperbolic. The new $h_j$ have
curvatures $K_j$ tending uniformly to $-1$. Their hyperbolic corrections
$e^{2u_j}h_j$ obey
$\Delta_{h_j}u_j=K_j+e^{2u_j}$ with the divergence-of-gradient sign,
by the curvature formula in a conformal chart. At the maximum and
minimum this gives
$\min(-K_j)\le e^{2u_j}\le\max(-K_j)$. Thus the uniformized metrics
converge as quadratic forms uniformly. Isometries between the lifted
metrics and their inverses are equi-Lipschitz in the limits. A subsequence
converges uniformly to an orientation-preserving distance isometry, by
compactness and the short-geodesic homotopy to close maps. Such an
isometry is smooth, for instance by taking pairs of squared distances
to nearby points with independent gradients as local coordinates
(the gradients are independent on both sides by the preserved small
triangle angles in curvature $-1$). The limiting map is conformal.
For a fixed base compactness of the isometries and isolation by (2)
give finiteness.

**⟨1⟩4.** If the two projection flag vectors differ, this closed locus
has empty interior.

> **⟨2⟩1.** At a hyperbolic base in the locus, for each lifted
> isomorphism $F_0:Y\to Z$ there is some holomorphic quadratic
> differential $Q$ on $X$ for which $p^*Q\ne F_0^*q^*Q$.
>
> **Proof.** Otherwise the two maps $p,qF_0$ agree after the
> bicanonical map. Indeed their projective vectors of evaluations of a
> basis of quadratic differentials agree since the maps are unramified.
> For $g\ge3$, Riemann–Roch gives independent evaluations at every
> pair of distinct points, since the degree of $2K_X$ after removing
> two points is $4g-6>2g-2$. For $g=2$, the canonical pencil has
> degree two and no base point. Indeed $h^0(p_0)=1$ at any point
> $p_0$ since a degree-one map to the sphere is impossible, so
> $h^0(K_X-p_0)=1$ by Riemann–Roch. The three quadratic products of
> a basis are independent by the nonconstant ratio and span by
> Riemann–Roch. Thus the bicanonical image identifies precisely the
> fibres of the degree-two map, whose sheet exchange extends across
> branch points by the square charts. The two lifted projections must
> therefore agree or differ by this base involution, first off its
> branch locus and then everywhere by analytic continuation.
> In every case that would identify their intermediate partitions,
> contrary to the different flag counts.
>
> **⟨2⟩2.** One can exclude all these isomorphisms by an arbitrarily
> small change of base metric.
>
> **Proof.** Choose $Q$ outside the finite union of proper linear
> subspaces from ⟨2⟩1 and vary the hyperbolic metric by $t\operatorname{Re}Q$.
> These are positive for sufficiently small $|t|$. Real parts of
> holomorphic quadratic differentials are trace-free and divergence-free.
> In $h=e^{2u}|dz|^2$ the matrix for $(a+ib)dz^2$ has rows
> $(a,-b),(-b,-a)$. The connection terms cancel on taking divergence,
> leaving the Cauchy–Riemann equations times $e^{-2u}$. Pullback by
> local isometries preserves both properties. If isomorphisms persisted
> along any nonzero sequence, by ⟨1⟩3 they would tend along a subsequence
> to one of the $F_0$. Compose with $F_0^{-1}$ and apply ⟨1⟩2 on $Y$ to
> $A=p^*\operatorname{Re}Q$, $B=F_0^*q^*\operatorname{Re}Q$. Equality
> of real parts implies equality of the holomorphic quadratic differentials,
> a contradiction. Restore the original common conformal scale if the
> starting metric was not hyperbolic.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–2 show that a coincidence of different flag
> vectors can always be broken.

**⟨1⟩5.** The high-rank minor of P3-FLAG survives on unmarked curves.

**Proof.** There are finitely many projections up to the degree bound
on a fixed topological base. Exclude the finitely many loci of ⟨1⟩4.
In the resulting open dense set, grouping the columns of (4) of
P3-TRANSFER by isomorphic source only combines identical flag vectors,
with strictly positive summed deck weights. Distinct total degrees
give distinct genera $1+D'(g-1)$ for degree $D'$, including the identity.
Thus P3-FLAG gives full row rank for the grouped matrix.

To realize arbitrary scalar values on this finite list, use, within
each genus, the infimum over oriented diffeomorphisms of the log of the
larger of the two Lipschitz constants of the map and its inverse for the
hyperbolic metrics. This is a metric on isomorphism classes by composition
and the distance-isometry argument of ⟨1⟩3. Its distance functions are
continuous on smooth metrics by the uniform convergence there. Disjoint
small distance balls with continuous radial cutoffs thus interpolate
the desired values. Extend by zero at unused genera. The operators
preserve continuity by local pullback on each of finitely many covering
types, and conformal invariance by naturality. Finally the open set
contains replica bases by smooth approximation in P3-NET (3).

**⟨1⟩QED.** Steps ⟨1⟩1–4 separate different flag vectors under a small
deformation. Step ⟨1⟩5 proves the independence for every finite bound.
Every putative nonzero noncommutative polynomial identity involves a
finite bound, proving freeness.

## Scope

The witnesses can use different base metrics for different bounds.
The proof gives neither a degree for a separating Belyi base nor a
uniform separation in metric distance. Continuous test functions need
not obey reflection positivity or sewing. A universal restriction from
physics would require input beyond an identification of the surfaces.
