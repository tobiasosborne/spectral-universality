# P7-CONF · When is a physical scale change controlled confluence?

**Standing.** Proposed. This is a sufficient criterion for a marked
physical protocol, with a converse on **all subpaths** in a bounded
variation class. The criterion permits oscillatory cancellations,
irregular sectors, moving endpoints and scalar normalizations.
A convergence claim about a differential equation on compact sets alone
would be insufficient.

## Inputs and meaning of the correspondence

**Inputs.** Let $\epsilon\downarrow0$. At fixed probe use rank $r<\infty$
independent of $\epsilon$. Supply a meromorphic auxiliary equation
$dY=A_\epsilon Y$ on a marked spectral curve and a candidate limiting
equation $dY=A_0Y$. Here the $A$'s are matrix one-forms. A finite list
of oriented paths is given in rescaled charts, with any singularities
avoided. Paths may depend on $\epsilon$, end at increasing radii and
include loops surrounding a whole cluster. Supply a chart pullback
$\varphi_\epsilon$ and invertible left gauge $G_\epsilon$ along each
path. Use the transformed form
$$
 B_\epsilon=G_\epsilon^{-1}\varphi_\epsilon^*A_\epsilon G_\epsilon
                -G_\epsilon^{-1}dG_\epsilon .
$$
Each limiting path carries a nonsingular reference solution $Y_0$ of
the limiting equation on that path, continued on the indicated lift.
At a sector use the canonical solution with the chosen ordered formal
type, normalizing power, superposed exponential and branch. Require
its existence independently, for instance by
[P5-SECTOR](../phase-05/sectors.md) under its hypotheses. A path
entering a comparison point must use the same local gauge as the
other entering paths there, or include their known transition.

On a path parameter interval $[a,b]$ write
$$
 D_\epsilon=Y_0^{-1}(B_\epsilon-A_0)Y_0,\quad
 L_\epsilon=\int_a^b\|D_\epsilon\|,\qquad
 \eta_\epsilon=\sup_{u\in[a,b]}
       \left\|\int_a^u D_\epsilon\right\| .
 \tag{1}
$$
Integrals of one-forms include the path derivative and orientation.
Assume $L_\epsilon\le L<\infty$ in one submultiplicative operator norm.
For an endpoint frame $Y_\epsilon$ in this gauge give the independently
computed initial comparison $M_\epsilon=Y_0(a)^{-1}Y_\epsilon(a)$.
This may follow from local regular-singular powers, a reservoir
normalization, WKB bounds or a fixed imposed value. It is not the
unknown connection matrix between two endpoints. Endpoint basis
changes act on the right, with an ordered matrix comparison
$Y_j=Y_i S_{ij}$ at a common regular point. Scalar lines allow
the same construction with a logarithmic derivative, a starting
value, and specified frame switches as in
[P5-DIV](../phase-05/divisor.md) ⟨1⟩5.

For the physical assertion, a realization must derive from its dynamics
an exact or controlled expression of each requested probe by the marked
transport matrices, scalar lines, and the operations of
[P7-CALC](calculus.md). Include the Jacobians, choice of counterterms
and their scalar normalization. Require local uniformity of (1)
and the endpoint budgets in any external parameters on which a
continuation claim is made. The limiting graph and the permitted
zoom may be chosen by matching coefficients of the local equation.
They are fixed independently of the connection entries to be predicted.

**Output.** The following statements hold.

1. With $M_\epsilon\to I$, $\eta_\epsilon\to0$ is necessary and
   sufficient for uniform convergence of the relative solution to
   identity everywhere on the given path. Equivalently the transports
   expressed between the $Y_0$ frames converge to identity uniformly
   on all its subpaths. Explicit bounds are in ⟨1⟩1.
2. Subject to this test on a marked graph the normalized connections
   converge to those of the limiting graph, including ordered Stokes
   transitions when the limiting ends are sectorial. A cluster loop
   carries the product of the original based monodromies. No
   convergence of separate unnormalized monodromies is required.
   There is a concrete all-sector approximation by coalescing poles
   in ⟨1⟩4.
