# P3-TRIPLE · What exactly does a word mark?

**Inputs.** Let $n\ge1$. Use [replica](../../glossary.md#replica) for three
bijections from an $n$-element bra set to an $n$-element ket set, and
[P3-relative](../../glossary.md#p3-relative) for the oriented sphere.
The target and all three junctions remain fixed, even if some are regular
values. A cover means a finite holomorphic map of compact Riemann surfaces,
possibly disconnected, unramified off those junctions, of total degree $n$.
Arrows are biholomorphisms over the identity of the target. For the finite
scalar use arbitrary complex unit tensors in three finite-dimensional
spaces. No continuum limit. No imported result IDs. Compare
[SV, pp. 1–2](../../glossary.md#sv) for the algebraic Belyi correspondence.

**Output.** The following three groupoids (objects and their invertible
maps) are equivalent.

* Words, with independent ket and bra relabellings.
* Triples $(a,b,c)$ with $abc=1$, with simultaneous conjugacy.
* Covers as above. The spelling $(1,a,ab)$ gives an inverse on objects.

This equivalence computes germs, components, genus, a canonical word,
deck groups, orbits of markings, multiplicities and reflection below.
At fixed $n$, if all three arc dimensions are at least $n$, the distinct
classes give **linearly independent** functions of a complex unit tensor.
Thus no further word identification gives a universal equality even
before a scaling limit, in this range.

**⟨1⟩1.** The relative triple forgets exactly the choice of ket labels.

**Proof.** Write $s=(\sigma_A,\sigma_B,\sigma_C)$, and let $(u,v)$ act by
$\sigma_D\mapsto u\sigma_Dv^{-1}$ for $D=A,B,C$. The relatives become
$v(a,b,c)v^{-1}$. Given such a $v$ from $s$ to $s'$, the only possible $u$
is $\sigma'_A v\sigma_A^{-1}$, and the relative identities give the other
two equalities. Choosing ket labels through $\sigma_A$ gives $(1,a,ab)$.
This also proves the statement on arrows. Both relabellings preserve $W$
by reindexing sums and factors.

**⟨1⟩2.** Gluing the closed hemispheres recovers all the covers, with the
stated orientation and marks.

> **⟨2⟩1.** Along arc $D$ glue bra disc $j$ to ket disc $\sigma_D(j)$
> pointwise over the real circle. A positive small loop from the lower
> half-plane crosses the next arc from bra to ket, then the previous one
> from ket to bra.
>
> **Proof.** At zero the two crossings are $B,A$ in that order. At one
> they are $C,B$. At infinity use the real local coordinate $-1/z$, giving
> $A,C$. Connect these loops to an interior bra point by paths in the bra
> hemisphere. Their permutations are $a,b,c$. The chronological product
> $c,b,a$ has permutation $abc$.
>
> **⟨2⟩2.** Each cycle of length $e$ supplies one point with local map
> $\zeta=w^e$, in a fixed target coordinate $\zeta$ zero at the junction.
> This includes $e=1$ and needs no common $e$ in a fibre.
>
> **Proof.** The neighbourhood consists of $2e$ successive half-discs.
> Continue a chosen $e$th root on them. The resulting disc coordinate
> is unique up to an $e$th root of unity, fixed by choosing a sector and
> a branch there. Open faces and edges already have the target charts.
> This produces a compact oriented surface and a holomorphic map.
>
> **⟨2⟩3.** Every cover is obtained uniquely up to the stated arrows.
>
> **Proof.** Each open hemisphere is simply connected and has $n$ disjoint
> lifts. Each lift continues uniquely across each open arc. This recovers
> the three bijections. The local normal form follows by factoring a
> holomorphic function with zero of order $e$ into a power and a unit and
> taking a root of the unit. This identifies the completions. A map over
> the target permutes the lifts and respects the glue. Conversely compatible
> permutations extend holomorphically at the vertices by the root charts.
>
> **⟨2⟩QED.** The construction and inverse in ⟨2⟩1–3 give the equivalence.
> A chosen sheet, a named cycle or a sector can be retained by requiring
> its transport under the same arrows.

**⟨1⟩3.** The orbits of $\langle a,b\rangle$ are the components. On an
orbit of size $q$ the genus is determined by
$$
2-2g=\ell(a)+\ell(b)+\ell(c)-q,
$$
where $\ell$ counts cycles on that orbit including fixed points. $W$ is
the product of the component overlaps.

**Proof.** Moves through two adjacent arcs generate the possible changes
of bra disc. Count $2q$ faces, $3q$ edges and the vertices of ⟨1⟩2.
After choosing the spelling of ⟨1⟩1, contraction indices on different
orbits are independent.

**⟨1⟩4.** Write $D_f=C_{S_n}(a,b)$ for the simultaneous centralizer.
The deck group of the cover $f$ is $D_f$. Its class contains $n!/|D_f|$
labelled triples and $(n!)^2/|D_f|$ labelled words. On a connected component
the deck group acts freely on ordinary fibres. With $t_i$ identical copies
of each distinct connected class $f_i$ the order is
$\prod_i |D_{f_i}|^{t_i} t_i!$.

**Proof.** Apply ⟨1⟩1–2 and orbit–stabilizer. A commuting permutation fixing
one point fixes its whole orbit. On repeated components choose the component
permutations and then independent isomorphisms. For a finite set of extra
markings $M$ on $f$, the marked classes are the $D_f$-orbits with deck
groups their stabilizers. The sum of reciprocal marked orders is
$|M|/|D_f|$. In particular a connected cover has $n/|D_f|$ distinct
rootings at a generic fibre, each with trivial stabilizer.

**⟨1⟩5.** These invariants admit a finite canonical representative and
an enumeration with prescribed ordered cycle partitions.

**Proof.** On a connected orbit try each bra root. Name it 1, then visit
in queue order, naming unseen neighbours under $a,b$ in that order.
Positive words reach the orbit since the permutations have finite order.
Minimize the two image lists lexicographically, then sort the component
records including their sizes. Rooted equality of records is exactly rooted
isomorphism. The minimizing roots on a connected component form one
free deck orbit. Markings can be included in the comparison by transporting
them before minimizing, with all permutations of identical components if
needed. For enumeration loop over ordered pairs $a,b$ of the specified
types and test $(ab)^{-1}$ and any orbit condition. Retain one record per
class. The number of passing pairs divided by $n!$ instead counts with
weight $1/|D_f|$ by ⟨1⟩4. These counts have different uses.

**⟨1⟩6.** Reflection of the target and source by complex conjugation
corresponds to $s^*=(\sigma_A^{-1},\sigma_B^{-1},\sigma_C^{-1})$ in the
exchanged labels. For $(1,a,ab)$ the new triple is
$(a^{-1},ab^{-1}a^{-1},ab)$. One has $W(s^*)=\overline{W(s)}$.

**Proof.** Reflection fixes the arc colours and exchanges upper and lower
discs, reversing each bijection. Take relatives again. Exchanging the
conjugated and unconjugated factors gives the scalar identity. A lift of
reflection exists precisely when the two records agree. Involutivity
requires that the two sheet relabellings in the disc exchange be mutual
inverses, a separate finite check.

**⟨1⟩7.** If the target junctions may also be permuted holomorphically,
one takes a further orbit under the six real Möbius permutations. Their
action permutes arc colours, with an additional disc exchange for an odd
permutation.

**Proof.** The unique Möbius map for each permutation commutes with real
conjugation by uniqueness on three points. It sends the intervals to the
intervals between the corresponding endpoints avoiding the third point.
The sign of its real determinant is the cyclic orientation sign. Negative
sign takes the upper half-plane to the lower. Thus the rule follows from
⟨1⟩2 and ⟨1⟩6. The stabilizer of the class in this six-element action counts
the liftable base maps. Each has $|D_f|$ lifts by composition. This extra
quotient need not preserve a labelling or the finite scalar at fixed arcs.

**⟨1⟩8.** In dimensions at least $n$ the functions for the original
ordered classes are linearly independent on the unit sphere.

**Proof.** Any linear identity extends by bihomogeneity $(n,n)$ to all
tensors, hence is a polynomial identity in the tensor entries and their
formal conjugates. Indeed these variables are an invertible linear change
of the real and imaginary parts over $\mathbb C$. In one word assign
distinct indices $1,\ldots,n$ to its $n$ edges of each colour. The
resulting monomial has positive coefficient. Its unconjugated and
conjugated factors are the two parts of the graph of discs. For each
colour the unique occurrences on the two sides of each index recover
exactly its paired edge. Every occurrence of this monomial therefore
comes from the same class. Its coefficient in the identity forces that
class's coefficient to vanish. Repeat for every class.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the equivalence, ⟨1⟩3–5 the algorithms and
weights, ⟨1⟩6–7 the changes of orientation or target, and ⟨1⟩8 separation.

## Scope

Gluing specifies the curve, map and triangulation, with the usual algebraic
interpretation over $\overline{\mathbb Q}$ by SV. It does not choose
equations, a homology basis, a spin structure or a sewing normalization.
For unequal degrees on unit tensors, pad the smaller word by degree-one
identity components before applying ⟨1⟩8. At small fixed dimensions
there can be extra identities. A single measured state need not separate
any two classes. Even at fixed genus the projection is part of the class.
