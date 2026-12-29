# P4-CLOSED · Which closed scalar data suffice?

**Standing.** Proposed conditional implication for [B1](../../dag.md#b1).
No open register row is a premise. Conventions follow
[replica](../../glossary.md#replica) and [the handoff](INTERFACE.md).

**Inputs.** All surfaces here are compact, smooth, oriented and bosonic.
Use these named inputs.

* **Words.** Fix one ordered positive arc triple. For each fixed transitive
  triple $abc=1$ use the bra-to-ket word $(1,a,ab)$, with positive loops
  from the bra and ket above the real line. The geometric dictionary
  assigns its connected cover $X$ over $0,1,\infty$. Use
  [SV](../../glossary.md#sv), especially Proposition 1.4, and
  [BR](../../glossary.md#br), PDF p. 5. A specified subset with dense
  oriented source classes at each genus also suffices.
* **Calibration.** A fixed prescription applied to the measured complex
  overlaps has finite limits $z_f$ for the maps $f$. It corrects **all**
  sheet, junction, coordinate and singular-to-smooth metric factors into
  a common frame. The intended datum at genus $g$ is
  $Z(X,h_X)/Z(S^2,h_0)^{1-g}$ for $Z(S^2,h_0)>0$.
  Here $h_0$ is unit round, $h_X$ is unit round, flat of area one or of
  Gaussian curvature $-1$ according as $g=0,1$ or $g\ge2$.
  The calibrated genus-zero number must be one. This is a type
  specification and a normalization, with no existence of $Z$ assumed.
  Absolute errors must tend to zero, also when the answer vanishes.
  The calibration of the actual experiments remains an upstream input.
* **Metric law.** Fix a real coefficient $c$ in the common convention
  $c_L=c_R=c$. Use the following Weyl factor for smooth **closed** metrics,
  with scalar curvature $R_h$ and $\Delta=\operatorname{div}\nabla$,
  $$L_h(u)=\frac{c}{24\pi}\int_X(|du|_h^2+R_h u)\,dA_h,\qquad
    z(X,e^{2u}h)=e^{L_h(u)}z(X,h).$$
  This is a stipulated scheme. Additional counterterms need separate
  data. Use compact uniformization P4-UNIF.
* **Compatibility tests.** Equal oriented source classes give equal
  numbers, including different maps and degrees. Conjugate classes give
  conjugate numbers (include the conjugate probes or extend to them by
  this rule). Transport the data to every smooth metric in each such
  class by diffeomorphisms and the displayed law. For every fixed smooth
  oriented surface and **every** sequence of these transported metrics
  converging in $C^\infty$ to a positive smooth metric on it, the numbers
  are Cauchy. These tests are necessary if a continuous scalar exists.
  The last test can instead be supplied by continuity of a candidate
  and agreement on the dense data when proving identifiability.

**Output.** The tests suffice for a unique finite continuous closed scalar
$\mathcal Z$ in the stated scheme, invariant under orientation-preserving
isometries, compatible with conjugation, normalized on the round sphere,
multiplicative under disjoint union and one on the empty surface. It gives,
in particular, the value for each closed gluing of smooth collared pieces,
with individual metrics, seams, lengths and rotations chosen before
forgetting the seams. There is a distinct additional positivity test.

**⟨1⟩1.** The calibrated maps give a dense set in each oriented moduli
space with no division by a deck group.

**Proof.** The three relative permutations are $a,b,(ab)^{-1}$. Transitivity
and [SV](../../glossary.md#sv) give exactly the connected Belyi maps up to
sheet isomorphism as the words vary. [BR](../../glossary.md#br) gives
density of their source classes. Each individual experiment labels its
sheets. No sum over identifications was taken. Orientation reversal
conjugates the value by the test. In particular swapping the hemispheres
takes the arc permutations to their inverses, and reindexing all ket and
bra indices then interchanges the finite overlap and its conjugate. A
calibration must preserve this relation.

**⟨1⟩2.** Transporting each number to a smooth metric in its conformal
class is unambiguous.

**Proof.** The curvature identity
$R_{e^{2u}h}dA_{e^{2u}h}=(R_h-2\Delta_hu)dA_h$, conformal invariance
of the Dirichlet integral and integration by parts give
$L_h(u+v)=L_h(u)+L_{e^{2u}h}(v)$. This cocycle is diffeomorphism natural.
In genus at least two the fixed-curvature metric is unique. In genus one
two flat representatives differ by a harmonic exponent, constant and
zero at fixed area. On the round sphere the real number
$L_{h_0}(u_\phi)$ for $\phi^*h_0=e^{2u_\phi}h_0$ is an additive character
of $\mathrm{PSL}_2(\mathbb C)$. It vanishes. Upper unipotents are conjugate
to their squares by a dilation, as are lower unipotents, and elementary
row reduction generates the group by both families. This disposes of
the Möbius ambiguity. The real cocycle also commutes with conjugation.

**⟨1⟩3.** Transport gives a dense subset of the space of smooth metrics
on each fixed surface.

**Proof.** Use the moduli topology, equivalently the quotient topology on
smooth metrics by orientation-preserving diffeomorphisms and positive
smooth Weyl multipliers. The quotient map is open since the saturation
of an open set is a union of homeomorphic translates. The full preimage
of the dense subset in ⟨1⟩1 is therefore dense. This uses all smooth
Weyl images. A collection of normalized constant-curvature metrics alone
would not be dense in this metric space.

**⟨1⟩4.** There is a unique continuous scalar on smooth connected
metrics with all the stated covariance properties.

**Proof.** Metrize the smooth topology on a fixed compact manifold.
Take the limit on any approximating sequence from ⟨1⟩3. Interleaving
two such sequences proves independence by the Cauchy test. For a sequence
$h_j\to h$, approximate each $h_j$ by a tested metric within $1/j$ in
distance and $1/j$ in scalar value. The latter sequence converges to the
assigned value at $h$. This proves continuity. The law and symmetries
pass to the limit by continuity with fixed diffeomorphism and fixed
smooth Weyl multiplier, and density gives uniqueness.

**⟨1⟩5.** Componentwise multiplication and assigning one to the empty
surface give every claimed closed gluing value.

**Proof.** Matching static collars glue smoothly with the chosen
identifications. Evaluate the resulting metric by ⟨1⟩4 separately on
each connected component. A rotation in a gluing must be a permitted
isometry of the boundary data. The word limit precedes approximation
of this fixed closed metric. Only afterwards may a cylinder length tend
to infinity or a surface degenerate. No uniformity in degree, genus,
neck length or distance to a node is used.

**⟨1⟩QED.** Steps ⟨1⟩1–5 construct precisely the scalar in the output.
The Cauchy test follows by restriction from any such continuous extension,
so within the stated calibration and metric law the criterion is also
necessary. It yields no modulus of continuity.

### What the test omits

For example take $c=0$ and constant connected values one except at
genus two, where the value is $1/2$. This passes the extension tests for
abstract calibrated numbers. Every double has positive value and the
torus trace is that of a one-dimensional zero Hamiltonian. For fillings
by a disc and a once-punctured torus the Gram matrix is
$\left(\begin{smallmatrix}1&1\\1&1/2\end{smallmatrix}\right)$.
It has negative determinant. This is an obstruction at the level of
closed data, with no claim that these numbers come from spin vacua.
Neither knowledge of the torus nor positivity of individual doubles
replaces the full reflection test.
