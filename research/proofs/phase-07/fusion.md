# P7-FUSE · Residues for marked boundary changes and successive fusions

**Standing.** Proposed conditional transfer of individual channels of a
sewing. It resolves coincident sums of energies if the relative collar
speeds can be marked. The last part states the extra hypothesis for an
associator on spaces of marked blocks.

**Inputs.** Assume [P7-CALC](calculus.md), including the specified
geometric and physical inputs when using replica preparations.
Use [P4-SEW](../phase-04/sewing.md) on shortened pieces and
[P4-OPE](../phase-04/products.md) for a separated insertion cluster.
For $d$ marked seams strip the known Casimir and chart factors, retain
positive fixed collars in the surrounding tensors, and vary further
lengths $t_e\ge0$ and twists $\theta_e\in\mathbb R/2\pi\mathbb Z$.
On each seam write $P_{e,\alpha}$ for the finite-dimensional joint
projection with grade $\alpha=(E,l)$, $E\ge|l|$, $l$ integral, and
finite heat trace at all positive times. Use $e^{-tE+i l\theta}$.
All labels, multiplicity spaces, bases up to simultaneous unitary,
and any external states used as spectators are common across sewings.
An exterior map may have other ports with positive collars.

**Output.** For the normalized amplitude $A$ the transform
$$
 \int_{\mathbb R_+^d}\int_{[0,2\pi]^d}
    A(t,\theta)e^{-z\cdot t-i l\cdot\theta}
       \prod_e\frac{d\theta_e}{2\pi}\,d^d t
 =\sum_{E}\frac{A_{E,l}}{\prod_e(z_e+E_e)}
 \tag{1}
$$
starts at $\Re z_e>0$ and extends meromorphically with normal convergence
away from the polar hyperplanes. Each successive residue inserts the
corresponding joint projection in the original network. The residues
and the known grading, including any zero coefficients, determine $A$
in the convergence tube and on all permitted continuations. A single
generic ray of lengths with all twists suffices for exact recovery.
Boundary changes act on the residues by the specified linear maps.
Marked associators satisfy the pentagon under the common finite block
hypotheses of ⟨1⟩5. Nothing in (1) identifies individual vectors in an
unresolved multiplicity space.

**⟨1⟩1.** There is an absolutely summable series of joint coefficients
in the exterior projective tensor norm.

**Proof.** Split a small fixed positive collar from each side of every
seam and retain it in its vertex. In graded bases the absolute sums of
entries of the pieces are finite by P4-SEW ⟨1⟩3. With finitely many
external finite-energy insertions use P4-OPE ⟨1⟩5, keeping a positive
collar on every exposed leg. The sum over all joint labels and all
external entries of the contracted absolute products is bounded by the
product of the unrestricted entry sums. Grouping by the grades at the
$d$ seams gives tensors $A_{E,l}$ with total projective norm sum
bounded by that product, say $B$. Each coefficient is exactly the
contraction with the indicated projections. Inserting the variable
cylinders gives the series with factors
$\exp(-\sum_e t_e E_e+i\sum_e\theta_e l_e)$. It is holomorphic on
$\Re t_e>|\Im\theta_e|$ and continuous at real zero lengths. At
$\Re t_e-|\Im\theta_e|\ge b_e>0$ the tail omitting grades with some
$E_e>M_e$ is bounded by $B\sum_e e^{-b_e M_e}$. Thus a subleading
exponential in a long tube is directly predicted even when the vacuum
term is nonzero.

**⟨1⟩2.** Formula (1) and the successive residues hold.

**Proof.** Integrate the absolutely convergent expansion of ⟨1⟩1,
first projecting signed spin. Each length integral is
$(z_e+E_e)^{-1}$. On a compact set avoiding the listed hyperplanes
each reciprocal is uniformly bounded because every bounded energy
interval contains finitely many grades. Locally only finitely many
divisors enter and multiplying by their simple factors clears the
sum. Taking one residue merely replaces the filter on that edge
by $P_{e,(E_e,l_e)}$, so residues on different edges commute,
including self-gluings and disconnected diagrams. The series in
⟨1⟩1 reconstructs the amplitude. In (1) there is no holomorphic
addition permitted by the integral representation and absolute
series. General meromorphic germs with the same residues need not
have that property.

