# P2-Y · Which marked symmetry traces separate charge multiplicities?

**Inputs.** An oriented [P2-trace](../../glossary.md#p2-trace)
already identified, for instance by [P2-S](sparse.md). Let $G$ be a
**specified** compact group with a strongly continuous unitary action
$U(g)$ preserving each finite joint weight block. For each tested
$g\in X\subset G$ supply the complex numbers
$$
 \frac{\operatorname{Tr}\big(U(g)e^{-2\pi y_j H}
                        e^{2\pi i x_j(S-\lambda)}\big)}
 {Z_\square^{m_j}}
 \tag{1}
$$
on a sequence as in P2-S (1), with $H$ of eigenvalues
$\Delta-\kappa$ and $S$ of eigenvalues $s$. The sequence may depend
on $g$. Take $1\in X$, using the unmarked data for the identity.
An insertion realizing (1), in the same normalization and frame,
is additional input. For the primary refinement assume the action
commutes with every mode on the graded domain of
[P2-V](virasoro.md). Also import [P2-A](angles.md) ⟨1⟩1 for
cyclotomic conjugacy and [P2-F](finite.md) (1) for the example.

**Output.** These data determine exactly the restrictions to $X$
of each finite-block character. They determine the full graded
$G$-representation for **all** allowed finite multiplicities precisely
when no nonzero virtual finite-dimensional character vanishes on $X$.
In particular a dense subset suffices. For a finite group the sharp
universal menu is **one generator of a representative of each
conjugacy class of cyclic subgroups**, with the trivial subgroup free.
Under the mode hypothesis the same information resolves all primary
multiplicity representations. Equivalence is unitary with the group
elements named. No operation on a microscopic trial state is assumed
to insert this group.

**⟨1⟩1.** At every tested element one obtains the character on
each joint weight block, even if some traces vanish.

**Proof.** Multiply (1) by $Z_\square^{m_j}e^{-2\pi y_j\kappa}
e^{2\pi i x_j\lambda}$. The term at dimension $D$ is
$e^{-2\pi y_jD}\sum_s\chi_{D,s}(g)e^{2\pi i x_j s}$,
where $|\chi_{D,s}(g)|\le g_{D,s}$ in dimension-index notation.
Process the known levels in increasing order. After subtracting
lower terms, multiply by $e^{2\pi y_jD}$. The higher tail is smaller
than every fixed power of $|x_j|$ by P2-S ⟨1⟩1. Taylor extraction
therefore gives all complex coefficients through degree $k-1$
when the known spin support has $k$ distinct points. Dividing by
$(2\pi i)^l/l!$ at order $l$ gives the Vandermonde system on these
points. It is invertible regardless of character zeros. No lowest
nonzero twined level needs to be guessed. The recovered characters
conversely give the traces by absolute convergence.

**⟨1⟩2.** Virtual characters describe all remaining ambiguity.

**Proof.** On each block a unitary representation splits into a
finite sum of irreducibles by taking invariant orthogonal complements.
For two finite-dimensional irreducibles $V,W$, the normalized Haar
average of the action on $\operatorname{Hom}(V,W)$ is a projection
onto intertwiners, by invariance of the measure. Taking traces
shows that $\int_G\overline{\chi_V}\chi_W$ is one for equivalent
irreducibles and zero otherwise by Schur's lemma. Hence a full
character fixes all multiplicities. Equality on $X$ permits exactly
differences by virtual characters vanishing there, subject to the
nonnegative multiplicities and dimensions of the actual blocks.
For a universal obstruction split a nonzero such virtual character
into positive and negative irreducible sums. They have equal dimension
since $1\in X$ and are inequivalent. Place them as alternative actions
at one block of a trace with that count. A common faithful summand
can be added if available and desired. Conversely a trivial kernel
forces equality on every block. The independent block intertwiners
give a joint graded unitary. A dense set suffices by continuity of
the finite characters. This necessity statement permits arbitrary
finite blocks, without imposing local field products.

**⟨1⟩3.** For finite $G$ one generator per cyclic subgroup up to
conjugacy suffices.

**Proof.** At an element of order $d$, every character is an integer
sum of $d$-th roots of unity. By P2-A ⟨1⟩1, equality of such sums
persists under simultaneously raising the roots to any power prime
to $d$. This is precisely passage to another generator. Conjugation
also leaves the value unchanged. Every element generates a cyclic
subgroup. Thus the proposed tests give the entire character, to
which ⟨1⟩2 applies.

**⟨1⟩4.** Omitting one such nontrivial subgroup class loses universal
identifiability.

**Proof.** Index rows and columns by representatives $K,H$ of
cyclic subgroups, in nondecreasing order of size. Consider the
ordinary permutation character of the action on $G/H$. Evaluated
on a generator of $K$ it equals the number of cosets fixed by $K$,
nonzero precisely if $K$ is conjugate into $H$. This is an upper
triangular integer matrix with positive diagonal. A rational linear
combination of its columns is therefore the indicator of the
omitted row. Clear denominators to get a nonzero virtual character
vanishing at every tested element and at the identity. Apply ⟨1⟩2.
The construction uses integer multiplicities, which is why the
answer can use fewer tests than the number of conjugacy classes
of elements.

**⟨1⟩5.** Under the mode hypothesis, replace all dimensions in
P2-V (1) by characters at each tested element to recover primary
characters.

**Proof.** Commutation preserves the common positive-mode kernels.
The action on their descendants is the same action on the
multiplicity factor tensored with the identity on the quotient
tower. Thus each lower character contributes with the rank product
of P2-V, independent of $g$. Induct through the grades with these
coefficients. The preceding separation criteria then apply to the
primary multiplicity spaces.

**⟨1⟩6.** The unmarked data need not select a distinguished action
even on an ordinary compact boson.

**Proof.** Take the circle target of P2-F with $G_{\rm metric}=R^2>1$
and vanishing two-form. Mark either momentum parity $(-1)^p$ or
winding parity $(-1)^w$ as the generator of an external
$\mathbb Z/2$. These are the order-two restrictions of the two
symmetries in [P2-BOS](../../glossary.md#p2-bos) (2.12)–(2.17).
Each is faithful and preserves the same vacuum. The lowest positive
dimension $1/(2R^2)$ comprises the two states $p=\pm1,w=0$.
The two traces on that block are $-2$ and $+2$. No graded unitary
intertwines the named actions. The underlying unmarked system is
identical, so forgetting the choice erases the difference in every
unmarked observable.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the exact invariant, ⟨1⟩3–4 the
sharp finite-group menu, ⟨1⟩5 the tower refinement and ⟨1⟩6 a
physical distinction requiring a marking.

## Scope

These are ordinary unitary representations on the untwisted Hilbert
space. Twisted sectors, projective multipliers, background gauge
phases, fusion junctions and a specific inclusion of local algebras
are additional data. The character calculation identifies no such
objects. Even within an unmarked theory with a known full symmetry
group, a named homomorphism from an external group is a separate
choice.
