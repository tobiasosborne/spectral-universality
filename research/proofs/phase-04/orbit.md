# P4-ORBIT · When does a table of contractions come from tensors?

**Inputs.** Let $a$ run over a set of colours, each with a specified
positive integer $d_a$. A labelled vertex $v$ has a finite ordered list
of ports of signs $+,-$ and colours $a$. Also allow its formal reflected
copy, with signs reversed. Match any two ports of opposite signs of the
same colour, including on the same vertex. Wires have no chosen ordering
in the drawing. Include bare wires, loops, finitely many copies of any
vertices, disjoint unions and the empty matching. Permutations of
identical copies preserve diagrams. An open diagram has a finite ordered
list of unmatched ports, which may include the ends of bare wires.

The input function $D$ gives a complex number for each **closed**
diagram, respects isomorphism and wire concatenation and satisfies:

* $D$ multiplies on disjoint unions, sends the empty diagram to one and
  an isolated wire loop of colour $a$ to $d_a$.
* Reflecting a diagram conjugates the value.
* For every finite list of open diagrams $A_i$ with the same ordered
  free signature, the closures
  $D(A_i^\dagger A_j)$ form a positive semidefinite matrix. Here glue
  corresponding free ends after reflection and extend linearly to formal
  combinations, conjugating the first argument.