3. In the stated physical class the operation of taking the
   renormalized limit is evaluation on these confluent data. For
   a family that tests every framed subpath entry independently,
   equality with this operation in the uniform subpath topology
   also forces the test in 1. This gives an equivalence with specified
   resolution, not an inverse theorem for a single scalar probe.
   First corrections on any identified small scale and rules for
   iterated zooms are given below.

## Proof

**⟨1⟩1.** Put $Z=Y_0^{-1}Y_\epsilon$, $\delta=\|M_\epsilon-I\|$.
With norms uniform on the path,
$$
 \|Z-I\|_\infty\le e^L\delta+(1+L)e^L\eta_\epsilon,\qquad
 \eta_\epsilon\le(2+L)\|Z-I\|_\infty .
 \tag{2}
$$

**Proof.** $dZ=D_\epsilon Z$. For the solution $V$ starting at
identity, ordered integration gives $\|V\|_\infty\le e^L$ and
$Z=V M_\epsilon$. With $P(u)=\int_a^u D_\epsilon$, integrate
$dP\,V$ by parts to get $V-I=PV-\int_a^u P\,dV$, proving the
first inequality. Conversely $P=Z-M_\epsilon-\int_a^u D_\epsilon
(Z-I)$ proves the second. Relative transport on $[u,v]$ is
$Z(v)Z(u)^{-1}$ and inverses are uniformly bounded near identity.
The reverse implication follows by taking $u=a$. With
$\eta_\epsilon\to0$ and $M_\epsilon$ tending instead to a specified
invertible constant, the relative frames tend to that constant.

**⟨1⟩2.** Connection entries, continuation and marked compositions
have the asserted limits.

**Proof.** At a common endpoint, $S_{ij,\epsilon}=
Z_i^{-1} S_{ij,0} Z_j$. For bounded limiting transitions the error
is bounded by
$\|S_{ij,0}\|(\|Z_i-I\|+\|Z_j-I\|)/(1-\|Z_i-I\|)$ when the
denominator is positive. Known nonidentity limiting constants act
by the corresponding left and right changes of basis. The same
formula shows covariance under a simultaneous change of local
trivializations. In particular a common left gauge cancels completely.
A loop encircling separated singularities inside a disc is homotopic
to the ordered concatenation of the based small loops with their
specified connectors, by cutting along those connectors. Hence its
transport is their ordered product. In a limiting irregular chart
one must multiply all crossed sector changes and the formal return
of the marked branch, in the chosen convention. For example in
P5-SECTOR the right transitions around the full turn multiply to
the inverse loop matrix in its stated convention. A limit of one
cluster product does not give a factorization into individual
Stokes matrices. Such a factorization here uses separately matched
sector frames.

**⟨1⟩3.** A first variation survives at an arbitrarily small
prescribed resolution if it is controlled in the transport norms.

**Proof.** Suppose $r_\epsilon\ne0$, $r_\epsilon\to0$,
$L_\epsilon=O(|r_\epsilon|)$,
$M_\epsilon=I+r_\epsilon m+o(|r_\epsilon|)$ and
$\int_a^b D_\epsilon=r_\epsilon p+o(|r_\epsilon|)$.
Then
$$
 Z(b)=I+r_\epsilon(m+p)+o(|r_\epsilon|).
$$
Indeed higher ordered integrals have sum at most
$e^{L_\epsilon}-1-L_\epsilon$. For two endpoints the coefficient
of the transition is $S_{ij,0}(m_j+p_j)-(m_i+p_i)S_{ij,0}$.
More generally, subtract a computed background by using its exact
fundamental matrix as reference in (1). After factoring that background
the same estimate applies to a smaller residual, including
$e^{-A/\epsilon}$ for $A>0$. Products of known lower-order
corrections must be kept under multiplication. If one knows only
a formal expansion to every power, the exponential assertion need
not hold. For example on $[0,1]$ the scalar form
$c e^{-A/\epsilon}du$ has zero power expansion for all $c$ and
the normalized transport distinguishes $c$ at that scale.

**⟨1⟩4.** For every rational system of P5-SECTOR of degree $d$
in its stated spectral frame, its marked infinity transitions can
be obtained by a family with only regular singularities in the
cluster replacing infinity. The approximation rate in that frame
can be taken $O(R^{-m/(m+d+1)})$.

