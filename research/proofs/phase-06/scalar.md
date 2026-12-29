# P6-SCALAR · How can finite scalar tests control a whole commutant?

**Inputs.** Countable matrix indices (finite sets allowed), with chosen
orthonormal coordinate names. An unknown array $X$ has a prescribed
finite bound $c_X$ on its operator norm. A specification is a countable
list of the following tests with fixed constants. No concrete operators
are supplied. We use complex conjugate coordinates as pairs of real
ones and the ordinary matrix product order. The intended application
is to the heights in [P6-PATH](paths.md) or to a separable graded circle.
There are no result imports. We use the von Neumann bicommutant theorem
for unital star algebras and ordinary finite-dimensional real polynomial
quantification.

* Bounded arrays with adjoints, products, linear combinations and scalar
  polynomial equations and closed inequalities on their entries. Use
  a bound also for each introduced product or linear combination, for
  instance the product or sum of the individual bounds.
* Strong or strong-star approximation of a bounded array on finitely
  many named vectors by some member of a countable list, at all positive
  rational tolerances, and convergence with any countable system of
  eventual thresholds. Also admissible are scalar limits or continuity
  tests of the form “for each $l$ some $m$ makes every listed inequality
  at $(l,m)$ true.” Each list of inequalities is countable. Tolerances
  in existential approximations may be halved, so closed inequalities
  suffice.
* For countable families of arrays, membership in their generated
  unital von Neumann algebras, inclusion, equality and passage to
  commutants, iterated a finite number of times in each specification.
  One may test identities linear and weak-operator continuous in a
  universally quantified member of such an algebra. Additional allowed
  tests include containment of a solution space of simultaneous linear
  equations $T A_j=B_j T$ in the span of a given finite list of fixed
  matrix units or specified independent intertwiners.
  Universal quantification here is over contractions, which suffices
  for homogeneous tests. Weak-operator continuity must be justified
  separately for other proposed identities.

**Output.** Existence of bounded operators on the corresponding coordinate
Hilbert spaces meeting the specification is equivalent to an infinite
branch of finite real polynomial feasibility tests. At each node the
variables are only finitely many scalars, with all dimensions and
bounds finite. This includes a way to handle equality with a commutant
without postulating an unknown complete collection of its operators
as data. With one fixed profile of the countably many discrete choices
in the proof, failure has a finite witness. Without one, the tree
need not be finitely branching. A branch criterion gives neither a
finite decision nor a running-time bound in that case.

## Proof

**⟨1⟩1.** Operator norm bounds, row and column tails and finite products
can all be imposed by countably many closed finite scalar tests with
integer choices.

**Proof.** Bound the norm of every finite square compression by $c_X$
using positive minors, or use rectangular corners between different
spaces. The resulting bounded form on finite vectors extends uniquely.
For each named row and column and $l\ge1$ choose a cutoff $b$ and
impose a squared tail bound $2^{-2l}$ between $b+1$ and every larger
finite cutoff. Every bounded operator allows such choices, individually
for each row and column. For $Z=XY$ require at each entry that the
sum through $b$ differ from $Z_{ij}$ by at most $2^{-l}c_Y$, using
the chosen row tail of $X$. This is necessary by Cauchy–Schwarz and
sufficient as $l\to\infty$ because the true sum obeys the same bound.
No norm convergence of finite sections is needed. Adjoint identities
use individual coordinates. Bound a vector norm above by bounding
all finite sums of squared coordinates. A named Hilbert vector can
itself be a column array of specified norm bound. This suffices for
all the indicated approximation tests.

**⟨1⟩2.** A universal upper bound on a finite-coordinate real linear
functional over the solution contractions of $T A_j=B_j T$ admits
such tests.

