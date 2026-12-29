# P1-LIFT · What cancels on an unbranched lift, and is the condition sharp?

[Register](../../dag.md#p1-lift) · Proposed

**Inputs.** In [replica](../../glossary.md#replica) compare a finite
list of fixed words on the same sequence of states and cuts. For the
continuum assertion assume C, M and E of [P1-SEW](sewing.md) on that
list, with the same base charts, collars, auxiliary stage and local
scales at each size. Use the connected base $f:X\to S^2$ of degree
$n$ and marked lift $p:Y\to X$ of degree $m\ge1$ in
[P3-LIFT](../phase-03/lifts.md). All branching of $p$ must lie over
the three marked target values of $f$. Write $F=fp$. Use any smooth
conformal reference $h$ on $X$ and its pullback by **unramified**
$p$ on $Y$. Put
$z_f=\mathcal Z(X,h)$ and $z_F=\mathcal Z(Y,p^*h)$ in
[P4-frame](../../glossary.md#p4-frame). Use P1-SEW (1) in these
frames, multiplying errors by the corresponding positive Weyl
conversions as needed. Call the errors $e_f,e_F$.

The independent necessity result below is finite spin algebra. It
allows tensoring with a commuting nearest-neighbour ancillary system
of fixed local dimension, with different bond states allowed at
different cuts. No continuum assumption enters this test.

**Output.** The hypotheses of P3-LIFT (1) are satisfied, explicitly
by step 1. For unramified $p$, put $A_N(f)=L_fG_f$ in the chosen
metric. At fixed list and $N\to\infty$,

$$
 A_N(f)^{-m}\big(W_N(f)^m,W_N(F)\big)\longrightarrow
                         \big(z_f^m,z_F\big).
$$

If $z_f\ne0$ and $u=e_f/|z_f|<1$, then

$$
 \left|\frac{W_N(F)}{W_N(f)^m}-\frac{z_F}{z_f^m}\right|
 \le
 \frac{e_F}{|z_f|^m(1-u)^m}
 +\frac{|z_F|}{|z_f|^m}\big((1-u)^{-m}-1\big),\qquad
 |W_N(f)|\ge A_N(f)(|z_f|-e_f).                                \tag{1}
$$

For arbitrary collections, cancellation of every local cycle scale
in a Laurent monomial is equivalent to balancing the counts of
each nontrivial length **at each junction**. This criterion is sharp
already against gapped two-qubit bonds. Among the stated towers it is
equivalent to $p$ unramified. Smooth metric compatibility is a separate
condition outside such towers.

**⟨1⟩1.** There is an explicit dictionary from P1-SEW to P3-LIFT.

**Proof.** In the notation of [P1-FRAME](frame.md), take the smoothed
metric $h'_f$ there. Write $a_f=L_h(u_f)$ for its Weyl exponent
and $a_1,k_\ell$ as in that proof. Use the positive per-sheet and
per-cycle quantities
$$
 V_N=\exp(-a_1+3k_1/2),\qquad
 C_{j,\ell,N}=
 \frac{\lambda_{j,\ell,N}}{\lambda_{j,1,N}^\ell}e^{-k_\ell/2}.
$$
Including all fixed points, $V_N^n e^{a_f}\prod_{j,\gamma}
C_{j,|\gamma|,N}=L_fG_f$. This is precisely P3-LIFT (1) with
additive error bounded by $e_f$ inside the parentheses, by P1-SEW.
Here the $\lambda$ may drift and the representation of one-sheet
factors in this dictionary is a convention.

**⟨1⟩2.** For unramified $p$, $A_N(F)=A_N(f)^m$ exactly.

**Proof.** P3-LIFT steps 2 and 4 replicate each root disc with its
same length $m$ times. The chosen cap is radial and its product
collar pulls back isometrically, so $h'_F=p^*h'_f$. The Weyl
integral of that pullback relative to $p^*h$ multiplies by $m$.
Apply step 1. The proof works also if $Y$ has several components.
On flat tori returning to unit area does not change the result, as
the constant Weyl shift has zero integral there.

**⟨1⟩3.** The stated joint convergence and bounds hold.

**Proof.** Divide by the common factor from step 2 and apply step 1
at the two words. Before the limit the first coordinate differs from
$z_f^m$ by at most $(|z_f|+e_f)^m-|z_f|^m$ by binomial expansion.
The second differs by at most $e_F$. At a nonzero base write the
normalized denominator as $z_f(1+\varepsilon)$ with
$|\varepsilon|\le u$. Sum the absolute nonconstant terms of the
negative binomial series to get (1). At a zero base a quotient
requires additional data even though the joint assertion survives.

**⟨1⟩4.** A gapped, strictly local addition can multiply the raw
overlap by
$$
 \prod_j\prod_{k\ge2}
 \left(\frac{1+t_j^k}{(1+t_j)^k}\right)^{b_{j,k}(w)} ,            \tag{2}
$$
where $b_{j,k}$ counts the $k$-cycles at $j$, the product ranges over
the three junctions $j$ and lengths $k\ge2$, and all $t_j>0$
are arbitrary.

> **⟨2⟩1.** Add a left and a right qubit per site, and use the state
> $(|00\rangle+\sqrt t\,|11\rangle)/\sqrt{1+t}$ on the right
> qubit of each site and the left qubit of its successor. At the
> three cuts use the indicated $t_j$.
>
> **Proof.** Distinct bonds are disjoint tensor factors even when the
> corresponding sites overlap. The sum of the complementary bond
> projectors (identity minus each pure bond projector) has that
> tensor product as its unique ground line and gap one. Adding it
> to any spin Hamiltonian on independent factors preserves the
> old levels and multiplicities strictly below one unit of excitation.
> In a scaling with energies multiplied by a diverging factor, each
> fixed bounded energy window is therefore unchanged eventually.
>
> **⟨2⟩2.** A bond interior to one arc contributes one. A crossing
> bond gives one power sum of Schmidt probabilities per cycle.
>
> **Proof.** The same permutation at both ends pairs identical
> normalized copies. For a crossing bond, contraction in Schmidt
> bases identifies all labels on each relative cycle, contributing
> $(1+t_j^k)/(1+t_j)^k$. Tensor factors multiply by independent
> summation. The length-one contribution is one.
>
> **⟨2⟩QED.** The commuting Hamiltonian in step 1 and contraction
> in step 2 prove (2).

**⟨1⟩5.** These additions preserve the hypotheses of P1-SEW when
they hold, with changed $\lambda$ and the same continuum tests.

**Proof.** Put each crossing ancillary bond into the appropriate
$E_j$, tensoring its image with that normalized bond vector.
The remaining ancillary states are entirely within arcs and can be
inserted by the same local isometry on each copy. In the formulation
embedding spins into a comparison Hilbert space, first map the occupied
arc subspace with its fixed interior ancillary state to these factors
and extend isometrically on its orthogonal complement by enlarging
unused middle spaces. The reference tensors embed in the occupied
subspaces. The one-copy distance is unchanged. The unnormalized
$J$ matrices acquire exactly the factors in (2), so multiply
$\lambda_{j,k,N}$ by the same numbers. The normalized tests do not
change. Since $2^{1-k}\le(1+t^k)/(1+t)^k\le1$, the change in
$1/L_w$ is bounded independently of $N$ for each fixed word,
including if $t$ varies with $N$. The vanishing error conditions
are preserved.

**⟨1⟩6.** A Laurent monomial $\prod_w W_N(w)^{a_w}$, with integer
powers, is unaffected by every addition in step 4, as a statement
about its multiplicative factor, if and only if
$$
 \sum_w a_w b_{j,k}(w)=0 \quad\text{for all }j,\ k\ge2 .           \tag{3}
$$

**Proof.** Sufficiency follows by multiplication. For necessity
vary one $t_j$ over a positive interval. A constant nonzero
rational function of it has no zero or pole at any finite point
after cancellation. If $k$ is the largest length there with nonzero
exponent, evaluate the divisor at $e^{\pi i/k}$. The numerator
$1+t^k$ has a simple zero there, no lower positive length has such
a zero, and $1+t$ is nonzero. This contradicts constancy. This
factor test does not divide by zero raw amplitudes. To exhibit a
failure on actual nonzero measurements one can take the original
system to be a product vector, or any instance where the relevant
values are nonzero.

**⟨1⟩7.** For $W_N(F)/W_N(f)^m$ condition (3) is equivalent to
$p$ unramified.

**Proof.** Total degree on both sides is $mn$, so equality of all
nontrivial counts forces equality also at length one. By P3-LIFT
step 2, above an $\ell$-cycle of $f$ a fibre return cycle of length
$t$ gives a cycle of length $\ell t$ and ramification index $t$
for $p$. There are at most $m$ cycles above each original cycle,
with strict loss if any $t>1$. Thus balanced counts force all
returns trivial. The converse is step 2.

**⟨1⟩QED.** Steps 1–3 prove the normalization and finite estimates.
Steps 4–7 establish the necessity against physical local factors, as
well as sufficiency for cancelling those factors. All limits at
fixed words hold simultaneously for a finite list using the same
cutoffs. For growing families the bounds in P1-SEW and (1) must
be checked with their full degree dependence.

## Consequences and limits

A common $t$ on every bond preserves translation invariance but tests
only counts summed over junctions. Independent bond choices in step 4
are essential to the stated necessity in the unrestricted class.
Changing a single crossing parameter between two values on successive
sizes can destroy a constant raw prefactor while preserving the continuum
tests. On balanced words with no tower, metric exponents need not be
related by a pullback. Use (1) of P1-FRAME on each word separately.
Extra seam phases, a fixed spin structure or a gravitational multiplier
are not in this scalar bosonic theorem.
