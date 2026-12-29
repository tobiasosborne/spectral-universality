# P6-EXT · Do partial data admit one local completion?

**Inputs.** Fix the countable labelled alphabet, supports and joint
spectrum in [P6-NET](net.md), without its coefficient values. A query
specifies a closed disc of allowed values, radius zero permitted, for
one of the following scalar observations.

* A coefficient $M_p(a,b)$ or $N^x_{pq}(a,b)$ of P6-NET.
* A pair or triple amplitude at specified intervening lengths $t>0$
  and twists $\theta\in\mathbb R$. Write
  $u_p(t,\theta)=e^{-t E_p+i\theta s_p}$. These amplitudes are
  $$
    \sum_p u_p(t,\theta)M_p(a,b),\qquad
    \sum_{p,q}u_p(t,\theta)u_q(t',\theta')N^x_{pq}(a,b).
    \tag{5}
  $$
  Remove $e^{t\kappa}$ for each collar when comparing against the
  unshifted thermal convention. A product written with the cylinder
  Hamiltonian $D-\kappa$ contains that factor.
* A specified polynomial in finitely many of the preceding values and
  their conjugates. This includes a relation between experiments after
  multiplying by known calibration factors. Require a separate lower
  bound on any denominator cleared in this way if the original datum
  is a quotient. Closed inequalities on real parts or absolute values
  are allowed as well.

Use a finite or countable list. Real and imaginary data are joint.
The questions and permitted error discs are fixed **before** the test.
No physical states, operators, real-time values or trial dynamics are
inputs. Imports are P6-NET and [P6-CONE](cone.md), including its
bandwidth estimate.

A *preparation bound* for $(p,I)$ consists of a list of $m_p$ labels
inside the rational arc $I$ and a positive rational lower bound on
the determinant of their grade-$p$ Gram matrix. A profile chooses
one such specification per pair. Its determinant claims must be tested,
not assumed true. The profile need not specify any Gram entries.

**Output.** With a fixed profile there is a necessary and sufficient
hierarchy of **finite real polynomial feasibility tests** below, with the
given real constants. All tests pass if and only if a single generated
cylinder net realizes all queries with these preparation bounds. Failure
has a finite witness even if the missing data are infinite. Without a
profile, existence is equivalent to an infinite branch of one explicitly
defined countable tree. Well-foundedness is then an obstruction. The
unprofiled assertion is not a finite decision algorithm.

## The finite tests

Use complex scalar variables $M,N$ in closed unit discs. Exhaust the
closed tests 1–3 of P6-NET by finite submatrices, imposing rank **at most**
$m_p$ by minors. Include the profile inequalities, and use the tuples
of one fixed rational reference arc as the $B_l$ in test 4. At any use
of a tuple include its positive determinant bound and Gram positivity.
In (4) retain $E_l\le L$ for integral $L>\max(E_p,E_q)+\sqrt{2k}$,
with $d=L-\max(E_p,E_q)$. Enlarge the two right sides of P6-CONE (1)
respectively by
$$
     2e^{-d^2/(4k)},\qquad (d/k)e^{-d^2/(4k)}.                   \tag{6}
$$
Always use $M_{\rm bd}$ for the main term. Include every such test
for all $L$ as above. Apply (5) with energies at most $L$ and the
error allowances in ⟨1⟩2 below, again at every cutoff. Each level takes
only a finite list of these constraints. Exhaust by increasing levels,
taking all entries needed for the listed tests. No consistency between
the witnesses returned at different levels is required.

**⟨1⟩1.** Each finite test is polynomial in finitely many bounded
real variables.

**Proof.** Write every complex scalar in two real coordinates. Positive
semidefiniteness uses principal minors. Inverses in (4) use cofactors
over positive determinants. Clear these denominators in modulus bounds.
For the square root in $M_{\rm bd}$ one can adjoin a variable in $[0,2]$
with its square prescribed. The finite heat assumption makes each cutoff
finite. Constants such as $e^{-tE_p}$ are coefficients. A claim of
effective computation with uncertain input requires enclosures for
the coefficients, the spectral list and the heat tails.

**⟨1⟩2.** All needed tolerances can be chosen independently of the
unknown completion.