> **⟨2⟩1.** Work with the unit ball of all arrays $T$ of the indicated
> shape. On it every entry of $T A_j-B_j T$ is continuous in the
> topology of entrywise convergence.
>
> **Proof.** This ball is compact in that topology by the finite
> compression test. Approximate each product by finite sums, uniformly
> in $T$, using the **fixed** column tails of $A_j$ and row tails of
> $B_j$. This also proves that the topology is the weak operator
> topology on the ball. No tail of the universally quantified $T$
> is required.
>
> **⟨2⟩2.** To impose $\ell(T)\le h$ on all exact solutions, for each
> rational $\epsilon>0$ choose a finite list of equation entries,
> a rational $\delta>0$ and a finite corner size $b$. Require the
> omitted tails in each selected entry to contribute at most $\delta/2$
> uniformly in $T$. Test on **every** contraction $T_b$ of this finite
> corner that
> $$
>   \max|\text{selected finite residuals}|\ge\delta
>                      \quad\text{or}\quad
>            \ell(T_b)\le h+\epsilon.                            \tag{38}
> $$
> The corner includes all selected row and column indices and those
> of $\ell$. A dummy zero equation can always be included.
>
> **Proof.** For an exact infinite solution its compression has residuals
> at most $\delta/2$, so (38) yields the desired bound by decreasing
> $\epsilon$. Conversely if the exact bound holds, compactness in
> ⟨2⟩1 gives a finite list and $\delta>0$ for which residuals at most
> $2\delta$ imply $\ell(T)\le h+\epsilon/2$. Otherwise intersect the
> closed small-residual sets with $\ell(T)\ge h+\epsilon/2$ to obtain
> a violating exact solution. Take $b$ large enough for the fixed
> tail bounds, imposed by all finite tail sums. Extend $T_b$ by zero.
> Its selected full residuals equal the finite ones. This proves (38).
>
> **⟨2⟩QED.** The disjunction in (38) is closed in the named arrays
> for each $T_b$. The family quantified over is a fixed finite-dimensional
> contraction ball. The result is closed and expressible by a finite
> real polynomial formula, with quantifier elimination available at
> this finite step. The tolerance $h$ may itself be a continuous
> polynomial expression in named entries.

**⟨1⟩3.** One can construct a countable list of contraction solutions
whose convex hull is weakly dense in the solution ball.

**Proof.** For every real linear functional $\ell$ on finitely many
entries with rational real coefficients and every $k\ge1$, introduce
an existential solution $B_{\ell,k}$ of norm at most one. Require
the bound of ⟨1⟩2 with $h=\ell(B_{\ell,k})+1/k$. Such choices are
possible by compactness, since zero is a solution. The closed convex
hull has the same support function as the full solution ball, first for
rational functionals and then by uniform approximation on the ball
for all finite-coordinate functionals. If a point were missing,
a finite-coordinate neighbourhood would miss that compact convex hull.
Finite-dimensional separation in the projected coordinates gives a
contradiction. Rational convex combinations may be added to make the
list itself dense.

**⟨1⟩4.** These lists suffice for every indicated algebra and
intertwiner operation.

**Proof.** To take a commutant require $T$ to commute with the given
generators and adjoints when forming a star algebra. Use ⟨1⟩3 for
the resulting ball. An operator commuting with this list commutes with
the whole algebra by separate weak continuity, so iterating once more
gives the generated von Neumann algebra by the bicommutant theorem.
Inclusions follow by testing every member of one list for membership
in the other algebra. For a finite-dimensional proposed arrow span
one may, for each member of the test list, give linear coefficients
and require entrywise equality. Finite-dimensional subspaces are
weakly closed. The coefficients have a finite common bound for
independent arrows by equivalence of norms on their span, so one can
choose an integer bound if unknown. The zero span uses equality to
zero. These steps justify the universal tests for the specified
operations. In particular no product of two independently varying
weak limits is passed to the limit jointly.

**⟨1⟩5.** The asserted tree and reconstruction exist.

**Proof.** Enumerate the tasks, choosing witnesses for the first
finitely many requested discrete choices at each level, with the
previous choices retained. For new indices requested by a witness
put the resulting countable tasks on a fair enumeration, for example
by increasing sums of the creation depth and local task number.
Retain nodes whose finite systems are feasible, including earlier
systems. The finite upper-tail constraints requested in ⟨1⟩1–2
are scheduled for every finite endpoint. Use closed bounded discs
for the scalar entries. Any solution gives a branch with the
indicated choices. Along an infinite branch compactness in countably
many scalar coordinates gives a common solution to all the closed
finite constraints by a diagonal subsequence. Apply ⟨1⟩1–4 to that
solution. The same compactness proves the finite obstruction for
a prescribed profile. An inconsistent profile by itself cannot
exclude a different profile.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the equivalence. If a test is given
by a polynomial formula with real coefficients, the logical criterion
treats those coefficients as fixed numbers. Computability claims need
a representation of the constants and an effective list of tasks.
