# P7-CP · Which changes of boundary state are physical channels?

**Standing.** Proposed. This is a characterization of arrows with
arbitrary spectator systems. It uses extra polarized boundary data.
It does not assign a channel to every identity of scalar traces.

**Inputs.** Take nonzero separable Hilbert spaces with fixed countable
orthonormal energy bases, nonnegative energy and heat trace finite
at every positive time. Optional marks are specified local von Neumann
algebras, covariance actions, distinguished normal states and a list
of products to preserve. Require compatible labels under composition.
For a realization from closed amplitudes assume the conditional
construction of [P7-CALC](calculus.md) ⟨1⟩5 including
[P6-COLLAR](../phase-06/collar.md) and add access to **all mixed
matrix elements below**, for instance by grade-resolved preparations
spanning each finite grade. The matrix units being probed need not be
locally supported. This is extra access, not an assertion that the
neutral vacuum produces those maps.

**Source.** Arrows $H\to K$ are normal unital completely positive maps
$\Phi:B(H)\to B(K)$ in the observable direction. Physical density
operators travel in the opposite direction by the trace preadjoint.
Composition is composition of maps and tensor product means independent
parallel maps. Prescribed local supports are inclusions
$\Phi(\mathcal A_H(I))\subset\mathcal A_K(I)$, with any stated
covariance and state conditions imposed separately. A list of products
required to survive as a subalgebra will be treated in ⟨1⟩5.

**Target.** For bases $i,j$ of $H$, $\alpha,\beta$ of $K$, let
$E_{ij}=|i\rangle\langle j|$. The scalar data in the chosen bases are
the analytic collar entries
$$
 e^{-t_1 E_\alpha^K-t_2 E_i^H-t_3 E_\beta^K-t_4 E_j^H}
 C_{\alpha i,\beta j},
 \qquad
 C_{\alpha i,\beta j}=\langle\alpha|\Phi(E_{ij})|\beta\rangle .
 \tag{1}
$$
In a candidate table test that removing these known factors gives
constants, with the indicated order of indices. The $t_l$ have positive
real parts. Use the same basis on every occurrence of each object,
transporting the matrix units, coefficients and marked tests together.
After removing the collars impose the two conditions
$$
 [C_{\alpha i,\beta j}]\succeq0\ \text{on every finite index set},
 \qquad\sum_i C_{\alpha i,\beta i}=\delta_{\alpha\beta}.
 \tag{2}
$$
For marks use the scalar tests of ⟨1⟩4–5. Use the composition in
⟨1⟩3 and the ordinary tensor product on paired indices.

**Output.** Formula (1) is a full and faithful symmetric monoidal
description of these physical arrows by the tested analytic tables.
Its isomorphisms are precisely marked unitary conjugations up to a
scalar phase. At fixed spaces, convergence of every coefficient to
another table passing (2) is equivalent to trace-norm convergence of
the preadjoints on each trace-class input, also after adjoining any
fixed separable spectator. Such limits respect composition. Loss of
the normalization in (2) is an exact obstruction to this statement for
a coefficientwise limit of unital channels.

## Proof

**⟨1⟩1.** A physical arrow satisfies (2) and the analytic bounds.

