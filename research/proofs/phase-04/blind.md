# P4-BLIND · What is invisible even with the whole neutral category?

**Inputs.** Use a fixed finite group $G$ and the usual unitary braided
category of finite-dimensional $G$-graded spaces with a unitary action
sending the fibre at $g$ to that at $hgh^{-1}$ under $h$. On homogeneous
vectors the braiding is $c(v_g\otimes w)=g w\otimes v_g$. Use right
modules with left action on a right module $M$ given by
$r_M c_{M,Q}^{-1}$, the minus convention of
[P4-DMNO](../../glossary.md#p4-dmno) (16). Fix the neutral category and
its arrows when comparing two products on one object. No net realization
or imported register result. DMNO Example 3.6(ii–iii) gives background
for the two untwisted choices. See also
[P4-DAV](../../glossary.md#p4-dav) §3.1 for the commuting-pair
cohomology phenomenon. The examples below are proved directly.

**Output.** Two different losses of information occur.

1. For $G=S_3$, one neutral braided category admits two connected
   commutative separable algebra marks of the same dimension, with
   **inequivalent** module fusion categories. Even quotienting by
   braided changes of the neutral category does not identify them.
2. There is also a finite $G$ and a pair of connected commutative
   separable algebras with *the very same underlying object up to
   unitary isomorphism*. All simple multiplicities and absolute
   one-dimensional group-basis structure constants agree. The two
   multiplications are not isomorphic relative to the fixed neutral
   category. This second assertion fixes the arrow dictionary and
   does not quotient by arbitrary braided autoequivalences.

These are obstructions to inference from categorical data. A measured
extension might have extra analytic restrictions excluding one option.

**⟨1⟩1.** There are two marks of dimension $|G|$ in this category.

**Proof.** The function algebra $Q_e$ has basis $\delta_t$ in degree
identity, left translation action and pointwise multiplication. The
group algebra $Q_m$ has basis $u_g$ in degree $g$, conjugation action
and ordinary multiplication. Both are connected since invariant
degree-identity vectors form one line. The first is braided commutative
by ordinary commutativity. For the second,
$(g u_h)u_g=u_{ghg^{-1}}u_g=u_g u_h$. The splitting of multiplication
on $Q_e$ sends $\delta_t$ to $\delta_t\otimes\delta_t$.
For the group algebra the splitting is $m^*/|G|$ in the orthonormal
basis. Indeed $mm^*=|G|1$ and the adjoint intertwines the outer
bimodule actions, as one sees by translating the sum over factorizations
of each element. Both splittings preserve the grading and action.

**⟨1⟩2.** Right $Q_e$-modules have $|G|$ simple types, all invertible.

**Proof.** Write $M^t$ for the image of the right idempotent $\delta_t$.
The $G$ action identifies this graded fibre with the translate by
$t$ of $M^1$. Conversely a graded space at the identity determines all
fibres and their maps by this rule. The simples are indexed by a single
degree $x$ at the identity. For a homogeneous $v_h\in V^t$ the left
action of $\delta_s$ fixes it exactly when $s=ht$ and is zero otherwise,
by the inverse braiding. In the identity right fibre of
$M\otimes_{Q_e} V$ the surviving terms are precisely
$M^h\otimes V^1_h$ summed over $h$. If the simple degrees at identity
are $x,y$ this is a line of degree $(yxy^{-1})y=yx$.
This also gives the unit and the inverse simple of degree $x^{-1}$.
The reversed order in this fibre coordinate is harmless for the
count and can be changed to the usual group order by inversion.

**⟨1⟩3.** Right $Q_m$-modules are tensor equivalent to ordinary
representations of $G$.

**Proof.** Right multiplication by $u_g$ identifies the identity
grade with grade $g$. Thus a module is $W\otimes\mathbb C[G]$
where $W$ is the ordinary $G$-representation in the identity grade.
The group acts diagonally and the algebra acts on the last factor.
The left action of $u_g$ on $w\otimes u_h$ is
$w\otimes u_{gh}$ by the inverse braiding. Consequently balancing
two such modules multiplies the last labels in order and tensors the
two ordinary representations. The inverse on a generator of grade $k$
puts the first algebra label at the identity and the second at $k$.
Balancing verifies that this is inverse on arbitrary representatives.
Associativity and the unit follow from the product of the labels.
For $S_3$ there are only three simple representations (trivial, sign
and the two-dimensional summand of the permutation representation,
whose squared dimensions sum to six). This differs from ⟨1⟩2.
A braided equivalence transporting the algebra would also transport
the right-module category with the specified balancing, impossible.

**⟨1⟩4.** For a normalized unitary group two-cocycle $\alpha$ the
twisted version $Q_\alpha$ with
$u_g u_h=\alpha(g,h)u_{gh}$, graded as in $Q_m$, and action by
conjugation by the invertible $u_g$, is again connected, commutative
in the braiding and separable.

**Proof.** The cocycle gives associativity, and conjugation removes the
central scalar ambiguity in multiplication of the $u_g$, so defines an
honest unitary action. Braided commutativity follows from
$(u_g u_h u_g^{-1})u_g=u_g u_h$. The connectedness check is unchanged.
Left and right multiplication by basis elements are unitary in the
orthonormal basis. Taking adjoints of their inverse intertwining
relations for $m$ shows $m^*$ is bimodular. Each output basis vector
has $|G|$ decompositions with unit-modulus coefficients, giving again
$mm^*=|G|1$.

**⟨1⟩5.** If $\alpha(g,h)=\alpha(h,g)$ on commuting pairs, the
underlying equivariant graded object of $Q_\alpha$ is isomorphic
to that of $Q_m$.

**Proof.** The centralizer of $g$ acts trivially on the one-dimensional
fibre at $g$. Choose an identification at one representative per
conjugacy class and transport it around that class by the two actions.
Trivial centralizer actions give well-defined unitary identifications.
A grading-preserving algebra isomorphism would have to rescale each
basis element by a nonzero scalar, so any scalar relation invariant
under these rephasings is a test of the multiplication.

**⟨1⟩6.** An explicit commuting-pair-trivial cocycle gives distinct
multiplication.

> **⟨2⟩1.** Let $V=\mathbb F_3^4$ and let
> $r=e_1\wedge e_2+e_3\wedge e_4$ for the standard basis. Put
> $W=\bigwedge^2 V/\langle r\rangle$, with quotient map $p$.
> On $G=V\times W$ define
> $$
> (v,z)(w,u)=(v+w,z+u+p(v\wedge w)/2).
> $$
> Here division by two is in $\mathbb F_3$. Two elements commute
> exactly when $v\wedge w=0$.
>
> **Proof.** Bilinearity gives associativity, with zero identity
> and additive inverse. The commutator $aba^{-1}b^{-1}$ has last
> component $p(v\wedge w)$ and first component zero. A nonzero
> multiple of $r$ cannot be a simple wedge since its exterior square
> is nonzero, whereas a simple wedge squares to zero.
>
> **⟨2⟩2.** Write $\ell$ for extraction of the $e_1\wedge e_2$
> coefficient **before** quotienting and $\omega=e^{2\pi i/3}$.
> Then
> $\alpha((v,z),(w,u))=\omega^{\ell(v\wedge w)/2}$
> has the required property.
>
> **Proof.** The exponent is bilinear on the first coordinates,
> so gives a normalized two-cocycle, trivial on all commuting pairs
> by ⟨2⟩1. With $a_i=(e_i,0)$ the group relation
> $[a_1,a_2][a_3,a_4]=1$ holds. In $Q_\alpha$ the multiplicative
> commutator of $u_{a_i}$ and $u_{a_j}$ is
> $\omega^{\ell(e_i\wedge e_j)}u_{[a_i,a_j]}$ by the product law.
> Elements supported on the central last coordinates introduce no
> further phase. Thus the product of the two commutators is
> $\omega\,1$ in $Q_\alpha$ but $1$ in $Q_m$.
>
> **⟨2⟩QED.** The relation is independent of every individual basis
> rescaling. Steps ⟨2⟩1–2 and ⟨1⟩5 prove the claimed fixed-category
> obstruction. This distinguishes a coherent product even though every
> nonzero coefficient in the homogeneous basis has modulus one.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the first obstruction. Steps ⟨1⟩4–6
prove the second. In the first example the same neutral category
is sufficient to *list* the choices but cannot say which is marked.
In the second even a choice of object misses the product. Neither
example asserts indistinguishability of all **marked** scalar diagrams,
or the existence of two particular spin-chain limits.
