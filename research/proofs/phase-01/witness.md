# P1-TEST · Which local estimate excludes a false thermal table?

[Register](../../dag.md#p1-test) · Proposed obstruction

**Inputs.** At the same three cuts let $D_{pq,k}$ be the inverse
pair of [P1-CAL](calibrate.md), with junctions $1,2,3=AB,BC,CA$ in
order. Use the actual positive scalar $d_{pq,k}=W_N(D_{pq,k})$.
Let $s_k$ below denote a power sum of a probability list, unrelated
to the one-sheet $s$ of [P1-LOCAL](local.md). The square word
$\square$ is [rectangle](../../glossary.md#rectangle) at $m=1$.
For the explicit family use [P2-K](../phase-02/qubits.md)
steps 1–4 and the superpolynomial version of
[P2-H](../phase-02/parents.md). For the local test use only
P1-LOCAL, with its single-copy vector $B$, scaled cycle operators
$J$ and nonzero normalization $s$. In the application to
[P1-SEW](sewing.md) fix the limiting positive fractions and
the geometries in C. The inverse pairs have strictly positive
limiting geometric amplitudes by [P1-FRAME](frame.md) on spheres.

**Output.** The **degree-at-most-four** test
$$
 \mathcal B_N=\frac{W_4\,d_{12,2}}
                   {d_{12,4}\,d_{13,2}\,d_{23,2}}                \tag{1}
$$
must remain bounded under the local conditions in step 2.
In P2-H it grows as a positive constant times $N^{\gamma/2}$.
Thus the obstruction is present even without measuring an
eight-sheeted skew word. Step 4 gives a sphere-only failure.
Step 5 describes the stronger power-law mismatch separately.

**⟨1⟩1.** With $r_{p,k,N}=\lambda_{p,k,N}/\lambda_{p,1,N}^k$,
write $a_{pq,k}=d_{pq,k}/(r_{p,k,N}r_{q,k,N})$. Then
$$
 \mathcal B_N=\frac{W_4}{L_\square}
               \frac{a_{12,2}}{a_{12,4}\,a_{13,2}\,a_{23,2}} .
$$

**Proof.** The square has a four-cycle at each of the first two
junctions and two transpositions at the third. Substitute
$L_\square=r_{1,4,N} r_{2,4,N}r_{3,2,N}^2$.
The inverse pairs are ordinary marginal power sums by P1-CAL
step 1. They are strictly positive. Formula (1) cancels even
independent positive end factors exactly.

**⟨1⟩2.** Suppose $a_{12,2}$ is bounded above and the three
other $a$'s are bounded below by a positive constant. Then

$$
 \mathcal B_N\le
 \frac{a_{12,2}}{a_{12,4}a_{13,2}a_{23,2}}
 \left(
   \frac{\|B\|^8}{s^4}\|J_{1,4}\|\,\|J_{2,4}\|\,\|J_{3,2}\|^2
       +\frac{8\eta}{L_\square}
 \right).                                                       \tag{2}
$$

In particular the boundedness of the parenthesis suffices. For
the fixed-auxiliary-stage version of P1-SEW, take one sufficiently
large fixed stage $t$ before taking $N\to\infty$.

**Proof.** Apply P1-LOCAL (1) and the product norm bound in step 3
there. Under P1-SEW at fixed $t$, convergence on the inverse pairs
is to the corresponding regularized exterior values. These are
within $e^{\rm reg}(t)$ of positive sphere values, so the stated
bounds hold for sufficiently large $t$. Strong single-copy
convergence, $s^\circ>0$, bounded local operators and
$\eta=o(L_\square)$ give the bounded parenthesis. This does not
use the terminal **values** of the mixed square tests. In the
moving-stage version of P1-SEW, norm bounds may depend on $t_N$,
but the vanishing errors in P1-SEW (1) still give a bounded
$W_4/L_\square$ and the inverse-pair bounds.

**⟨1⟩3.** For the P2-H family one has
$$
 s_4\sim C N^{-\gamma},\qquad
 s_2\sim C^{1/2}N^{-\gamma/2}\sum_j\sqrt{p_j},\qquad
 \mathcal B_N\sim 1/s_2 .                                       \tag{3}
$$

**Proof.** On the ideal equal-label state of P2-K every connected
degree-$k$ scalar equals $s_k=\sum u_j^k$. For its probability list
$q$ in P2-K step 2, the labels satisfy
$u_j=q_j^{1/4}/D_N^*$ with $(D_N^*)^4=(C N^{-\gamma})^{-1}$.
The normalized retained list has the same limiting square-root
sum as $p$ by summability. The added group contributes
$\sqrt{M\varepsilon}=O(N^{\gamma/2}/M)\to0$ to $\sum\sqrt{q_j}$.
This proves the first two assertions. The comparisons in P2-K
step 3 and P2-H step 3 give errors smaller than every inverse
power in the vector and hence in each raw contraction at these
degrees. They survive division by the powers in (3). Substitution
in (1) gives the last assertion. The estimates are uniform on the
macroscopic arc sets specified in P2-K.

**⟨1⟩4.** Even on spheres alone the normalized value of $U$
from P1-CAL using the inverse-pair calibrations grows as a positive
constant times $N^{\gamma/4}$.

**Proof.** $U$ is connected of degree four with one four-cycle and
three transpositions over the three junctions. At fixed geometry,
each calibrated $t_{p,k}$ is asymptotic to a fixed positive multiple
of $\sqrt{s_k}$ by (3). The rescaled $U$ therefore has order
$s_4/(\sqrt{s_4}s_2^{3/2})\asymp N^{\gamma/4}$ with a convergent
positive prefactor. Its prescribed sphere value would be one.
P1-CAL (2) applies even to drifting complex factors, so a change
of their phases cannot repair this mismatch.

**⟨1⟩5.** The extra vacuum-growth law of P1-THERM step 5 would
already fail on the inverse pairs.

**Proof.** If the scales have the indicated $N^{-x_k}$ orders
for all junctions and the sphere test holds then the two powers
would be $N^{-2x_2}=N^{-c/4}$ and $N^{-2x_4}=N^{-5c/8}$.
By (3) they would require both $\gamma=c/2$ and $\gamma=5c/8$,
impossible for $\gamma>0$. Step 2 does not need this extra law.

**⟨1⟩QED.** Steps 1–3 identify which local bounds cannot hold
together, and steps 4–5 rule out two possible repairs. If inverse
pairs fix the scales, (2) forces growth of its parenthesis at least
of order $N^{\gamma/2}$. The division between a divergent scaled
corner, bad normalization or failure of a comparison of the
one-copy vector is gauge dependent. Without an explicit choice of
cut maps there is no unique failed matrix entry.

## Scope

This diagnoses a **size-dependent, growing-range** family with a
unique finite-volume vacuum and very small gap. It does not show
such a failure in a fixed finite-range critical model. Conversely,
matching the small witnesses is necessary here and does not suffice
for the operator, geometry and uniformity assumptions in P1-SEW.