**⟨1⟩3.** A generic ray suffices, and merging the markings can lose
information.

**Proof.** Take $t_e=\beta_e t$ with all $\beta_e>0$. For fixed $l$ the
one-variable transform has sums of the coefficients at equal values
of $\beta\cdot E$. There are finitely many such grades below any
fixed bound. Avoid the countably many proper hyperplanes
$\beta\cdot(E-E')=0$ for different energy tuples. This full-measure
choice separates all tuples, and with known grade lists the residues
identify each one. The choice need not be well conditioned. For equal
speeds even the two functions $e^{-t_1}$ and $e^{-t_2}$ of zero spin
are indistinguishable. Changing a boundary functional to kill one of
these channels would require the marking. A related feature is that
the product of two independent series on the **same** collar parameter
adds energies and spins with multiplicity. In contrast, joining two
lengths in series along the same uninterrupted wire matches the
same projection and adds lengths. Both rules follow from multiplying
the series or the orthogonal projections, respectively.

**⟨1⟩4.** A true cluster contributes the geometric products of
P4-OPE to these residues.

**Proof.** Choose the separated chart and radii of P4-OPE ⟨1⟩1–2.
Before varying an added cylinder the inner vector is $b_R=R^{-D}m$
and the exterior is $L_R$, with the cap and Weyl factors as there.
The one-edge coefficient is $L_R(P_{E,l}b_R)$. Polarized exterior
tests spanning the grade recover $P_{E,l}m$ by multiplying by $R^E$.
For homogeneous inputs $u,v$ and the ordinary two-point cluster,
the output component at grade $(E,l)$ carries the power
$|z|^{E-E_u-E_v}e^{i(l-l_u-l_v)\arg z}$ by P4-OPE (12).
Dividing by those **known** powers identifies the coefficient at
one. Under a new boundary vector, functional or bounded insertion,
redo only the relevant contraction of these components, keeping
all gradings. The change is linear for a single occurrence and
multilinear for independently repeated occurrences. P7-CALC (2)
controls errors after insertion. A channel carrying a boundary
product as a product must additionally obey
[P7-CP](channels.md) (4). A separated cluster limit supplies
no bound for uncollared coincident fields.

**⟨1⟩5.** Finite marked changes of fusion basis are recoverable
under an explicit additional test.

**Proof.** For each parenthesization of four ordered inputs assume
that the selected polarizations of its intermediate channels span
the same finite-dimensional space of continued block germs at a
common base configuration. Supply the individual germs, or mixed
pairings that are positive definite on that space including between
different parenthesizations. Fix a basis in each list after removing
dependencies. Let $B_T$ be the column list for tree $T$. With mixed
pairings the change of basis is
$$
 F_{T\leftarrow S}=(B_T^*B_T)^{-1} B_T^* B_S .
$$
With the germs alone one may instead use a finite separating set
of scalar evaluations, since every nonzero vector germ is detected
by some evaluation against a separating test and the dimension
decreases at each independent test. Use the resulting column
matrices in the same formula. The common-span condition gives
$B_S=B_T F_{T\leftarrow S}$, hence
$F_{T\leftarrow S}F_{S\leftarrow R}=F_{T\leftarrow R}$.
The two paths in the five-tree pentagon give the same map if
their paths of continuation are identified. If each elementary
rotation factors as an identity on the prescribed spectators
and a local matrix on its three incident inputs, this is the
corresponding local pentagon. For orthonormal bases and a common
preserved pairing the changes are unitary. If the two continuation
paths differ by a loop, its marked transport must be inserted
before taking the comparison. Neither a sum of scalar blocks nor
a single unpolarized exterior implies the common-span, local
factorization or pairing hypotheses.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the ordered residue calculus and loss
on quotienting the markings. Step ⟨1⟩4 identifies its physical
fusion coefficients. Step ⟨1⟩5 gives the precise further input for
a finite block associator, without identifying an auxiliary Stokes
matrix with a sheet permutation.