**Proof.** The finite matrix $[E_{ij}]$ on a finite list of input
basis vectors is a positive block operator, as a column times its
adjoint. Apply complete positivity and take the indicated matrix
elements. Finite sums of the diagonal units increase strongly to
identity. Normality and unitality give the second test, with absolute
convergence by Cauchy–Schwarz on the first. The same inequalities
give $|C_{\alpha i,\beta j}|\le1$, so on compact subsets of the four
open half-planes the dressed entries are absolutely summable by heat
traces, also after fixed derivatives by a small loss of heat time.
They define a marked analytic tensor of
[P7-marked](../../glossary.md#p7-marked).

**⟨1⟩2.** Conversely (2) gives exactly one such arrow.

**Proof.** Construct a Hilbert space $D$ by completing the span of
formal vectors $v_{\alpha i}$ with inner products
$\langle v_{\alpha i},v_{\beta j}\rangle=C_{\alpha i,\beta j}$,
after quotient by null vectors. The map
$V|\alpha\rangle=\sum_i |i\rangle\otimes v_{\alpha i}$ is isometric
by the second test. Then $\Phi(A)=V^*(A\otimes1_D)V$ is unital
and completely positive at every spectator size. It is normal since
increasing bounded positive nets converge weakly in every vector
pairing, also after tensoring with identity by approximation by
finite sums of simple tensors. This construction has exactly the
entries in (1). For projections $P_N$ onto increasing initial basis
segments, $P_N A P_N$ converges ultraweakly to $A$ by finite-rank
approximation of trace tests and the common norm bound. Normality
therefore forces the full map from its finite matrix units. The
preadjoint is partial trace over $D$ after the isometric embedding,
hence trace preserving and contractive in trace norm, also on a
spectator extension.

**⟨1⟩3.** For a second table $C'$ from $K$ to $L$ the composite is
$$
 C''_{p i,q j}
 =\lim_{N\to\infty}
   \sum_{\alpha,\beta\le N}
    C'_{p\alpha,q\beta}\, C_{\alpha i,\beta j} .
 \tag{3}
$$

**Proof.** Apply the compression convergence of ⟨1⟩2 in the
intermediate space to $\Phi(E_{ij})$. This is a specified compression
limit, with no assertion of absolute summability of undressed entries.
Associativity follows by uniqueness of the represented composite,
including for three maps with different orders of successive compression.
The identity is $\delta_{\alpha i}\delta_{\beta j}$ in the same basis.
For parallel systems the tensor of the isometries, with middle legs
reordered, gives the paired tensor table. This proves the asserted
functoriality and the two directions of the correspondence.

**⟨1⟩4.** State, support and covariance requirements have scalar tests.

**Proof.** Check
$\operatorname{Tr}(\rho_K\Phi(E_{ij}))=\operatorname{Tr}(\rho_H E_{ij})$
for the required states and all $i,j$. These suffice by normality.
Covariance under a prescribed pair of conjugation actions is the
corresponding identity on all matrix units for every group element.
For support take a bounded ultraweakly dense subset of the unit ball
of $\mathcal A_H(I)$ and a bounded ultraweakly dense subset of the
unit ball of $\mathcal A_K(I)'$. Test all matrix elements of
$[\Phi(A),B]=0$ for those two lists, evaluating $\Phi(A)$ by the
compression rule in ⟨1⟩2. Separate ultraweak continuity and the
bicommutant identity give exactly the required containment. The
commutant must be known, or characterized from the target operators.
Commutation with a smaller exterior algebra alone does not certify
that containment unless the relevant duality is supplied.

**⟨1⟩5.** The additional condition for preserving multiplication
with arbitrary insertions on either side of $A$ is
$$
 \Phi(A^*A)=\Phi(A)^*\Phi(A),\qquad
 \Phi(AA^*)=\Phi(A)\Phi(A)^* .
 \tag{4}
$$
An invertible arrow with inverse in this category is implemented by
a unitary.

**Proof.** The first defect in (4) is the square of
$(1-VV^*)(A\otimes1)V$ in the form $X^*X$. The second is the same
for $A^*$. Their vanishing gives both product identities with every
other input, and the converse follows by choosing the other factor
to be the adjoint. Thus a marked $*$-algebra of fusing operators is
transported multiplicatively exactly when (4) holds on its generators,
extending by products, linearity and normality to the generated von
Neumann algebra. Any unital completely positive inverse forces (4)
for every $A$, since the two Schwarz inequalities applied successively
give equality after the inverse and that map is injective.
A normal $*$-isomorphism maps the matrix units to matrix units with
rank-one diagonal projections by minimality and surjectivity.
Choose one unit vector on one diagonal and transport it with the
off-diagonal units. The resulting orthonormal basis is complete
by the second test of (2). The unitary between the bases implements
the map, unique up to a scalar as the full operator algebra has
scalar commutant. All marks must be preserved in both directions
for this to be an isomorphism of the marked objects.

**⟨1⟩6.** The topology in the output is exact for normalized limits.

**Proof.** Entrywise convergence yields convergence on finite matrix
entries of the predual image of a finite-support input by (1).
First use a positive trace-one input. For its limit image $\omega$,
choose $P_N$ with tail $\delta=\operatorname{Tr}((1-P_N)\omega)$
small. The image tails converge to $\delta$ for this $N$ since
all traces are one. For any positive trace-one matrix $B$ of tail
$d$, factoring its off-diagonal blocks through $B^{1/2}$ gives
$\|B-P_N B P_N\|_1\le 2\sqrt d+d$. The finite compression converges
in trace norm, so the full images converge. Linear combinations and
the contraction bound in ⟨1⟩2 extend the conclusion to all trace
inputs. The identical argument runs after tensoring with a fixed
spectator since its table is the identity and still satisfies (2).
Conversely finite matrix units as trace inputs recover every entry.
A telescoping estimate using the contractions gives convergence of
composites. Trace-norm convergence of all the predual images would
preserve their trace, so failure of normalization in the pointwise
limit is an obstruction. For example $A\mapsto\langle n|A|n\rangle$
on $\ell^2(\mathbb N)$ has coefficients tending to zero but sends
identity to one at each stage.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the exact category of arrows, ⟨1⟩4–5
its physical refinements and equivalences, and ⟨1⟩6 its scaling
criterion. Positivity on single observables is weaker. Already on
two levels transpose has the swap as its matrix (2), negative on
the antisymmetric vector, although it preserves every individual
positive matrix and its eigenvalues.
