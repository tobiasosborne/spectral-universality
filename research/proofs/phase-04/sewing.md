# P4-SEW · Construct the whole collared sewing representation

**Inputs.** Take any [collared scalar datum](../../glossary.md#p4-collared)
as specified in [P4-PROJECT](projectors.md). No preassigned Hilbert
spaces, spectral formula, fields or nonzero amplitudes. Use
[P4-HEAT](heat.md), [P4-PROJECT](projectors.md) and
[P4-ORBIT](orbit.md). In particular all permutations, trace closures
and disconnected lists of parallel pieces are allowed. A single
boundary type will be denoted $b$. The set of types and set of pieces
need not be countable.

**Output.** The hypotheses suffice for, and are necessary for the closed
values of, a nondegenerate Hilbert space sewing representation with the
following meaning.

* A Hilbert space $\mathcal H_b$ for each type, Hilbert tensor product
  for ordered lists and $\mathbb C$ for the empty list. A piece $F$
  gives an operator $T_F$ from its input space to its output space.
  These operators are Hilbert–Schmidt, in fact trace class in the sense
  of summable singular values, with adjoints, disjoint tensor products
  and permutations respected.
* Every allowed matching is contraction along exactly those legs, including
  ordinary trace on a self-gluing. Closed values give the stipulated
  scalars. Each type's cylinder acts by $e^{-tH_b}$ with $H_b$ self-adjoint,
  bounded below and with finite heat traces for all $t>0$. Nondegeneracy
  means strong convergence to identity as $t\downarrow0$.
* Any two realizations, even if initially given only bounded maps with
  finite ordinary trace pairings and nondegenerate cylinders, differ by
  one unitary $U_b$ per type. With $U_{\rm in},U_{\rm out}$ their ordered
  tensor products this means $T'_F U_{\rm in}=U_{\rm out}T_F$ for **every**
  piece, $U_\varnothing=1$. The unitaries intertwine the generators with
  their domains. No independent choice of basis at different surfaces
  carrying the same boundary type is allowed.

**⟨1⟩1.** There is a common family of finite tensors for the projected
pieces, indexed by a choice of energy on each leg.

**Proof.** Set $\mathcal H_b=\bigoplus_E V_{b,E}$, with
$V_{b,E}=\mathbb C^{d_{b,E}}$ from P4-HEAT applied to that type. Use
colours $(b,E)$, positive ports for outputs and dual ports for inputs.
For every $F$ and tuple $\alpha$ of its exterior energies take a separate
vertex. Evaluate any closed matching of these vertices and their formal
reflections using the projected table of P4-PROJECT, identifying repeated
projectors along the same wire. Its ⟨1⟩4 gives precisely the hypotheses of
P4-ORBIT, including the bare wires and all open forms. Obtain tensors
$T_{F,\alpha}$ on the specified blocks. The vertex for an actual adjoint
agrees with the reflected vertex with the corresponding ordering. Indeed
their squared difference evaluates to zero by the diagram rule. The
same argument implements reordering of the exterior labels. A vertex
without legs is its own prescribed scalar by evaluating it in isolation.
When a type has no levels its space is zero and there are no blocks for
a piece incident to it. All closed matchings through such a leg vanish
by exposing a cylinder and using P4-PROJECT ⟨1⟩2.

**⟨1⟩2.** The tensors assemble into Hilbert–Schmidt operators and
the geometric seminorm becomes their Hilbert–Schmidt norm.

**Proof.** Apply P4-PROJECT (2) at zero additional lengths to the
diagram closing $F^\dagger$ against $F$. Its coefficient with all
legs at $\alpha$ is the squared norm of $T_{F,\alpha}$ by ⟨1⟩1.
Consequently
$$
          \sum_\alpha\|T_{F,\alpha}\|_{\rm HS}^2
             =\mathcal Z(\operatorname{cl}(F^\dagger F))
             =\|F\|_2^2 <\infty .
$$
Orthogonal direct sums give the asserted operator $T_F$. Polarization
gives the mixed formula as well. This works also for finite formal sums.

**⟨1⟩3.** If the legs $i$ of $F$ are shortened by lengths $s_i>0$ to
give $F^-$, then
$$
 T_{F,\alpha}=\exp(-\textstyle\sum_i s_i E_i)\,T_{F^-,\alpha}.
                                                               \tag{6}
$$
In the graded orthonormal bases **all entries** of each $T_F$ are
absolutely summable.

**Proof.** On each projected leg a returned cylinder acts as the scalar
$e^{-s_iE_i}$ by P4-PROJECT ⟨1⟩4. Evaluate the squared norm of the
difference in (6) by expanding its four closed pairings. Each is the
corresponding multiple of the shortened squared norm, giving zero.
This argument uses only finite blocks. An entry at $\alpha$ now has
magnitude at most $\|F^-\|_2 e^{-\sum_i s_i E_i}$ by ⟨1⟩2. The sum of
these bounds over all its indices is $\|F^-\|_2\prod_i q_{b_i}(s_i)$.
Summable entries express the operator as an absolutely convergent
trace-norm sum of unit matrix entries. For a finite network the sum of
absolute products over matched indices is bounded by the product of
the corresponding unrestricted entry sums. This proves absolute
convergence also for arbitrary repeated traces. In particular no
unbounded evaluation of a general Hilbert–Schmidt self-loop is used.

**⟨1⟩4.** Every closed matching evaluates to the given scalar.

**Proof.** Sum the finite block contractions of ⟨1⟩1 over all edge grades,
justified by ⟨1⟩3. This is precisely P4-PROJECT (2) at $\mathbf t=0$.
An actual positive-length cylinder counts as a vertex if needed.
A closed wire of zero length and no vertex on the unprojected Hilbert
space is not an allowed experiment.

**⟨1⟩5.** Every partial matching agrees as an operator with the map
assigned to the resulting piece $G$.

**Proof.** Let $B$ be the contraction of the maps on the original
pieces, retaining the ordered external legs. By ⟨1⟩3 it has summable
entries. The three closed diagrams computing
$\|B\|_{\rm HS}^2$, $\langle T_G,B\rangle_{\rm HS}$ and
$\|T_G\|_{\rm HS}^2$ have equal scalar value by ⟨1⟩4 and independence
of gluing order. Thus $\|B-T_G\|_{\rm HS}^2=0$. This includes gluing no
internal edges to form a disjoint union. It also shows independence
from a particular way of slicing the output into successive maps.

**⟨1⟩6.** The cylinders have the prescribed diagonal action.

**Proof.** The block from $E$ to $A$ of $T_{C_t}$ has squared norm
$\delta_{AE} d_E e^{-2tE}$ by closing the two projected copies.
The diagonal block has trace $d_E e^{-tE}$ by closing a single copy.
These values make its squared distance to $e^{-tE}1_{V_{b,E}}$ zero.
Thus the generator is multiplication by $E$ with the square-summability
domain for $E v_E$. The lower bound, heat trace and strong zero-length
limit follow from P4-HEAT and dominated convergence, including the
empty spectrum case.

**⟨1⟩7.** Any competing representation in the output has this
spectrum and the same projected table.

**Proof.** Its cylinders are positive by halving and taking the adjoint.
Their ordinary trace is finite by closure, and the positive unit-length
operator is compact. It has no kernel by the positive-root and strong
limit argument of P4-HEAT ⟨1⟩3. Rational times act by its positive
powers, and arbitrary times by continuity, using the semigroup and
the strong limit at zero. In detail the maps are locally bounded near
zero by uniform boundedness, hence on compact length intervals by
composition. This gives left as well as right continuity. The compact
spectral theorem gives the heat measure, necessarily that of P4-HEAT
by uniqueness. The ordinary trace pairings make each map
Hilbert–Schmidt by the pairing against itself. After identifying
the spectra, the finite cylinder filters of P4-PROJECT converge to
the orthogonal energy projections in Hilbert–Schmidt norm, and in
trace norm on a single loop by the $L^1$ approximation. Applying
(3) there gives agreement of all projected contractions. Equivalently
one can expose the collars and sum in the competitor's energy basis.

**⟨1⟩8.** All that remains is one simultaneous change of bases.

**Proof.** Apply P4-ORBIT ⟨1⟩7–8 to the two finite-block families.
Direct sums of the resulting block unitaries give $U_b$. They preserve
the weighted square-summability domains and intertwine all blocks, hence
all operators by ⟨1⟩2. Conversely a representation as specified evaluates
all Gram entries as inner products, all sewings by assumption and its
heat loops continuously for $t>0$, so supplies the scalar hypotheses
on the given geometry.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give existence including absolute convergence
and nondegeneracy. Steps ⟨1⟩7–8 prove necessity and uniqueness. This is
a construction from scalars, independent of the MW theorem. It does not
assert efficient basis recovery or supply algebras for subintervals.

### Continuity available without extra insertions

For pieces of a fixed signature varying so all the corresponding
mixed trace closures vary continuously, ⟨1⟩2 gives continuity in
Hilbert–Schmidt norm by expanding the norm of the difference. For smooth
metric variations on a fixed piece with fixed standard collars this
condition follows from continuity of the closed scalar. It says nothing
about removing every collar from a field insertion.
