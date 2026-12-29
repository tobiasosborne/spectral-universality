# P3-SPHERE · Can a single sphere calibrate a whole passport?

**Inputs.** Let $d\ge1$, $g\ge0$, $M\ge8$ even, with
$$
s=\lfloor(M-1)/7\rfloor,\qquad d s^2\ge g.
$$
This holds for every $d=g+1$ and even $M\ge8$.
Take **any** connected degree-$n=dM^2$ word $F$ of passport
[P3-NET](net.md) (2), and use $l=n/4$, $R=2d+2g-2$ there.
Use [P3-TRIPLE](triples.md) for the oriented real decomposition.
The first conclusion is purely geometric.

For the conditional scalar conclusion assume the fixed-word measurement
model (1) of [P4-EULER](../phase-04/euler.md) on the words used, at the
same positive arc fractions and cutoff sequence. In particular all
nonlocal metric and coordinate factors $K_{f,N}\ne0$ must be supplied
for the reference frame, and the remaining nonzero local factors may
be complex but are common per junction and cycle length. Fixed points
have unit local factor. Write $Y_{f,N}=W_N(f)/K_{f,N}$ and
$z_f=Z_f/S^{1-g_f}$, where $S>0$ is the common sphere amplitude.
No positive-genus nonvanishing is assumed.

**Output.** One can construct a **connected sphere** word $B_{d,g,M}$
of degree $n+g$ having the same ordered nontrivial cycles as $F$ and
exactly $g$ additional fixed points at each junction. Thus $B_{d,g,M}$
and $F$ padded with $g$ idle copies have identical passports. The very
same sphere works for every such $F$, and
$$
\lim_{N\to\infty}
\frac{W_N(F)}{W_N(B_{d,g,M})}\,
\frac{K_{B_{d,g,M},N}}{K_{F,N}}=z_F .                                \tag{1}
$$
This uses one auxiliary experiment with exponent one. Among single
connected sphere comparisons by direct cancellation of arbitrary local
factors, its degree is forced. Step ⟨1⟩6 gives alternatives with three
fixed small sphere words when high-degree denominators are costly.

**⟨1⟩1.** On the sphere of $D_M$ there are $s^2$ disjoint embedded
patches of four ordinary square faces arranged as three in a row and
one above the rightmost. At least four other ordinary square faces
remain.

**Proof.** Draw the bipartite graph over $[0,1]$ in $Q$ with black
vertices over $0$, white over $1$. A cycle of length $k$ at $\infty$
has face walk of length $2k$, counting bridges twice. This follows by
walking the two colours of sectors around the point over $\infty$ in
P3-TRIPLE. For $D_M$ lift to the plane in coordinate
$w=(1-i)Mz$, with $z$ the square uniformizing coordinate of P3-NET.
The graph is the integer square lattice. Indeed an edge from $0$ to
$(1+i)/(2M)$ becomes the unit edge from zero to one, and rotations
and translations of the triangle tiling give the other edges. The
quotient is by translations $(1-i)M\mathbb Z[i]$ and quarter-turns.
The open diamond $|\operatorname{Re}w|+|\operatorname{Im}w|<M$ lies in
a translation cell, and its open first quadrant embeds after rotation
quotient. Place the indicated patches with lower left corners at
$(1+4u,1+3v)$ for $0\le u,v<s$. Their closed bounding rectangles have
width three and height two, lie there since $4s+3s<M$, and are disjoint.
There are $M^2/2$ faces in all by P3-NET ⟨1⟩4, more than $4s^2+3$.

**⟨1⟩2.** There is a connected sphere of degree $n$ and passport
P3-NET (2) with $g$ temporarily replaced by zero, containing at least
$g$ disjoint such patches.

**Proof.** Pick the points over $\infty$ in four unused faces of
$D_M$. Take a degree-$d$ cover of that sphere with positive generators
around those points in product order
$$
E,E,O,O,\qquad E=(1\,2)(3\,4)\cdots,\qquad O=(2\,3)(4\,5)\cdots,
$$
omitting pairs past $d$. Cut to the four points from a common regular
basepoint, match the $d$ copies of the cut sphere across each slit by
its permutation and complete by the power charts. The product is one,
so the central endpoint is regular. The action is transitive since
all consecutive pairs occur. Total ramification is $2(d-1)$, giving
a sphere by Euler characteristic. Trivial generators when $d=1,2$ are
allowed. Compose with $D_M$. The same local count as in P3-NET gives
the stated passport. Every patch is a disc away from the four values,
so has $d$ disjoint copies.

**⟨1⟩3.** A replacement inside one patch increases the edge count by
one and adds one black and one white leaf. The four quadrilateral
faces become two octagons and one bigon. No other degree or face changes.