These are abstract hypotheses. No imported result IDs. Use unitary
Schur–Weyl duality [P4-SW](../../glossary.md#p4-sw), bounded
self-adjoint spectral calculus [P4-SPEC](../../glossary.md#p4-spec),
Haar probability, Stone–Weierstrass and compactness of products.

**Output.** These conditions are necessary and sufficient for genuine
tensors $T_v$ on $V_a=\mathbb C^{d_a}$ with the standard Hermitian metrics,
using $V_a$ at positive ports and its linear dual at negative ports.
Reflection means conjugate coefficients with dual ports. Use ordinary
evaluation to close wires. The simultaneous solutions form **one orbit**
under $K=\prod_a U(V_a)$ with dual action at negative ports. The same
orbit assertion holds for arbitrarily many labels and colours. The proof
constructs a positive extension to all entry polynomials.

**⟨1⟩1.** Every system of tensors has the listed properties.

**Proof.** Contract partial diagrams first. Closing after reflection is
the inner product in the remaining tensor product. A bare loop evaluates
to the dimension. The other identities follow from ordinary finite sums.

**⟨1⟩2.** For finitely many vertices and their finitely many colours,
the invariant polynomials in the entries $z$ and $\bar z$ are spanned
by the closed contractions. Equivariant linear maps between mixed tensor
powers of the $V_a$ and their duals are spanned by wire pairings with
the specified external ports.

**Proof.** Turn a linear map into a tensor by dualizing its domain.
The central phase of each unitary group requires equal numbers of plus
and minus ports of that colour. Reordering those ports identifies the
invariants with the commutant on a tensor power of $V_a$. By P4-SW
it is spanned by permutations, even in dimensions where those are
dependent. Undo the reordering and dualizing. The factors for different
colours are independent by successive Haar projections. Apply the same
argument to coefficients of an invariant polynomial, polarized in each
of its vertex variables and their conjugates. The coordinate variables
$z,\bar z$ are algebraically independent as complex polynomials in real
and imaginary parts by invertible linear change of coordinates.

**⟨1⟩3.** Evaluating contractions by $D$ is a well-defined unital
multiplicative star functional $\phi$ on this invariant algebra.

**Proof.** The issue is the kernel of the contraction presentation.
Take a linear combination representing the zero polynomial. Remove
any isolated loops by their prescribed dimensions and separate the
multidegrees in the variables and their formal conjugates. For one
multidegree, cut off all vertices, leaving a linear combination $L$ of
wire pairings acting on the ordered tensor product of the vertex slots.
Average $L$ over permutations of equal copies of each vertex variable
and separately of each conjugate variable. This leaves its closed
evaluation unchanged. The resulting symmetrized functional is zero as
a tensor, by polarization of the zero polynomial. Its squared diagram
norm is its ordinary squared Hilbert norm, since closing two patterns
of bare wires uses only the loop dimensions. Therefore this formal
combination has zero diagram norm. Cauchy–Schwarz against the open
union of vertices gives zero for the original closed evaluation. This
proves well-definedness without assuming the pairings independent.
Multiplication, star and unit now follow from the first two hypotheses.

**⟨1⟩4.** Let $R$ be Haar averaging onto the invariant polynomials.
Then $L_0=\phi R$ is positive on **all** polynomial squares.

**Proof.** Write an arbitrary polynomial as
$p(z)=\langle b,W(z)\rangle$, where $W$ is a finite direct sum of
unsymmetrized tensor monomials in vertices and reflected vertices,
including the constant if necessary. Let $\rho$ be the resulting direct
sum representation. Then
$$
 R(|p|^2)(z)=\langle W(z), A W(z)\rangle,\qquad
 A=\int_K \rho(k)^*|b\rangle\langle b|\rho(k)\,dk .
$$
The positive square root of $A$ commutes with $\rho$. Every block of
$A^{1/2}$ is a linear combination of mixed wire pairings by ⟨1⟩2.
Hence each component of $A^{1/2}W$ in this direct sum of tensor spaces
is a formal sum of open diagrams with the same free signature. Its
squared norm evaluated by $\phi$ is nonnegative by the third input
and ⟨1⟩3. Add over the summands. This step uses positivity on **open**
diagrams, beyond positivity of squares of scalar invariants.

**⟨1⟩5.** The extension $L_0$ has a nonzero Hilbert space on which
the coordinate multiplications are bounded commuting normal operators,
and each invariant polynomial $f$ acts as $\phi(f)1$.

**Proof.** Complete the polynomial space in
$\langle p,q\rangle=L_0(\bar p q)$ after quotient by null vectors.
The constant has norm one. The averaging identity $R(fq)=fR(q)$
for invariant $f$ gives $L_0(fq)=\phi(f)L_0(q)$. Let
$r^2=\phi(\sum_j |z_j|^2)$, where the sum runs over all coordinates.
It is a finite nonnegative sum of squared diagram norms. Then
$$
 \sum_j\|[z_j p]\|^2=r^2\|[p]\|^2 .
$$
Each multiplication preserves null vectors and is bounded, also for
$\bar z_j$. They are mutual adjoints in each pair and commute. For
invariant $f$, the squared norm of $[(f-\phi(f))p]$ is zero by the same
identity and multiplicativity of $\phi$.

**⟨1⟩6.** A genuine simultaneous solution exists for these finitely
many vertex labels.

**Proof.** The commuting bounded real and imaginary coordinate
operators of ⟨1⟩5 have commuting spectral projections. Partition
$[-r,r]$ for each into finitely many Borel cells of diameter at most
$1/n$. At least one product of spectral projections is nonzero, since
they sum to identity. Pick a unit vector in its range and a point of
the corresponding joint cell. Pass to a subsequence on which the points
converge in this compact box, including the trivial $r=0$ case. For
each polynomial, evaluation on the operators on these vectors differs
in norm from scalar multiplication by its value at the limiting point
by a quantity tending to zero. This follows by telescoping monomials
using the common operator bound. For **every** invariant polynomial
the operator already equals the scalar $\phi(f)$, hence the point gives
the prescribed values simultaneously. Its complex coordinates define
the required tensors. An empty set of coordinates needs no choices.

**⟨1⟩7.** Two solutions for the finite list differ by a single element
of $K$.

**Proof.** Two distinct compact orbits are disjoint closed sets.
The continuous function given by distance to one orbit is invariant
and separates them. Approximate it uniformly on their union by
polynomials in entries and conjugates, then Haar average. This preserves
the uniform error and would give a separating invariant polynomial,
contradicting ⟨1⟩2–3.

**⟨1⟩8.** The finite conclusions hold simultaneously on the full sets
of labels and colours.

**Proof.** For each vertex, its prescribed squared norm is the closure
against its own reflection and is nonnegative. Take the product of the
corresponding compact spheres, a point at zero radius. Each diagram
equation is closed and depends on finitely many factors. Step ⟨1⟩6
gives the finite intersection property. A global solution follows.
For two solutions use instead the compact product $K$. Each required
vertex equality after applying $k$ is a closed constraint. Step ⟨1⟩7
supplies finite intersections, so one $k$ works on all labels.

**⟨1⟩QED.** Step ⟨1⟩1 gives necessity. Steps ⟨1⟩2–8 prove existence
and orbit uniqueness. The representative and the unitary need not be
canonical. With this absence of a gauge choice, symmetries can be
nontrivial even when the entire table is known. There is no bound here
on a separating degree or the cost of evaluating the contractions.
