# P2-V · When do joint counts determine all Virasoro towers?

**Inputs.** An exact [P2-trace](../../glossary.md#p2-trace) multiset
and a pair of finite real central charges $c_L,c_R$. For the vacuum
application take [P2-S](sparse.md) with its cylinder identification.
For the abstract representation test the same data may be supplied
directly. Let $G(h,\bar h)$ be the multiplicity at a weight pair,
zero off the given support. Use the algebraic
[P2-modes](../../glossary.md#p2-modes) convention, with positive
definite inner product and adjoints on the algebraic sum of the joint
eigenspaces. An actual action need **not** be provided to apply the test.

**Output.** The following procedure is necessary and sufficient for
existence of such two commuting unitary positive-energy Virasoro
actions with the prescribed weights and central charges. In that case
it determines the graded representation up to unitary equivalence,
including primary multiplicities, descendant relations and all
overlaps of descendants within a tower.

For a real charge $c$ and highest weight $u$ let $K_{c,u}(a)$ be
the grade-$a$ Gram matrix of the ordered negative-mode monomials on
a formal unit highest vector. Set $d_{c,u}(a)=\operatorname{rank}K_{c,u}(a)$,
with $K_{c,u}(0)=[1]$ and $d_{c,u}(a)=0$ outside nonnegative integral
grades. On
$$
 \mathcal L=\operatorname{supp}G+\mathbb Z_{\ge0}^2
$$
in order of increasing total dimension set
$$
 P(h,\bar h)=G(h,\bar h)-
 \sum_{\substack{(u,v)\in\mathcal L\\u+v<h+\bar h}}
 P(u,v)\,d_{c_L,u}(h-u)\,d_{c_R,v}(\bar h-v).
 \tag{1}
$$
Require $P\in\mathbb Z_{\ge0}$ at **every** pair in $\mathcal L$,
including absent weights, and for each $P(u,v)>0$ require
$K_{c_L,u}(a),K_{c_R,v}(a)\succeq0$ for every $a\ge0$. If an
action is already assumed, (1) through any fixed total cutoff uses
only data through that cutoff and finite matrices. Full existence
requires the tests at every grade.

**⟨1⟩1.** The matrices are finite and determined algebraically by $c,u$
without a choice of quotient.

**Proof.** Use the induced highest-weight module for one algebra. The
Poincaré–Birkhoff–Witt basis consists of the ordered negative-mode
monomials indexed by partitions of $a$. See
[P2-Ast](../../glossary.md#p2-ast), §§2.1–2.2, taking both modes and
the central generator to be the negatives of that source's generators.
This changes its descending zero-mode eigenvalues to our ascending
ones. To pair $X|u\rangle,Y|u\rangle$ take the coefficient of the
highest vector in $X^*Y|u\rangle$. Commute modes to negative, zero,
positive order, evaluating $L_0$ and the central element at $u,c$ on
the highest vector. Reordering terminates by word length, then inversion
count, since commutators shorten the word. The resulting matrices
are real polynomial in $c,u$, with rational coefficients. Different
grades are orthogonal.

**⟨1⟩2.** This pairing is Hermitian and contravariant. Its positive
semidefinite case gives the unique unitary cyclic quotient generated
by a unit highest vector.

**Proof.** In ordered words of the enveloping algebra, keep only the
terms with neither negative nor positive factors, evaluating the
remaining zero modes and centre at $u,c$. This functional is conjugated
by $*$, since the negative and positive ends exchange and the middle
generators are self-adjoint. It annihilates the left ideal defining
the highest vector, as is also seen by taking the highest coefficient
after acting on it. By conjugation it annihilates its adjoint right
ideal. Applied to $X^*Y$ this proves well-definedness and Hermitian
symmetry. Moving a generator between sides gives contravariance by
associativity. In any unitary cyclic realization the very same
commutations compute inner products. Its kernel is precisely the
radical, because vanishing norm in the realization means zero vector.
Conversely when all matrices are positive semidefinite the radical
is invariant by contravariance, and quotienting gives a positive
definite cyclic module with the required adjoints and grade dimensions
$d_{c,u}(a)$. This uses the full kernel, including relations inherited
from earlier grades.

**⟨1⟩3.** A unit simultaneous primary at $(u,v)$ generates a product
of these quotients. The product is irreducible on its algebraic domain.

**Proof.** The two mode families commute. Moving the modes as in
⟨1⟩1–2 gives the tensor product of the two Gram matrices at bidegree
$(a,b)$. Its rank is their rank product. At $b=0$ or $a=0$ this
also proves necessity of each single-factor positivity test. Quotient
by the product form's radical gives exactly the tensor product of
the positive quotients. In this cyclic product a simultaneous primary
above the top would be orthogonal to its whole bidegree, since each
spanning word contains a negative generator whose adjoint kills it.
Any nonzero invariant algebraic subspace contains a homogeneous
nonzero vector, by projecting a finite sum using polynomials in the
two zero modes. At minimal total grade such a vector is primary. It
must therefore be at the top and generates the module.

**⟨1⟩4.** Every action in the input class splits as an orthogonal
sum of such products.

**Proof.** Only finitely many states have total dimension below any
fixed bound by heat summability. At a new dimension take, in each
weight space, the orthogonal complement of the towers already
generated. The complement to their algebraic sum, taken grade by
grade, is invariant under every mode by the adjoint relations. A
positive mode on a vector in the new complement has smaller total
dimension, where the complement is zero. Hence the new vectors are
simultaneous primaries. Choose an orthonormal basis. Distinct basis
vectors give orthogonal towers, since commuting the modes in any
cross inner product leaves only the inner product of the highest
vectors times a scalar, or zero. This also covers different highest
weights at the same total dimension. All lower towers are orthogonal
to the new ones by invariance. Induction covers each finite-energy
space and Hilbert completion gives the orthogonal Hilbert sum.

**⟨1⟩5.** Equation (1) is forced, including at the missing weights,
and the tests suffice.

**Proof.** The upward closure $\mathcal L$ is locally finite in total
dimension, since its generating pairs are locally finite and each
adds finitely many pairs below a cutoff. Each old tower contributes
exactly its rank product in ⟨1⟩3. Each new copy contributes one at its
top. Step ⟨1⟩4 thus gives (1) for every realized spectrum, with a zero
leftover at absent pairs. Conversely under the tests take $P(u,v)$
orthogonal copies of each product in ⟨1⟩3. Their joint counts equal
$G$ by rearranging (1), and outside $\mathcal L$ all counts vanish.
Heat traces and the joint domains follow from the given multiplicities.
Checking only the observed support would miss contradictions from
mandatory descendants at absent pairs.

**⟨1⟩6.** The remaining freedom is exactly unitary choice on the
simultaneous primary multiplicity spaces for equivalence of actions.

**Proof.** An intertwiner takes the common kernels of the positive modes
in each weight to the corresponding kernels. Its action there extends
uniquely by applying the negative modes. Conversely each choice of
unitaries on these spaces extends isometrically by the Gram products
and orthogonal splitting, then by completion. This describes the
intertwiners of the realized representations. With only abstract
eigenvalue blocks specified, embedding the towers in chosen coordinates
of those blocks is also undetermined.

**⟨1⟩QED.** The graded construction in ⟨1⟩1–3, decomposition in
⟨1⟩4, count identity and converse in ⟨1⟩5, and equivalence in
⟨1⟩6 prove the test and inverse. In the conditional vacuum route
P2-S supplies its scalar inputs first.

## Scope

Positive modes of **both** algebras define primary here. Currents of
an extended chiral algebra, state-field maps, local operator products,
and an integrated diffeomorphism action require further structure.
The test neither assumes generic Verma characters nor drops null
states by a universal oscillator factor. It requires exact equality
of weights and exact matrix ranks.