**Proof.** Translate the lower left corner to $(0,0)$. Keep the outer
boundary and the internal edge $(2,0)$ to $(2,1)$. Delete the internal
edges $(1,0)$ to $(1,1)$ and $(2,1)$ to $(3,1)$. This leaves a left
horizontal and a right vertical rectangle of two squares each.
Inside the left one add a second edge parallel to the boundary edge
$(1,1)$ to $(2,1)$, cutting off a bigon. Add one pendant edge from
$(1,0)$ into the left rectangle and one from $(3,1)$ into the right.
The last two existing vertices have opposite colours. All four
affected old incidences are restored and both leaves have degree one.
The chord leaves a six-edge walk on the large side. Each new pendant
edge adds two steps to its rectangle's six-edge walk. This is a planar
modification relative to the patch boundary. The graph remains
connected since every old patch vertex is on that boundary.

**⟨1⟩4.** Performing this replacement $g$ times gives precisely the
sphere and degree in the output.

**Proof.** The operations take place in disjoint discs of the sphere.
Convert back to a cover by joining a face centre to each corner
occurrence in the boundary walk and mapping the resulting oriented
triangles to the two target chambers by their three colours. A repeated
corner gives a separate sector. The local power charts and edge rules
of P3-TRIPLE recover the required word. Each operation changes
$(\#1,\#2,\#4)$ at $\infty$ by $(1,-4,2)$. At both other junctions it
adds just one fixed point. Thus $R$ increases from $2d-2$ to $2d+2g-2$
in (2) of P3-NET, and every junction has the additional $g$ fixed
points. The sphere's degree is its edge count $n+g$. Conversely matching
all nontrivial cycles is necessary to cancel arbitrary independent
factors by a quotient. Its total ramification must then be $2n+2g-2$.
For a connected sphere of degree $b$ this equals $2b-2$, forcing $b=n+g$.

**⟨1⟩5.** Equation (1) holds, including at a zero.

**Proof.** By P4-EULER ⟨1⟩1 write
$Y_{f,N}=(\prod x_{j,e,N})(z_f+\epsilon_{f,N})$ with
$\epsilon_{f,N}\to0$ for fixed words and unit length-one factors.
The two products agree by ⟨1⟩4. The sphere has $z_B=1$. The error of
(1) at a finite size with $|\epsilon_{B,N}|<1$ is bounded by
$$
\frac{|\epsilon_{F,N}|+|z_F|\,|\epsilon_{B,N}|}{1-|\epsilon_{B,N}|}.
$$
No individual phase choice is involved. Idle copies do not change the
raw spin contraction, since each has norm squared one. The displayed
ratio uses the unpadded frame of $F$.

**⟨1⟩6.** There are also three fixed auxiliary spheres of degrees
$4,8,8$ whose calibrated observations suffice for all these passports.

**Proof.** Use respectively the quotient of multiplication by $2$,
that of $2(1+i)$ and the composition of $D_2$ with a degree-two
sphere map branched over its two ordinary preimages of $\infty$.
For the second, the multiplier still commutes with the rotations and
kills the full two-torsion group, so the count in P3-NET ⟨1⟩4 applies
with total degree eight. For the third the two transpositions are equal
and the intermediate source is a sphere. With $x_{j,e}=x_{j,e,N}$ put
$$
U=x_{0,4}x_{1,4}x_{\infty,2}^2,\quad
A=x_{0,2}/x_{0,4},\quad B=x_{\infty,4}/x_{\infty,2}^2 .
$$
The three sphere monomials are $UA,U^2A,U^2A^2B^2$. The target
monomial is $U^l A^d B^R$ by (2) of P3-NET. Thus writing $Y_1,Y_2,Y_3$
for the corresponding sphere observations at the common size, divide
$Y_{F,N}$ by
$$
Y_1^{\,2-2g-l}\,Y_2^{\,l-d}\,Y_3^{\,d+g-1}.                          \tag{2}
$$
Each factor is its monomial times $1+o(1)$ and the exponents are
fixed before the size limit. This proves the alternative. In the formal
independent local-factor model three is minimal for a **fixed** library
of sphere monomials working by Laurent products for all $g\ge1,d=g+1,M$.
Indeed $U,A,B$ have independent exponent vectors. The vectors $(l,d,R)$
span rank three by varying $M$ and using $g=1,2$. A library of two
could span rank at most two.

**⟨1⟩QED.** The sphere construction is ⟨1⟩1–4, the direct quotient is
⟨1⟩5 and the small-degree alternative is ⟨1⟩6.

## Cost and scope

The same auxiliary sphere suffices at common $d,g,M$ whatever the
marking of the different targets. This neither sets the absolute Euler
scale nor equates the two metric anomalies. Those conversions remain in
$K$. Formula (1) uses a potentially tiny denominator. Formula (2)
has powers growing with the mesh degree. Neither formula is a bound
on statistical cost. No diagnostic is used as a premise.
