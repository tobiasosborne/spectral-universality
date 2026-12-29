# P3-GRAPH · How is a division grid turned into actual permutations?

**Inputs.** Use [P3-TRIPLE](triples.md) for a fixed base map, with
dessin the inverse image of $[0,1]$. Its $n$ edges have positive cyclic
permutations $a,b$ about the black and white vertices. Fix a fibre size
$d\ge1$. All sheets above each vertex are unramified in the intermediate
projection. The only possible intermediate branching is at the face
centres (the points over $\infty$). Retain the projection.
For the explicit grid use [P3-NET](net.md), and for the sphere modification
use [P3-SPHERE](sphere.md). No limit or physical assumption.

**Output.** Assign one permutation $k_i\in S_d$ to each edge $i$, acting
from the black vertex fibre to the white one. On $(i,h)$ use
$$
a'(i,h)=(ai,h),\qquad b'(i,h)=(bi,k_{bi}^{-1}k_i h).                  \tag{1}
$$
This gives all such lifts up to the vertex gauge below. With the
division grid, these permutations compile the topological certificate
of P3-NET. There is also a direct example of its passport for every
$0\le g<d$, even $M\ge8$, and an explicit choice of disjoint slits for
the sphere normalizer. [The implementation](replica.py) uses zero-based
labels, ordinary integers and tuples only.

**⟨1⟩1.** The edge data are complete up to independent label changes
$u_x\in S_d$ at the vertices, sending
$k_i\mapsto u_{\rm white} k_i u_{\rm black}^{-1}$.

**Proof.** By P3-TRIPLE the real graph records every edge by its adjacent
bra sector. At zero that sector precedes the edge in positive order, at one
it follows the edge. The two positive loops advance by $a,b$. Trivialize
each lifted edge using its black endpoint. Cycling at black leaves the
fibre unchanged. Cycling at white requires forward transport along the old
edge and inverse transport on the new edge. This gives (1). Conversely
any edge data give a covering of a thickening of the graph by the local
rotations. At each boundary component fill the missing centre using one
power disc, with exponent given by its degree around the base face.
This is unique by the root charts. Any arrow over the specified base
restricts to vertex bijections respecting edge transport, and these
bijections extend by the same construction. In particular a cut
presentation of the moved intermediate map in P3-NET gives the $k_i$
by ordinary sheet transport along the finite set of edges. For the moved
branch points no path goes through a face centre.

**⟨1⟩2.** On the square division grid of mesh $M$ an edge can be labelled
by $u\in\mathbb Z[i]/M\mathbb Z[i]$. The rotations are
$$
a(u)=-iu,\qquad b(u)=-i(u+1),\qquad c(u)=-u-1.
$$

**Proof.** In the $w$ plane of P3-SPHERE ⟨1⟩1 write the black endpoint
as $(1-i)v$ and the edge direction as a unit $\eta\in\{1,i,-1,-i\}$.
Rotate to direction one to get $u=\bar\eta v$ modulo $M$. The quotient
by rotations and translations identifies exactly these labels. At black
a positive turn multiplies the direction by $i$. At white the new black
endpoint is $(1-i)(v+\eta)$ in the old coordinate. This gives both
formulas even if some edges at a vertex become identified in the quotient.
Use $c=(ab)^{-1}$. The same calculation works with $M$ replaced by a
nonzero Gaussian integer, reducing modulo its ideal.

**⟨1⟩3.** A slit between adjacent distinct faces carrying an involution
$\sigma$ is implemented by putting $k_i=\sigma$ on their common crossed
edge and identities elsewhere. Its two face centres each gain one
simple ramification point per transposition.

**Proof.** A face walk meets each side of the slit once at an edge crossing
for the two affected faces and never for the others. More precisely the
two adjacent face labels are the $c$-orbits of $i$ and $ai$ since $ab$
traces successive black-to-white steps. The return around each of two
distinct faces is $\sigma$ or its inverse, by the alternating transports
of ⟨1⟩1. This works independently for disjoint pairs of faces. Slitting
an edge incident twice to the **same** face would give cancelling
transports there.

**⟨1⟩4.** For $M\ge8$ even there is an explicit connected example with
the required passport, and the zero-genus case permits the replacements
of P3-SPHERE.

**Proof.** Use the four unit edges from $(2,0),(4,0)$ upwards and
$(0,2),(0,4)$ to the right in that order. The eight incident square
interiors lie in the open first quadrant of the diamond of P3-SPHERE,
with disjoint images. Put the two full consecutive-pair matchings
$E,O$ of P3-SPHERE ⟨1⟩2 on the first two slits. On the other two put the
first $\min(g,\lfloor d/2\rfloor)$ pairs of $E$ and the first
$g-\min(g,\lfloor d/2\rfloor)$ pairs of $O$. Empty matchings are allowed.
The intermediate cover is connected. Indeed the sphere cut along the
disjoint closed slits is connected, and crossing the first two slits
allows all consecutive label changes. There are exactly $2(d-1+g)$
simple ramification points. Apply the count of P3-NET ⟨1⟩4. When
$g=0$ the two active slits avoid the closed patch interiors and cross
none of the patch edges, so each patch lifts in $d$ copies as required.
To insert the bigon in positive cyclic order put the new edge immediately
**before** the parallel boundary edge at $(1,1)$ and **after** it at
$(2,1)$, in coordinates local to the patch. Each detached end becomes
a singleton cycle of its colour. This is P3-SPHERE ⟨1⟩3 in permutations.

**⟨1⟩QED.** The gauge and word are proved in ⟨1⟩1, the quotient labels
in ⟨1⟩2 and the explicit realizations in ⟨1⟩3–4.

## Reproduction and scope

From the repository root run

~~~sh
python3 -B -m unittest discover -s research/proofs/phase-03 -p 'test_*.py'
~~~

[The tests](test_replica.py) are checks of exact finite code and are
not premises. For example, in the module directory use
~~~python
from replica import Periods, example_mesh, sphere_normalizer
torus = Periods(5, 1, 25).cover()
target = example_mesh(3, 2, 8)
reference = sphere_normalizer(3, 2, 8)
assert (torus.n, target.n, reference.n) == (500, 192, 194)
a_arc, b_arc, c_arc = target.word()
~~~
The example realizes a passport. For a particular surface use
`mesh_cover` with the actual edge transports from ⟨1⟩1. Arbitrarily
choosing the transport cannot certify a distance to that surface.
