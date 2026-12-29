# P3-LIFT · How does one lift a word without changing its local factors?

**Inputs.** Let $f:X\to S$ be a connected degree-$n$ cover of the ordered
sphere as in [P3-TRIPLE](triples.md), the sole result import. Fix $m\ge1$.
Allow a degree-$m$ map $p:Y\to X$ with every component surjective, initially
branched only in $f^{-1}\{0,1,\infty\}$. The projection to this **specified**
$X$ stays marked. Keep any base point, paths, local sectors, homology
curves or boundary labels when supplied.

For the conditional scalar conclusion assume the following fixed-word
form of sewing, compatible with the requests to [Phase I](../phase-01/INTERFACE.md).
Use [replica](../../glossary.md#replica) at the same fixed positive arc
fractions and the same sequence of sizes $N\to\infty$ in all words of a
comparison. Denote by $h_f$ a smooth conformal metric on $X$. Choose a
fixed smooth sphere metric and smooth the pullback in each root disc of
P3-TRIPLE ⟨1⟩2 by the same positive rule for the same junction and index.
Write the result as $\widehat h_{f,N}=e^{2u_{f,N}}h_f$.
For each fixed map $f$ under comparison give nonzero common factors
$V_N$ per sheet and $C_{j,e,N}$ per cycle at junction $j$ of length $e$.
Assume
$$
W_N(f)=A_N(f)\,[\mathcal Z(X,h_f)+\epsilon_N(f)],\qquad
A_N(f)=V_N^n\prod_{j,\gamma} C_{j,|\gamma|,N}\,
             \exp L_{h_f}(u_{f,N}),\qquad
|\epsilon_N(f)|\longrightarrow0.                                      \tag{1}
$$
Use the scalar [P4-frame](../../glossary.md#p4-frame) and multiply over
components. The $C$ may include the
[P1-cycle](../../glossary.md#p1-cycle) factors and cap conversions.
All further factors must have been accounted for, including coordinate
phases. One may take constant smoothing radii or radii depending on $N$
chosen compatibly on all lifts. The error in (1) is after **all** the
displayed divisions. This is a hypothesis, including at a zero.

**Output.** A finite algorithm gives every lifted word, intermediate
projection, ramification index and deck weight. For $p$ unramified and
$F=fp$, (1) gives a common normalization $A_N(F)=A_N(f)^m$ using lifted
reference metrics. Hence if $z_X=\mathcal Z(X,h_f)\ne0$,
$$
\lim_{N\to\infty} \frac{W_N(F)}{W_N(f)^m}
   =\frac{\mathcal Z(Y,p^*h_f)}{z_X^m}.                               \tag{2}
$$
The numerator may vanish. At a zero base there is instead the joint
statement (4). A branched intermediate map fails the test of cancellation
for arbitrary independent local cycle factors.

**⟨1⟩1.** All projections in the input are finite permutation data.

**Proof.** Denote the two independent loop permutations of $f$ by $a,b$.
Over each bra label $i$ introduce a fibre of $m$ labels. Choose arbitrary
$\alpha_i,\beta_i\in S_m$ and set
$$
A(i,t)=(ai,\alpha_i t),\quad B(i,t)=(bi,\beta_i t),\quad C=(AB)^{-1}.
$$
Use the arc word $(1,A,AB)$. Fibre projection intertwines both triples,
so projects faces and edges and extends across vertices by the power
charts. Conversely any $p$ gives just this data on an ordinary fibre
by path lifting. For the target $X$ fixed, isomorphisms are precisely
changes $t\mapsto k_i t$ with $k_i\in S_m$, acting for example by
$\alpha'_i=k_{ai}\alpha_i k_i^{-1}$. The stabilizer is
$\operatorname{Deck}_X(p)$. Transitivity on pairs detects connectedness.
A decoration is read on a lifted path by following the permutations
in crossing order (use inverse arc bijections on return). A boundary
circle with fibre return permutation $\pi$ has one component of degree
$e$ for each $e$-cycle of $\pi$, by cutting the circle at one point.

**⟨1⟩2.** Above a cycle of length $\ell$ of one base generator take the
fibre return permutation given by its lifted $\ell$th power. Every cycle
of length $t$ in that return gives an index $t$ point of $p$ and a
cycle of length $\ell t$ of $F$. Thus the lift is unramified exactly
when every return is identity.

**Proof.** A return on the base labels first occurs at step $\ell$.
Returning also on the fibre takes $t$ such turns. In local coordinates
the composite power is $\ell t$, so the map to the $\ell$th root disc
has exponent $t$. A change of cyclic starting point conjugates the return.
In particular the total number of cycles at each junction is at most
$m$ times the base number, with strict loss at any junction over which
$p$ branches. Consequently having the passport of $m$ copies of $f$ is
equivalent to being unramified **among these factorizations**. It is
also exactly equality of the local monomials for all independent
nonzero $C_{j,e,N}$, even if $C_{j,1,N}=1$ is fixed, since total degree
then determines the missing number of fixed points.

**⟨1⟩3.** A composite class $F$ of degree $mn$ contributes to a sum
over unramified $p$ with weight $1/|\operatorname{Deck}_X(p)|$ a total
coefficient
$$
\frac{b(F;f)}{|D_F|},\qquad
b(F;f)=\#\{p:F=fp,\ p\text{ unramified onto the specified }X\}.
\tag{3}
$$
For an observable depending on $p$, sum its values over the displayed
set before dividing by $|D_F|$.

**Proof.** Here $D_F$ is the deck group over $S$. Enumerate equivariant
maps of the ordinary fibres and use ⟨1⟩2. Equivalently enumerate invariant
partitions into $n$ blocks of size $m$ with the required quotient class
and returns. Each such partition admits $|D_f|$ identifications with the
fixed quotient. For a connected composite an equivariant map is already
determined by the image of one label. Precomposition by $D_F$ acts on
this finite set of projections, with orbits the isomorphism classes
over $X$ and stabilizers $\operatorname{Deck}_X(p)$. Apply orbit–stabilizer.
There is no division by $|D_f|$ when the target is specified.

**⟨1⟩4.** For $p$ unramified the smooth metrics can be chosen to satisfy
$\widehat h_{F,N}=p^*\widehat h_{f,N}$ and
$L_{p^*h_f}(u_{f,N}\circ p)=m L_{h_f}(u_{f,N})$.

**Proof.** Outside the discs this is ordinary pullback. In a base
coordinate $\xi=w^\ell$ a branch of the pullback metric has positive
smooth coefficient away from $w=0$, invariant under the finite group
of roots. Interpolate that coefficient by a radial smooth cutoff to a
positive constant in a smaller disc. This is invariant under root choice.
Use $w\circ p$ on every lifted disc. The result is literally the same
smoothing pulled back. Both the Dirichlet and scalar-curvature densities
in the Weyl law then pull back as two-forms, and integration gives the
degree. The Euler factor also scales in the exponent since
$\chi(Y)=m\chi(X)$, by the lifted cell counts. Hyperbolic metrics lift
with their curvature. Flat metrics lift with area multiplied by the
degree on each component, but changing a flat metric by a constant scale
has zero Weyl exponent. A connected unramified cover of the sphere has
degree one by the Euler count.

**⟨1⟩5.** Under (1), simultaneously on any fixed finite list of
unramified lifts of degree $m$,
$$
A_N(f)^{-m}\big(W_N(f)^m,(W_N(fp))_p\big)
\longrightarrow
\big(z_X^m,(\mathcal Z(Y,p^*h_f))_p\big).                              \tag{4}
$$
At a nonzero coordinate one may take all ratios to that coordinate.

**Proof.** The sheet and cycle exponents multiply by $m$ by ⟨1⟩2.
Step ⟨1⟩4 does the same for the last factor. Substitute (1) and use
continuity of finite powers and quotients off zero. For instance with
$|\epsilon_N(f)|\le e<|z_X|$, $|\epsilon_N(F)|\le e'$ the error of (2)
at this size is at most
$$
\frac{e'}{(|z_X|-e)^m}
 +\frac{m e\,|\mathcal Z(Y,p^*h_f)|}{(|z_X|-e)^{m+1}}.
$$
Integrate the derivative of the inverse power along the segment from
$z_X$ to $z_X+\epsilon_N(f)$. No relative numerator error is required.

**⟨1⟩QED.** Steps ⟨1⟩1–3 classify and count the lifts. Steps ⟨1⟩4–5
give the conditional normalization, (2) and (4).

## Limits of cancellation

Equal passport without a specified local isometry does not justify
multiplication of the Weyl exponent. If there are extra global multipliers
$M_N(f)$, (2) acquires the factor $M_N(F)/M_N(f)^m$ before taking limits.
If the vector on the right of (4) vanishes there is no projective datum
at this order. A pullback of a boundary label is geometry only. Whether
the corresponding boundary operation is measured needs additional input.
