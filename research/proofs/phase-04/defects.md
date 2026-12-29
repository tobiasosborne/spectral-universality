# P4-DEFECT · What extra measurements identify defect operations?

**Inputs.** Start with a neutral [collared scalar datum](../../glossary.md#p4-collared),
possibly given by [P4-SPIN](spin-sewing.md). Enlarge the permitted
oriented pieces by a specified set of bosonic lines, junctions and
sources, with fixed incidence, order, local frames and reflection.
A boundary type now includes the ordered marked points on its circle,
the line labels, directions and all source data on a collar.
Use positive cylinders transporting **exactly these marks**. Assume
the following observations and compatibility tests.

* Measure the complex scalar of every closed matched diagram of the
  chosen pieces, including their reflections, mixed with the old
  pieces. This includes all relabellings of equal ports and all
  simultaneous closures. The enlarged family has the properties of
  P4-collared. In particular there are arbitrary positive marked
  lengths, finite continuous cylinder loops, simultaneous shortening,
  and positive trace pairings also for linear combinations across
  disconnected pieces. Legs can be matched freely **within** a type.
* For every additional relation to be imposed (isotopy, a fusion
  resolution, a braid, a change of basis or an identity with a known
  scalar), give the two corresponding finite linear combinations
  $F,G$ of pieces of the same exterior type. If necessary use a
  positive collar on each exterior port. Test the single scalar
  $$
           \mathcal Z(\operatorname{cl}((F-G)^\dagger(F-G)))=0 .  \tag{50}
  $$
  This test is imposed for all instances of the desired relations.
  For a family of shrinking cores use all the required positive
  collars. No zero-width tensor in an infinite space is declared.
* To apply this to measurements at a cutoff, take the normalized
  limit for each fixed marked word first and supply the matching
  identification with the indicated closed geometries. If obtained
  by a density argument, use a common continuous extension for
  **marked** geometries and their relative normalization. Plain
  Belyi density has no such implication.

**Output.** The marked data determine the complete represented
collection of these collared operations up to one simultaneous
unitary per type, preserving the labels and their orientations.
The tests (50) are necessary and sufficient for all specified
relations in that representation. They do not prove a claim of
exhaustiveness of the labels. Two explicit examples below exhibit
ambiguities even when every unmarked scalar is given.

**⟨1⟩1.** The enlarged table supplies a single joint representation.

**Proof.** Apply [P4-SEW](sewing.md) to the enlarged type set.
Neither an energy spectrum nor an identification of a decorated
space with the original vacuum space needs to be prescribed.
Restriction to the original pieces recovers the original equivalence
class by P4-SEW uniqueness. Equality only on diagrams within each
of several subfamilies would not identify their joint relative bases.

**⟨1⟩2.** Each required relation holds exactly if its test holds.

**Proof.** The scalar in (50) is $\|T_F-T_G\|_{\rm HS}^2$ by
P4-SEW ⟨1⟩2. No positivity or division by a particular vacuum matrix
element is needed. If the compared operations are known bounded
maps before adding exterior cylinders, equality after adding them
implies equality by their matrix entries between energy blocks, since
each added cylinder is injective with dense range. This cancellation
is unavailable for an unspecified singular operator domain.

**⟨1⟩3.** A version using only norms is possible for phase-sensitive
comparisons when coherent combinations can be prepared.

**Proof.** For parallel $F,G$ write $N(F)$ for the corresponding
squared trace norm in the sense of the pairing in (50), that is,
the **squared Hilbert–Schmidt norm**. Then
$$
 \mathcal Z(\operatorname{cl}(F^\dagger G))
  =\tfrac14\{N(F+G)-N(F-G)
            +iN(F-iG)-iN(F+iG)\}.
$$
Every closed diagram that can be split into two such halves uses this
formula. One can also compare a complex scalar $z$ with a nonzero
reference of known phase by measuring $|z\pm r|^2, |z\pm i r|^2$.
For general closed scalars this requires coherent access within
the **same** external type or a physical method of matching it to
that reference. Squaring each amplitude in isolation is insufficient.
For the precise doubled-system example see
[P4-CA1](../../glossary.md#p4-ca1). Its normalized squared modulus
would allow the displayed comparison only when the indicated sums
and relative phases are also accessible.

**⟨1⟩4.** Unmarked amplitudes alone cannot decide even the dimension
of a specified externally inserted topological line.

**Proof.** Use the constant-one theory on oriented surfaces. At each
endpoint of a named oriented line take $\mathbb C^d$ or its dual
according to its direction. Use tensor products over the ordered
points. A line segment supplies the identity pairing in fixed dual
bases, with the corresponding bend for two inputs or two outputs,
and a closed line evaluates to $d$. Take disjoint embedded lines
with no junctions, transverse at marked boundaries and straight
through the collars. Gluing contracts the indicated indices and
reflection takes adjoints. Cylinders on these finite-dimensional
spaces are identities. This supplies all the stated positivity and
sewing conditions with $c=0$ and a simple unmarked vacuum. At
$d=1$ and $d=2$ every unmarked surface has the very same value, but
a single named loop distinguishes the marked theories. Tensoring this
construction onto any nonzero neutral sewing representation preserves
its unmarked amplitudes. These lines can be sums of identity lines.
The ambiguity is which operation the label specifies, without any
claim that the two neutral theories have different intrinsic defects.

**⟨1⟩5.** Even invertible background responses may be missed.

**Proof.** On surfaces with two supplied real one-forms $\alpha,\beta$
zero near each cut, multiply each piece by
$\exp(i\lambda\int\alpha\wedge\beta)$ with $\lambda$ real.
It sews by additivity, is conjugated by reflection and is one on
the unmarked source and on the chosen cylinders. A smooth pair
supported in a coordinate disc with nonzero integral distinguishes
two such couplings by scaling a form, already on the sphere of the
constant-one theory. This is precisely a source counterterm ambiguity
if equivalence is enlarged to ignore such counterterms. Unitary
equivalence preserving the marked amplitudes retains the distinction.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the reconstruction and interference
condition. Steps ⟨1⟩4–5 show the loss on forgetting marks. Neither
geometric topological invariance of an unknown defect nor intrinsic
completeness of a list of defects follows merely by declaring the list
as extra symbols.