**Proof.** In an actual realization $|M|,|N|\le1$ by contraction.
The two discarded frequency sets in (4) have $|\nu|>d$ and total
variation at most two, giving (6). Write $T(t)=\sum_p m_p e^{-tE_p}$
and $B_L(t)=e^{-tL/2}T(t/2)$. In (5) the pair error is at most
$B_L(t)$ and the triple error is at most
$B_L(t)T(t')+T(t)B_L(t')$. These latter bounds hold even for
arbitrary entries of modulus at most one. For a product of scalar
observations with bounds $C_j$ on both full and truncated values and
errors $\epsilon_j$, add $\sum_j\epsilon_j\prod_{i\ne j}C_i$ by
telescoping. Sum over monomials with the absolute coefficients.
For the collar sums take $T(t)$ or $T(t)T(t')$ for the $C_j$.
All the tolerances tend to zero for each fixed test. Replace a heat
trace by any finite upper bound when preferred.

**⟨1⟩3.** A net passing the queries and preparation bounds passes every
level. Conversely the scalar witnesses to all levels have a subsequence
with common limit satisfying tests 1–3 and the full queries.

**Proof.** Necessity follows from P6-NET and ⟨1⟩2. For sufficiency fill
unused coordinates arbitrarily in their discs. Use sequential compactness
of the countable product, equivalently a diagonal subsequence. For each
fixed finite constraint, sufficiently late levels include it, and it
is closed. The rank ceilings and determinant bounds yield exactly the
ranks in P6-NET, also on each smaller arc. For each query (5) first pass
to the limit at fixed $L$, then take $L\to\infty$ using ⟨1⟩2.

**⟨1⟩4.** The limiting table satisfies the full causal test.

**Proof.** The fixed-$L$ inequalities with (6) survive by ⟨1⟩3 including
the determinant bounds. P6-NET ⟨1⟩1–2 already give the variation estimate
using only its first three tests. The summed measure is therefore defined
and (6) vanishes as $L\to\infty$ at fixed $p,q,a,b,x,y,k$. Apply P6-NET
to obtain a local realization. This proof never interchanges $L\to\infty$
with the large-$k$ support test.

**⟨1⟩5.** The profile can be quantified by a countable tree without
assuming any numerical preparation estimate.

**Proof.** Enumerate the pairs $(p,I)$ and the independent test tasks.
At depth $j$ choose tuples and positive rational bounds for the first
$j$ pairs. Include the first $j$ tasks whose required reference tuples
have been assigned, using for definiteness the first $j$ entries of
the task enumeration and skipping the unassigned ones. Include all
assigned determinant constraints and the preceding levels. Keep a node
exactly when this finite system passes. Every infinite branch provides
one profile under which each task is eventually tested. Conversely an
actual net gives strict positive determinants by the rank hypothesis,
so suitable tuples and rational floors give a branch. If the enumeration
is finite, repeat entries as needed. Empty levels are not the only
possible failure in an infinitely branching tree.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the profiled equivalence and finite
witness on failure. Step ⟨1⟩5 gives the intrinsic unprofiled criterion.
Selecting any branch and a diagonal limit, then taking the finite Gram
quotients of P6-NET, is an existence construction. It need not give
a computable branch or a convergence rate.

## What positive lengths alone resolve

For a fixed triple it suffices to know its exact values for **independent**
positive integer lengths and twists in a dense countable set, if a
completion exists. Here is the uniqueness argument. For one collar,
absolute convergence for $t\ge1$ permits continuous extension in twist
and Fourier projection to a signed spin. Order the distinct energies at
that spin. Multiply the sum by $e^{t E_{\min}}$ and send integer
$t\to\infty$. The remaining terms vanish by domination at $t=1$.
Subtract the result and continue. For two collars, first hold the second
one fixed and then run the same argument on each recovered coefficient.
The bounds of ⟨1⟩2 justify each extraction. Thus positive lengths and
rotations suffice for (2) of P6-NET on the marked alphabet. Looking only
at the trace of the heating operator supplies none of the labels.

## Why a quantitative hypothesis matters

Suppose a listed alphabet has finitely many labels of a specified type
inside a specified arc and they are the only allowed preparers there for
a nonvacuum grade. More generally enumerate all eligible labels there by
$a_1,a_2,\ldots$. The constraints $M_p(a_j,a_j)\le 1/k$ for every $j,k$
force the grade to disappear there. In the infinite case every finite
subset can still pass whenever a realizing net with that grade and a
free, redundant alphabet is available. Replace the finitely many affected
rotation and adjoint orbits by zero, leaving infinitely many duplicate
orbits for every preparer. Rank, generation and all other tests survive.
This explains the quantifier over profiles. With unknown preparation
strength, arbitrarily many successful levels need not imply realization.
