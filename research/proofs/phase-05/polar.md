# P5-POLAR · What polar series can be used without knowing a tau growth law?

[Register](../../dag.md) · Proposed

**Inputs.** Let $U$ be meromorphic on $\mathbb C$ with principal
parts $c_p(z-p)^{-\ell}$ on a locally finite set $\mathcal P$, with
integer $\ell\ge1$ and $0<|c_p|\le C$. Assume that outside a compact
set the discs $|z-p|<\eta |p|^{-\lambda}$ about poles are disjoint,
with $\eta>0$, $\lambda\ge0$. Assume $U(z)=O(|z|^\gamma)$ at infinity
off these discs, $\gamma\ge0$. No other result ID is imported.
[P5-STEIN](../../glossary.md) §2.1, Remark 2.1 and §2.3 provide
these geometric bounds for the applications. For related Painlevé I
series see [P5-HZ](../../glossary.md), (16) and (23).
Put $\rho=2+2\lambda$. Choose $z_0\notin\mathcal P$ and an integer
$k>\gamma$ with $\ell+k>\rho$. Write $J_{k-1}$ for Taylor
truncation in $z-z_0$.

**Output.** The absolutely locally uniformly converging expansion
away from the poles is
$$
 U(z)=P(z)+\sum_{p\in\mathcal P}c_p
 (1-J_{k-1}) (z-p)^{-\ell},\qquad \deg P<k .
 \tag{1}
$$
At any pole $p$, for each integer $j\ge k$,
$$
 [(z-p)^j] U(z)=(-1)^j{\ell+j-1\choose j}
 \sum_{a\ne p}\frac{c_a}{(p-a)^{\ell+j}} .
 \tag{2}
$$
There is a finite truncation estimate below. The entire ambiguity
in (1) is bounded using the geometric hypotheses on the function, even
if no scalar tau is supplied.

**⟨1⟩1.** There are $O((1+R)^\rho)$ poles in $|p|\le R$. One can
integrate around large discs on contours of length $O(R)$ lying at
$|z|\asymp R$ outside the exceptional open discs.

**Proof.** Each large pole in $|p|\le R$ contributes a disjoint disc
of area at least $\pi\eta^2R^{-2\lambda}$ inside $|z|\le R+O(1)$.
For the contour, detour the circle $|z|=R$ outwards around every disc
it intersects, using its exterior boundary arc. Take radii avoiding
tangencies. Such discs have radii comparable to $R^{-\lambda}$ and
lie in an annulus of width $O(R^{-\lambda})$. Area comparison bounds
their number by $O(R^{1+\lambda})$, so the total added length is
$O(R)$. One can shrink $\eta$ for geometric separation only if the
off-disc estimate is retained. Alternatively keep the original radii
and take the oriented boundary of the union with the disc $|z|\le R$,
allowing contacts of boundary arcs. The residue theorem then follows
by addition over the pieces. No requirement about the inclusion of
the poles in the detour annulus is needed.

**⟨1⟩2.** The $k$th derivative of $U$ is the sum of the $k$th
derivatives of the principal parts.

**Proof.** For fixed regular $z$ integrate
$U(w)/(w-z)^{k+1}$ about the contours in ⟨1⟩1 with positive
orientation. The integral divided by $2\pi i$ is $O(R^{\gamma-k})$,
locally uniformly in $z$. The residue at $z$ is $U^{(k)}(z)/k!$.
The residue at a pole $p$ is the negative of the $k$th derivative
of $c_p(z-p)^{-\ell}$ divided by $k!$, by applying the same contour
identity to just this rational term on a circle tending to infinity.
The residues are absolutely summable by $\ell+k>\rho$, using dyadic
annuli and ⟨1⟩1. Pass to the limit.

**⟨1⟩3.** Equations (1) and (2) hold.

**Proof.** On each fixed compact set the Taylor-subtracted tail in
(1) is bounded termwise by a constant times $|p|^{-\ell-k}$.
Subtracting the series removes the poles. The remaining entire
function has zero $k$th derivative by ⟨1⟩2. At $p$ omit the term
with pole there and use Cauchy's formula on a small circle to take
the $j$th coefficients of the regular terms. Their polynomial
subtractions and the polynomial $P$ do not contribute for $j\ge k$.

**⟨1⟩4.** For $m=\ell+j$, let $n_p(t)$ count other poles with
$|p-a|\le t$ and suppose $n_p(t)\le A t^\rho$ for $t\ge R$.
If all sites with $0<|p-a|<R$ are given with exact coefficients,
the absolute omitted error in the bare sum in (2) is at most
$$
 \frac{CA\,2^\rho R^{\rho-m}}{1-2^{\rho-m}}.
 \tag{3}
$$
If the finitely many retained sites and the centre are displaced by
at most $\epsilon$ each with the same labels, add
$$
 2m C\epsilon\sum_{0<|p-a|<R}(|p-a|-2\epsilon)^{-m-1},
 \qquad 2\epsilon<\min_{0<|p-a|<R}|p-a| .
 \tag{4}
$$

**Proof.** Split the tail into $[2^hR,2^{h+1}R)$ and bound each
term by the inner radius to power $-m$ times $C$. Sum the geometric
series. For (4) integrate the derivative of $z^{-m}$ along the
segment between each true and reported difference. Reported
distances can be used by subtracting a further $2\epsilon$ if
needed to certify the denominators. An empty retained list costs
zero. These are bounds conditional on a complete labelled list
and a tail count, with neither supplied by a pole finder.

**⟨1⟩QED.** The contour and convergence steps ⟨1⟩1–3 give the
expansion and local invariants. Multiply (3)–(4) by the binomial
coefficient in (2) for the corresponding coefficient error. All
bounds keep their displayed separation and tail constants.