> **⟨2⟩1.** Write $A_0=A(\lambda)d\lambda$. For integer $m\ge d$
> put $A_R=A_0/(1+(\lambda/R)^m)$, with positive $R\to\infty$.
>
> **Proof.** Since $A=O(\lambda^{d-1})$, infinity for $A_R$ is at
> worst a simple pole of the one-form. The $m$ new finite poles
> are at most simple and leave every compact set. In coordinate
> $1/\lambda$ they coalesce with infinity at zero. Any original
> finite poles are kept outside the confluence region. Original
> irregularities there need not become regular.
>
> **⟨2⟩2.** Each sector frame can be matched on a ray with
> $Q(\lambda)$ purely imaginary.
>
> **Proof.** In each marked sector of P5-SECTOR use the inverse
> branch of $\xi=Q(\lambda)$ on the ray $\xi=\pm i y$ there,
> $y\ge y_0$. Stop it at $y=B^d$ with $B=R^{m/(m+d+1)}$.
> Then $|\lambda|\asymp y^{1/d}$,
> $|d\lambda/dy|\le C y^{1/d-1}$. Specify the finite-system value
> **at that regular port** to be $e^{QJ}$, with the same diagonal
> order. The limiting canonical frame is
> $(I+O(B^{-1}))e^{QJ}$ by P5-SECTOR (2), and the exponential is
> unitary on this ray. Hence $\delta=O(B^{-1})$. Both $Y_0$
> and its inverse are uniformly bounded along the ray.
> The integral in (1) is at most
> $C R^{-m}\int_{y_0}^{B^d} y^{m/d}dy=O(R^{-m}B^{d+m})$.
> Fixed continuation paths from the ports at $y_0$ to a common
> regular point cost a further $O(R^{-m})$. This uses the same
> fixed branches and bounded coefficients on those paths.
>
> **⟨2⟩QED.** The two errors balance at $O(B^{-1})$ in (2).
> Compare the separately propagated port frames by ⟨1⟩2.
> All ordered Stokes transitions are recovered without prescribing
> any such transition as initial data. This construction uses
> finite-system open transports, not just its unmarked local
> monodromy conjugacy classes. A physical implementation requires
> access to the ports or a proved local end matching.

**⟨1⟩5.** These operations commute with the stated physical recipes
and compose under compatible zooms.

**Proof.** For a second change $(\psi,H)$ after $(\varphi,G)$ the
composite pullback and gauge are
$(\varphi\circ\psi,(G\circ\psi)H)$ by the product rule.
Endpoint basis changes and scalar units multiply in their recorded
order. Equations (2) and ⟨1⟩2 then give convergence of each normalized
generator. The recipe estimates of P7-CALC ⟨1⟩3 apply with these
errors and the independent microscopic remainders. The same proof
at finer scale uses ⟨1⟩3 and the full multiplication budget.
For successive limits retain their order or provide a diagonal
certificate. Scalar log derivatives are rank one on regular
paths. Compare end constants by P5-DIV (3) after transporting
the frame units. Extension across a zero needs locally uniform
control of the cleared scalar, for example on a small enclosing
circle with a common holomorphic interior, by Cauchy's formula.
Then the total zero order inside a zero-free boundary is stable by
Rouché. Without that control there is no assertion at a zero.
If the physical tests include every relative transport entry on
every subpath uniformly, finite rank converts their convergence to
the matrix norm convergence of ⟨1⟩1, which forces the test (1).

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the transport criterion and
correction law. Step ⟨1⟩4 supplies a genuine pole-coalescence family
and ⟨1⟩5 the conditional correspondence with physical limits.

## Sharp boundary of the criterion

The regular scalar form $c\,du/(R+u)$ tends to zero on every fixed
compact set as $R\to\infty$. Its transport from $0$ to $R$ is $2^c$.
Conversely a relative form on $[0,1]$ proportional to
$(1-2u)du$ has identity end transport and nonzero intermediate
transport. Thus neither compact coefficient convergence nor the
value of one unmarked connection is the all-subpath criterion.
The Volterra bound uses the full conjugation by $Y_0$ in (1).
Equal leading exponents without that control do not certify a
connection constant.
