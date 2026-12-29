# P3-TRANSFER · What replaces the torus sum on a surface of any genus?

**Inputs.** Let $X$ be a connected compact oriented smooth metric surface
of genus $g$, $\Gamma=\pi_1(X,x)$, and $U$ a complex isometry-invariant
function of such surfaces, extended by products on disjoint unions.
One can instead use a conformal scalar. Every cover in this module is
finite and unramified with lifted metric, over the specified $X$. Base
labels and other decorations may be pulled back if $U$ is invariant
under the corresponding isomorphisms. Use the permutation convention of
[P3-LIFT](lifts.md). All degrees are positive integers. Compare
[P3-BNT](../../glossary.md#p3-bnt), (7)–(10), and
[P3-ORB](../../glossary.md#p3-orb), (22), (27), for the permutation
orbifold and exponential formulas.

For the conditional measurement take $U=\mathcal Z$ with
[P4-frame](../../glossary.md#p4-frame) and (1) of P3-LIFT on the
chosen replica base $f:X\to S$ and its lifts. Require $U(X)\ne0$ for
base ratios. For extension to arbitrary smooth targets use
[P3-NET](net.md) and assume continuity and compatibility of the
**calibrated** scalar in the smooth topology. Identification with a
gauged theory separately assumes the untwisted finite-group path sum
of ⟨1⟩4, including its normalization, with no discrete torsion.

**Output.** Define the connected transfer
$$
(\mathcal T_m U)(X)=\sum_{[p:Y\to X]\ {\rm connected},\ \deg p=m}
                 \frac{U(Y)}{|\operatorname{Deck}_X(p)|}.
\tag{1}
$$
This is (1) of [P3-HECKE](hecke.md) on scalar tori. For a finite
permutation group $G\le S_m$ put
$$
(\mathcal B_G U)(X)=\frac{1}{|G|}\sum_{\phi:\Gamma\to G} U(Y_\phi),
\quad
(\mathcal A_G U)(X)= |G|^{1-g}(\mathcal B_G U)(X).
\tag{2}
$$
Here $Y_\phi$ has the displayed $m$-sheet action, allowing disconnected
sources, and sums are over all homomorphisms. The sphere-normalized
transform is $\mathcal A_G$ if $U(S^2)=1$ on the chosen round sphere.
These formulas have an exact flag rule, the exponential and wreath rules
below, and finite replica implementations. Unlike genus one, the
connected degree operators fail to commute at **every** $g\ge2$,
already on $U\equiv1$.

**⟨1⟩1.** With $X_H$ the connected based cover associated with a
subgroup $H\le\Gamma$,
$$
\mathcal T_m U(X)=\frac1m\sum_{[\Gamma:H]=m} U(X_H)
 =\frac1{m!}\sum_{\substack{\phi:\Gamma\to S_m\\{\rm transitive}}} U(Y_\phi).
\tag{3}
$$
All sums are finite. A connected degree-$m$ lift has genus $1+m(g-1)$.

**Proof.** Cut to a simply connected fundamental polygon and attach
copies along paired sides by the generator permutations. The surface
relation $\prod_{i=1}^g[a_i,b_i]=1$ is exactly trivial return around
the common vertex. This constructs the cover and reads its inverse
by lifting paths. The sphere has only trivial monodromy. Connected
components correspond to orbits, and the deck permutations are those
commuting with the action. Labelling the fibre gives $m!$ choices
before dividing by this stabilizer. Choosing just one root gives
$m/|\operatorname{Deck}_X(p)|$ distinct based covers, in bijection with
the subgroups by the point stabilizer and its coset action. There are
at most $(m!)^{2g}$ representations before testing the relation. Lift
an Euler cell count for the genus. At $g=1$ the subgroups are the
sublattices, giving the stated weight-zero comparison.

**⟨1⟩2.** Fix a word of degrees $w=(m_1,\ldots,m_k)$ in order from
the base upwards, $D=\prod_i m_i$. For a connected top projection
$p:Y\to X$ let $f_w(p)$ count its flags of intermediate quotients.
Equivalently count invariant nested partitions of its ordinary fibre
with $\prod_{i\le j}m_i$ blocks at step $j$, including the two ends.
Then
$$
(\mathcal T_{m_1}\cdots\mathcal T_{m_k}U)(X)=
\sum_{[p:Y\to X]\ {\rm connected},\ \deg p=D}
 \frac{f_w(p)}{|\operatorname{Deck}_X(p)|} U(Y).
\tag{4}
$$
Any function of the full marked flag may be summed **inside** this
weight before forgetting projections.

**Proof.** Apply the subgroup version of (3) successively at the induced
roots. This counts all subgroup chains with denominator $D$. For fixed
rooted top subgroup $H$, an invariant partition corresponds to an
intermediate subgroup by the stabilizer of the root block. In reverse
take the fibres of the map of coset sets. This works for nested partitions
as well. The count is unchanged by conjugating the root. Summing the
$D/|\operatorname{Deck}_X(p)|$ rootings yields (4). For an invariant
function on the flags the same argument sums it once per partition
chain. If additional independent choices of labels are introduced
their multiplicities must be specified. This rule retains the actual
base map, including the distinction in P3-LIFT (3).

**⟨1⟩3.** For the full symmetric groups one has the formal identity
$$
1+\sum_{m\ge1} z^m\mathcal B_{S_m}U(X)
 =\exp\!\left(\sum_{m\ge1}z^m\mathcal T_m U(X)\right).                 \tag{5}
$$
For $G\le S_m$, $H\le S_k$, with $G$ acting inside each of the $k$
blocks permuted by $H$,
$$
\mathcal B_H(\mathcal B_G U)=\mathcal B_{G\wr H}U,\qquad
\mathcal A_H(\mathcal A_G U)=\mathcal A_{G\wr H}U .                     \tag{6}
$$

**Proof.** A disconnected cover is a multiset of connected ones.
$t$ copies of a component with deck order $b$ contribute denominator
$b^t t!$ by independent deck choices and component permutations.
Expand each exponential factor by powers and multiply to obtain (5).
For (6) first fix the homomorphism to $H$. On its fibre action, a lift
to $G^k\rtimes H$ specifies a $G$-transport along each arrow
$i\to\gamma i$, compatible with composition. On each orbit of size
$j$ fix paths from a root to its other points. One freely chooses
$j-1$ transports and a homomorphism of the root stabilizer into $G$.
Indeed any arrow is a root loop between the inverse source path and
the target path. The $|G|^{j-1}$ choices conjugate the resulting sheet
actions and cancel all but one factor of $|G|$ in that orbit's
denominator. This is precisely $\mathcal B_G$ on that component.
For the second identity, the sum of $1-g_{\rm component}$ over the
degree-$k$ cover is $k(1-g)$. Thus the extra factor is
$(|H||G|^k)^{1-g}$ as claimed. All power series here are formal.

**⟨1⟩4.** For a fixed admissible base of degree $n$, the ratios of
(1), (2) to $U(X)^m$ are finite weighted sums of limits of
$mn$-copy words divided by the $m$th power of the base overlap.
For $\mathcal A_G$ the weight per homomorphism is $|G|^{-g}$.

**Proof.** Construct each top word by P3-LIFT ⟨1⟩1–2. One may transport
the $m$ labels on lifted base paths by the given homomorphism or enumerate
the fibre actions there and test equivalence. Use (2) of P3-LIFT for
every fixed projection, also for disconnected lifts. If a composite
occurs more than once restore the multiplicities by P3-LIFT (3) for
(1), or sum its full list of homomorphisms in (2). The number of terms
is finite, so limits pass through. The raw finite-group path sum assigns
a labelled flat $G$-bundle its matter scalar on the associated cover
and divides the sum by $|G|$. On a sphere there is just the trivial
representation, giving $1/|G|$ for a sphere-normalized seed. Removing
this Euler scale multiplies by $|G|^{1-g}$, explaining why the measured
normalized orbifold uses $\mathcal A_G$ rather than the raw $\mathcal B_G$.
This physical interpretation relies on the stated path-sum hypothesis.
An arbitrary extra holonomy weight can be included termwise, with no
automatic (5) or (6) for the modified weights.

**⟨1⟩5.** These operations extend using a common sequence of base
approximations at every fixed degree.

**Proof.** Use P3-NET on the given smooth base. The marking identifies
the finite sets of topological coverings. Lift the approximating
metrics and charts along each such covering. Smooth convergence
persists in every lifted chart. The same quasiconformal bound holds
since the projections are conformal local diffeomorphisms. Thus the
cost is the base degree bound times the top degree, with **no** new
distortion factor in a tower. The calibrated scalar limits give the
assertion by continuity, with ratios taken only when the limiting
base is nonzero. Even at a zero one may sum the separately calibrated
absolute scalars. The microscopic limit at each word precedes refinement.
The number of summands can be large despite this bound on simultaneous
copies per measurement.

**⟨1⟩6.** For $g\ge2$,
$(\mathcal T_2\mathcal T_3 1)(X)>(\mathcal T_3\mathcal T_2 1)(X)$.

> **⟨2⟩1.** Put $C_j(g)=(\mathcal T_j 1)(X)$. Then
> $C_2(g)=(4^g-1)/2$ and
> $C_3(g)=(36^g+2\cdot9^g-9\cdot4^g+6)/18$.
>
> **Proof.** All binary choices of the $2g$ generator images in $S_2$
> satisfy the relation, with only the trivial action intransitive.
> In $S_3$ a commutator is in the cyclic alternating subgroup. Among
> the 36 ordered pairs there are 18 commuting pairs by summing
> centralizer sizes (three conjugacy classes, each contributing six).
> The two nonidentity commutators occur nine times each by interchanging
> the inputs. Convolving on this cyclic group $g$ times gives
> $(36^g+2\cdot9^g)/3$ tuples with product identity. Indeed the three
> Fourier eigenvalues are $36,9,9$. Divide by six and remove
> $C_2(g)+1/6$ from (5) for the disconnected actions.
>
> **⟨2⟩2.** For $A=4^{g-1}$, $B=9^{g-1}$ one has
> $C_2(g)=2A-1/2$ and $C_3(g)=2AB+B-2A+1/3$.
> Hence
> $$
> \frac{C_2(g)C_3(2g-1)}{C_3(g)C_2(3g-2)}
> \ \ge\ \frac{15}{16}\,\frac89\,\frac BA>1 .
> $$
>
> **Proof.** Use ⟨2⟩1. In the numerator use
> $C_2(g)\ge(15/16)2A$, $C_3(2g-1)\ge2A^2B^2$ since $B\ge2A$.
> In the denominator use $C_3(g)\le(9/4)AB$ and
> $C_2(3g-2)\le2A^3$. Here $A\ge4$, $B/A\ge9/4$.
>
> **⟨2⟩QED.** The genus formula of ⟨1⟩1 identifies these products with
> the two orders of the connected sum. The constant seed is realized by
> the one-dimensional theory with all connected maps one and $c=0$.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the transfer operations, ⟨1⟩4–5 their
observable normalization and approximation, and ⟨1⟩6 the obstruction
to a commutative genus-independent Hecke law.

## Limits

The connected operation is linear before normalization. It is not the
full permutation gauging. Formula (4) retains all intermediate deck
weights even where the final surfaces coincide. Nothing here proves
sewing for an independent microscopic sequence, or that permutation
gauging is implemented by a local transformation of spin states.
